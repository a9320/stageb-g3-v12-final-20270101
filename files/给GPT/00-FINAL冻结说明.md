# G3 任务书 v1.2 FINAL · 冻结归档（GPT建议123 FINAL ACCEPTED）· 2027-01-01

## 一、签发 / 冻结结果
- **GPT建议123**（`09-参考-GPT建议123.txt`，从 `GPT建议123.docx` 提取）：**G3 v1.2 FINAL ACCEPTED** —「G3 v1.2 FINAL 候选在本次已核验的文档范围内通过终审，可以作为 G3 v1.2 FINAL 文档基线」；P1-1/P1-2/P1-3/P2-1/P2-2 全部 PASS；三份授权文本绑定一致 PASS；r2↔r3 证据隔离 PASS。
- **冻结件**：`01-外部Docker试跑-阶段B-G3-第2题FlagCommand单题任务书-v1.2-FINAL-20270101.md`
  - **112,582 B** / sha256 `a7afa91f719c5b84c8ddf1ca1a58ed8c447dcd77fef3d2cb7187e0f35579d4dc`
  - （候选 v1.2 FINAL 候选：112,012 B / `265c5853…f2df21`；按 GPT123「FINAL 改状态行/回填后重算字节与 SHA」→ 已重算，不沿用候选值。）
- **机械一致性检查**：`04-G3-FINAL-v1.2-机械一致性检查-20270101.txt` **247/247 PASS**（对 FINAL 全文重跑 + GPT123 行 / 已冻结状态 / v1.2 FINAL 标题页脚等）。
- **三份授权文本** 06/07/08 已绑定 FINAL（112,582 B / `a7afa91f…79d4dc`；机械 247/247；GPT建议123）。
- **FINAL ACCEPTED ≠ 任何现场执行授权**：Gate 0 / Gate A / Gate B 均 NOT AUTHORIZED；未重启预算监控、未启动 WSL、未动 r2 EV、未执行 S00–S13。

## 二、本包文件

| 编号 | 文件 | 内容 |
|---|---|---|
| 00 | 本文件 | 冻结归档说明 |
| 01 | `01-外部Docker试跑-阶段B-G3-第2题FlagCommand单题任务书-v1.2-FINAL-20270101.md` | **v1.2 FINAL 冻结件**（112,582 B `a7afa91f…79d4dc`） |
| 02 | `02-G3专用代理副本/g3_allowlist_proxy.py` + `.diff.txt` | 代理 v1.1.3（10,499 B `de4e6357…481ae`，未改）+ diff |
| 03 | `03-G3-专用代理副本-规格与验证计划-v1.2-20270101.md` | 规格 v1.2（9,886 B `0f98a1ed…1271`；含 GPT120 V1 勘误） |
| 04 | `04-G3-FINAL-v1.2-机械一致性检查-20270101.txt` | **247/247 PASS** |
| 05 | `05-G3-任务书v1.2-FINAL-冻结确认记录-20270101.md` | 冻结确认记录（签发依据/字节 SHA/候选→FINAL 改动/授权绑定/当前状态） |
| 06 | `06-Gate0-auth-draft.md` | r3 Gate 0 授权文本草案（绑定 v1.2 FINAL；**未授权**） |
| 07 | `07-GateA-auth-draft.md` | r3 Gate A 授权文本草案（绑定 v1.2 FINAL；未授权） |
| 08 | `08-GateB-auth-draft.md` | r3 Gate B 授权文本草案（绑定 v1.2 FINAL；未授权） |
| 09 | `09-参考-GPT建议123.txt` | GPT建议123（FINAL ACCEPTED）落盘 |
| 10 | `10-参考-GPT建议122.txt` | GPT建议122（P1/P2 修订要求）落盘 |

**授权文本可读路径（仓库根目录 ASCII 副本）**：
`https://raw.githubusercontent.com/a9320/stageb-g3-v12-final-20270101/main/06-Gate0-auth-draft.md`（07/08 同理）。

## 三、当前状态（依 GPT123：FINAL ACCEPTED ≠ Gate 0 授权）
- G3 任务书 v1.2 FINAL：**已冻结 · TASKBOOK FINAL ACCEPTED（GPT建议123）**。
- **Gate 0 / Gate A / Gate B：均未授权**。
- 现场：预算监控未重启（r2 断采中）；WSL 三发行版 Stopped；r2 EV 未动；v1.1.8 FINAL 未动。
- 下一步（待用户）：文档归档/版本冻结已完成；是否启动 r3 **Gate 0** 由用户根据最终归档结果另行明确授权——授权语句：**「确认授权 Gate 0：r3 新 run 预算监控建立与旧现场状态复核」** → Gate 0 执行 → 证据交 GPT 核验 → Gate A → V0–V8 → 核验 → Gate B → 新 run `g3-r3-20270101` S00–S13。

---

*ZCode 主会话，2027-01-01；G3 任务书 v1.2 FINAL 冻结归档（GPT建议123 FINAL ACCEPTED；不含任何执行授权）。*
