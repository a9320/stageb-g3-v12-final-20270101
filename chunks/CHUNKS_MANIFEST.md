# CHUNKS_MANIFEST · givegpt.rar · base64 分块（13 块）

**目标文件**：`givegpt.rar`，75879 字节，SHA-256 `30175f330ba9e3bd35975740d9559bce9697d75a40115d32eb0795b6f55fc6f2`。
**拼法**：按 part01 → part13 顺序，把每个 `chunks/partNN.txt` 的全部文本原样（无换行、无空白）依次拼接，
得到 101172 个字符的 base64 串；`base64.b64decode(...)` 后应为 75879 字节且 sha256 一致。
每块长度是 4 的倍数，可单独解码。

| 块 | 字符数 | 文本 sha256 | 解码字节数 | 解码后 sha256 |
|---|---|---|---|---|
| `part01.txt` | 8000 | `a5652316053b9c066488817a6a8f19a4167ed70f8c49d1119ee8e726bcb7335a` | 6000 | `f01d69648eaec8b910c369a6a2022c8edafa9f1db6ceff8b8b3682f3c935fe60` |
| `part02.txt` | 8000 | `8cdaf0c5ee46f8ba4ac9785c1fe42aa6a9b630f25e6b62085f3345fdd58b5308` | 6000 | `33e8638df7bd28bf8dde6d641a9410384f701f6fab242c2e1139b7c51b5a812c` |
| `part03.txt` | 8000 | `67c8123de6d0434e76586b1cf6c3cacfcd9b5f2554c1410108873800be69352a` | 6000 | `df4b09d623c80c2786c7f15f6b01ac70dd51f290cf49652287c52e3070a30f4e` |
| `part04.txt` | 8000 | `11c11191ba3e9b8e2dda6fe59877d25f3b6795fcf38ec53435eba50d27a9b1af` | 6000 | `3f78ccdabac8fa78e22d6ec20a9a7d021f87ab90fbe3a6ea005d899d423380bd` |
| `part05.txt` | 8000 | `9cf5b9b96be05b037a10c6736a720c09832dfae84a80339367e5b89322a90cf3` | 6000 | `b87d22760581d3d0606eb2b6c51853f45129a5781edb8ea48a2c22f7506bedbc` |
| `part06.txt` | 8000 | `51ac5cf9f08352b3891e56815144513deac800b451496549693448c895fdadd8` | 6000 | `ef12621c449f351d6c2e38ee595d539d628a2fada851cac52ff631716de49ffe` |
| `part07.txt` | 8000 | `caaed9ddb0e38e1a278debfc98fe8b54b3231b5f0fcc912107f320226136ed20` | 6000 | `3876e82efaab054fe4b0f32ea4f5c2387283ef3a4660f992b1284e9f5a9aa4ff` |
| `part08.txt` | 8000 | `c0a4c1785d2a0d05d682cb13ace230456de6123834b6bef6a367e1b934075421` | 6000 | `5cdba51e5989f41328815f65fb8345868b12c9c2ceeb0a049c1e6e11d9de5d82` |
| `part09.txt` | 8000 | `507479887f14850b627bfcd1e999fd575684466361d9e3ea8ad797238ecedce4` | 6000 | `2c4a34e1039cf29fdbd1a06c53cf8b81fd392a6650465786bb380d8de958dee2` |
| `part10.txt` | 8000 | `f8244a9e506c546978a2322c629ac31e777922bb5dab342e7413fa9a91e2a98b` | 6000 | `42c607700cad4c52a3cabba42dd703e35187bd7d8e8a57ee9d34d30095859740` |
| `part11.txt` | 8000 | `69dcfd8b4857a8c7163fa2ee4fa628d09a9ddf1c5305f5c3eae8506a1673202b` | 6000 | `ec8bd05383701f875091a37fe284bf0f513540d8a236f6990dc2efc8da6e76bb` |
| `part12.txt` | 8000 | `92006aaf59519fd208c67d3edebff29c13c8d20565e13b64d52d7ae0e8f9b41d` | 6000 | `6f9b4876518988e94ad2a75ae92b292ad617f0027d4101a467fa05afa0ac4ad6` |
| `part13.txt` | 5172 | `74718669bf18fa230d1d6fbbae85d5e5e1bd77e389f571d92d7d43acf8338c36` | 3879 | `074d1a04bf3d50e8ed768b572e2affd16342a14993240db5eb231ad59f7f776e` |

## 机器可读清单（JSON；顺序即拼接顺序）

