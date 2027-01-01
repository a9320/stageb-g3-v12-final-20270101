#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""G3-dedicated allowlist CONNECT/HTTP proxy (stdlib only; derived from /root/g2/g1c_allowlist_proxy.py).

- G3 copy (v1.1.3): semantics unchanged except connection-level idle timeout and connection-end logging:
  a connection is closed only when NO bytes flow in either direction for --idle-timeout seconds (default 600.0s);
  no per-direction recv timeout; every connection end is logged as JSONL event:
  `normal_eof` | `idle_timeout_close` | `relay_error`.
  Counter semantics: bytes_client_to_upstream / bytes_upstream_to_client count bytes RECEIVED from each side
  via recv() (received volume, not confirmed-delivered bytes; a send failure carries the relay_error event).
  If writing the connection-end log fails, it is NOT swallowed: a JSONL fallback record is appended to
  `<log>.faillog` and a line is written to stderr.
- Listens ONLY on 127.0.0.1:<port>.
- Exact hostname allowlist (lowercase); no wildcard, no suffix match.
- CONNECT allowed only to port 443 for allowlisted exact host.
- Plain HTTP GET/HEAD allowed only to allowlisted exact host (port 80).
- Every request decision logged as JSONL to --log.
"""
import argparse, datetime, json, math, socket, socketserver, sys, threading, time, urllib.parse

SO_MARK = 36

def marked_connect(host, port, mark=1, timeout=15):
    """Connect using IPv4 socket marked with SO_MARK so policy routing (table 100) applies."""
    infos = socket.getaddrinfo(host, port, socket.AF_INET, socket.SOCK_STREAM)
    last = None
    for af, st, proto, canon, sa in infos:
        s = socket.socket(af, st, proto)
        try:
            s.setsockopt(socket.SOL_SOCKET, SO_MARK, mark)
        except OSError:
            pass
        s.settimeout(timeout)
        try:
            s.connect(sa)
            return s
        except Exception as e:
            last = e
            try: s.close()
            except Exception: pass
    raise last if last else OSError("no addr")

def now():
    return datetime.datetime.now().astimezone().isoformat()

class Handler(socketserver.StreamRequestHandler):
    allow = set()
    log_path = None
    idle_timeout = 600.0

    def _log(self, rec):
        rec["ts"] = now()
        with open(self.log_path, "a", encoding="utf-8") as f:
            f.write(json.dumps(rec, ensure_ascii=False) + "\n")

    def handle(self):
        line = self.rfile.readline(65537)
        if not line:
            return
        try:
            parts = line.decode("latin1").strip().split()
            if len(parts) < 2:
                raise ValueError("bad request line")
            method, target = parts[0].upper(), parts[1]
        except Exception as e:
            self._send(400, b"BAD_REQUEST\n"); self._log({"method":"?","target":"?","decision":"bad_request","error":repr(e)}); return
        if method == "CONNECT":
            self._handle_connect(target)
        elif method in ("GET", "HEAD"):
            self._handle_http(method, target)
        else:
            self._send(405, b"METHOD_NOT_ALLOWED\n"); self._log({"method":method,"target":target,"decision":"deny_method","status":405})

    def _send(self, code, body, extra=b""):
        try:
            self.wfile.write(b"HTTP/1.1 %d %s\r\nContent-Length: %d\r\nConnection: close\r\n%s\r\n" % (
                code, {200:b"OK",400:b"Bad Request",403:b"Forbidden",405:b"Method Not Allowed",502:b"Bad Gateway",504:b"Gateway Timeout"}.get(code,b"ERR"), len(body), extra))
            if body:
                self.wfile.write(body)
            self.wfile.flush()
        except Exception:
            pass

    def _handle_connect(self, target):
        self._cur_target = target
        host, sep, port_s = target.rpartition(":")
        host = host.lower()
        port = int(port_s) if sep and port_s.isdigit() else 443
        if host not in self.allow:
            self._send(403, b"PROXY_DENY_NOT_IN_ALLOWLIST\n")
            self._log({"method":"CONNECT","target":target,"host":host,"port":port,"decision":"deny_not_allowlisted","status":403}); return
        if port != 443:
            self._send(403, b"PROXY_DENY_PORT\n")
            self._log({"method":"CONNECT","target":target,"host":host,"port":port,"decision":"deny_port","status":403}); return
        try:
            up = marked_connect(host, port)
        except Exception as e:
            self._send(502, b"PROXY_UPSTREAM_ERROR\n")
            self._log({"method":"CONNECT","target":target,"host":host,"port":port,"decision":"upstream_error","error":repr(e),"status":502}); return
        self._send(200, b"")
        self._log({"method":"CONNECT","target":target,"host":host,"port":port,"decision":"allowed","status":200})
        self._relay(up)

    def _handle_http(self, method, target):
        self._cur_target = target
        u = urllib.parse.urlsplit(target)
        host = (u.hostname or "").lower()
        port = u.port or 80
        if host not in self.allow:
            self._send(403, b"PROXY_DENY_NOT_IN_ALLOWLIST\n")
            self._log({"method":method,"target":target,"host":host,"port":port,"decision":"deny_not_allowlisted","status":403}); return
        if port != 80:
            self._send(403, b"PROXY_DENY_PORT\n")
            self._log({"method":method,"target":target,"host":host,"port":port,"decision":"deny_port","status":403}); return
        path = u.path or "/"
        if u.query: path += "?" + u.query
        try:
            up = marked_connect(host, port)
            req = ("%s %s HTTP/1.1\r\nHost: %s\r\nUser-Agent: g1-proxy\r\nConnection: close\r\n\r\n" % (method, path, u.netloc)).encode("latin1")
            up.sendall(req)
        except Exception as e:
            self._send(502, b"PROXY_UPSTREAM_ERROR\n")
            self._log({"method":method,"target":target,"host":host,"port":port,"decision":"upstream_error","error":repr(e),"status":502}); return
        self._log({"method":method,"target":target,"host":host,"port":port,"decision":"allowed","status":200})
        self._relay(up)

    def _relay(self, up):
        # G3 copy (v1.1.2): connection-level idle timeout (activity in EITHER direction resets the timer;
        # no per-direction recv timeout) + connection-end reason logging:
        # normal_eof | idle_timeout_close | relay_error.
        up.settimeout(None); self.connection.settimeout(None)
        idle = float(self.idle_timeout)
        t0 = time.monotonic()
        last = [t0]
        lk = threading.Lock()
        done = threading.Event()
        idle_closed = threading.Event()
        stats = {"c2u": 0, "u2c": 0}
        errs = []

        def monitor():
            step = min(0.5, max(0.05, idle / 10.0))
            while not done.is_set():
                time.sleep(step)
                with lk:
                    idle_for = time.monotonic() - last[0]
                if idle_for >= idle:
                    idle_closed.set()
                    try: self.connection.shutdown(socket.SHUT_RDWR)
                    except Exception: pass
                    try: up.shutdown(socket.SHUT_RDWR)
                    except Exception: pass
                    return

        def pipe(a, b, key, dname):
            try:
                while True:
                    d = a.recv(65536)
                    if not d: break
                    with lk:
                        last[0] = time.monotonic()
                        stats[key] += len(d)
                    b.sendall(d)
            except Exception as e:
                if not idle_closed.is_set():
                    errs.append({"dir": dname, "error": repr(e)})
            try: b.shutdown(socket.SHUT_WR)
            except Exception: pass
        t1 = threading.Thread(target=pipe, args=(self.connection, up, "c2u", "client_to_upstream"), daemon=True)
        t2 = threading.Thread(target=pipe, args=(up, self.connection, "u2c", "upstream_to_client"), daemon=True)
        tm = threading.Thread(target=monitor, daemon=True)
        t1.start(); t2.start(); tm.start()
        t1.join(); t2.join()
        done.set()
        tm.join(timeout=2)
        if idle_closed.is_set():
            reason = "idle_timeout_close"
        elif errs:
            reason = "relay_error"
        else:
            reason = "normal_eof"
        rec = {"event": reason, "target": getattr(self, "_cur_target", None), "idle_timeout": idle,
               "duration_s": round(time.monotonic() - t0, 3),
               "bytes_client_to_upstream": stats["c2u"], "bytes_upstream_to_client": stats["u2c"]}
        if errs:
            rec["error"] = errs[0]
            if len(errs) > 1:
                rec["error_count"] = len(errs)
        try:
            self._log(rec)
        except Exception as e:
            try:
                with open(str(self.log_path) + '.faillog', 'a', encoding='utf-8') as f:
                    f.write(json.dumps({'ts': now(), 'event': 'log_write_failed', 'orig_event': rec.get('event'), 'error': repr(e), 'rec': rec}, ensure_ascii=False) + "\n")
            except Exception:
                pass
            try:
                sys.stderr.write('G3_PROXY_LOG_FAIL event=%s err=%r\n' % (rec.get('event'), e))
                sys.stderr.flush()
            except Exception:
                pass
        try: up.close()
        except Exception: pass

class Server(socketserver.ThreadingTCPServer):
    allow_reuse_address = True
    daemon_threads = True

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--port", type=int, default=18080)
    ap.add_argument("--allow", required=True)
    ap.add_argument("--log", required=True)
    ap.add_argument("--idle-timeout", type=float, default=600.0)
    a = ap.parse_args()
    if not math.isfinite(a.idle_timeout) or a.idle_timeout <= 0:
        ap.error("--idle-timeout must be a finite number > 0")
    Handler.allow = set(h.strip().lower() for h in a.allow.split(",") if h.strip())
    Handler.log_path = a.log
    Handler.idle_timeout = a.idle_timeout
    srv = Server(("127.0.0.1", a.port), Handler)
    with open(a.log, "a", encoding="utf-8") as f:
        f.write(json.dumps({"ts": now(), "event": "proxy_start", "port": a.port, "allow": sorted(Handler.allow), "idle_timeout": a.idle_timeout}) + "\n")
    srv.serve_forever()

if __name__ == "__main__":
    main()