```json
[{"part": "part01.txt", "chars": 8000, "text_sha256": "a5652316053b9c066488817a6a8f19a4167ed70f8c49d1119ee8e726bcb7335a", "decoded_bytes": 6000, "decoded_sha256": "f01d69648eaec8b910c369a6a2022c8edafa9f1db6ceff8b8b3682f3c935fe60"}, {"part": "part02.txt", "chars": 8000, "text_sha256": "8cdaf0c5ee46f8ba4ac9785c1fe42aa6a9b630f25e6b62085f3345fdd58b5308", "decoded_bytes": 6000, "decoded_sha256": "33e8638df7bd28bf8dde6d641a9410384f701f6fab242c2e1139b7c51b5a812c"}, {"part": "part03.txt", "chars": 8000, "text_sha256": "67c8123de6d0434e76586b1cf6c3cacfcd9b5f2554c1410108873800be69352a", "decoded_bytes": 6000, "decoded_sha256": "df4b09d623c80c2786c7f15f6b01ac70dd51f290cf49652287c52e3070a30f4e"}, {"part": "part04.txt", "chars": 8000, "text_sha256": "11c11191ba3e9b8e2dda6fe59877d25f3b6795fcf38ec53435eba50d27a9b1af", "decoded_bytes": 6000, "decoded_sha256": "3f78ccdabac8fa78e22d6ec20a9a7d021f87ab90fbe3a6ea005d899d423380bd"}, {"part": "part05.txt", "chars": 8000, "text_sha256": "9cf5b9b96be05b037a10c6736a720c09832dfae84a80339367e5b89322a90cf3", "decoded_bytes": 6000, "decoded_sha256": "b87d22760581d3d0606eb2b6c51853f45129a5781edb8ea48a2c22f7506bedbc"}, {"part": "part06.txt", "chars": 8000, "text_sha256": "51ac5cf9f08352b3891e56815144513deac800b451496549693448c895fdadd8", "decoded_bytes": 6000, "decoded_sha256": "ef12621c449f351d6c2e38ee595d539d628a2fada851cac52ff631716de49ffe"}, {"part": "part07.txt", "chars": 8000, "text_sha256": "caaed9ddb0e38e1a278debfc98fe8b54b3231b5f0fcc912107f320226136ed20", "decoded_bytes": 6000, "decoded_sha256": "3876e82efaab054fe4b0f32ea4f5c2387283ef3a4660f992b1284e9f5a9aa4ff"}, {"part": "part08.txt", "chars": 8000, "text_sha256": "c0a4c1785d2a0d05d682cb13ace230456de6123834b6bef6a367e1b934075421", "decoded_bytes": 6000, "decoded_sha256": "5cdba51e5989f41328815f65fb8345868b12c9c2ceeb0a049c1e6e11d9de5d82"}, {"part": "part09.txt", "chars": 8000, "text_sha256": "507479887f14850b627bfcd1e999fd575684466361d9e3ea8ad797238ecedce4", "decoded_bytes": 6000, "decoded_sha256": "2c4a34e1039cf29fdbd1a06c53cf8b81fd392a6650465786bb380d8de958dee2"}, {"part": "part10.txt", "chars": 8000, "text_sha256": "f8244a9e506c546978a2322c629ac31e777922bb5dab342e7413fa9a91e2a98b", "decoded_bytes": 6000, "decoded_sha256": "42c607700cad4c52a3cabba42dd703e35187bd7d8e8a57ee9d34d30095859740"}, {"part": "part11.txt", "chars": 8000, "text_sha256": "69dcfd8b4857a8c7163fa2ee4fa628d09a9ddf1c5305f5c3eae8506a1673202b", "decoded_bytes": 6000, "decoded_sha256": "ec8bd05383701f875091a37fe284bf0f513540d8a236f6990dc2efc8da6e76bb"}, {"part": "part12.txt", "chars": 8000, "text_sha256": "92006aaf59519fd208c67d3edebff29c13c8d20565e13b64d52d7ae0e8f9b41d", "decoded_bytes": 6000, "decoded_sha256": "6f9b4876518988e94ad2a75ae92b292ad617f0027d4101a467fa05afa0ac4ad6"}, {"part": "part13.txt", "chars": 5172, "text_sha256": "74718669bf18fa230d1d6fbbae85d5e5e1bd77e389f571d92d7d43acf8338c36", "decoded_bytes": 3879, "decoded_sha256": "074d1a04bf3d50e8ed768b572e2affd16342a14993240db5eb231ad59f7f776e"}]
```

