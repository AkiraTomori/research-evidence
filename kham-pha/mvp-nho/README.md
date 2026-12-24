# MVP nhỏ: sơ đồ component có kiểm chứng cho một package Java

Ngày: 2026-12-24. Mục đích: kiểm xem các bước đã đo ở `kham-pha/` có ghép được thành một công cụ chạy từ đầu tới cuối không. Không phải thí nghiệm có luật chốt trước. Mỗi trường hợp chạy 1 lần.

## Kết luận

✅ **Ghép được.** Chỉ một lệnh là ra sơ đồ Mermaid, mỗi quan hệ kèm bằng chứng file:line. Chạy được ở hai chế độ: sinh sơ đồ (có thể kèm đặc tả ngôn ngữ tự nhiên) và đánh giá sơ đồ có sẵn. Mỗi lượt tốn $0.03–0.16 theo giá API, chạy dưới 1 phút.

## Cách chạy

```
python3 -I archcheck.py --repo <repo> --package <java.package> --out <dir> [--spec dac-ta.txt | --diagram so-do.json]
```

| Bước | Làm gì | Lấy từ |
|---|---|---|
| 1. Sinh | Agent đọc code và đề xuất quan hệ; `--spec` thêm đặc tả vào prompt | `prompt_gen.txt` = prompt_arch của [sinh-so-do-class](../sinh-so-do-class/README.md) |
| 2. Quét trước | Tên class đích có trong code của class nguồn (bỏ qua import và comment) thì xác nhận luôn, kèm file:line | Cơ chế P1 của [tap-test](../tap-test/README.md) (bản đơn giản, không cần build_gt) |
| 3. Kiểm | Quan hệ còn lại gửi cho V0. Agent không trả lời, hoặc trả lời "not_supported" với lý do yếu, thì chạy lại một lần | `prompt_verify.txt` = prompt_v0; cơ chế P2 |
| 4. Lọc | Chỉ giữ supported và conditional. Với bằng chứng agent dẫn, kiểm ±3 dòng quanh dòng được dẫn xem có nhắc tên class đích không | Cơ chế G2 của F5 |
| 5. Xuất | `diagram.mmd`, `report.md` (bảng bằng chứng), `result.json` | |

## Chạy thử (so với nhãn Spoon của F5)

| Lượt | Đề xuất | Giữ (đúng nhãn) | Bỏ (bỏ nhầm) | Chi phí |
|---|---|---|---|---|
| Sinh, sba `server.notify` | 12 | 12 (12) | 0 (0) | $0.04 |
| Sinh, apollo `portal.service`, có `--spec` | 14 | 14 (14) | 0 (0) | $0.03 |
| Đánh giá sơ đồ cũ `arch-maven5-r4` | 58 | 41 (38) | 17 (0) | $0.16 |
| Đánh giá sơ đồ cũ `arch-sba5-r1` | 23 | 23 (14) | 0 (0) | $0.05 |

- ✅ Ở maven, công cụ bỏ đúng 17/17 quan hệ bịa và không bỏ nhầm quan hệ nào có thật.
- 📝 Trong 3 quan hệ maven được giữ mà nhãn không có, 2 là nhãn sót: `List<TaskSegment>` ở LifecycleStarter, `@Requirement(hint = DefaultLifecycleMappingDelegate.HINT)`. Quan hệ còn lại (`LifecycleDebugLogger->TaskSegment`, gián tiếp) đã được báo cáo gắn 📝 vì bằng chứng không nhắc tên đích.
- ✅ Ở sba, 9 quan hệ được giữ mà nhãn không có đều là kế thừa gián tiếp qua `AbstractContentNotifier`, class nằm ngoài package. Lúc đầu chỉ biết điều này nhờ agent ghi "indirect" trong lý do. Đã sửa ở phần dưới: quét kế thừa giờ tự tách được nhóm này.
- 📝 Hai lượt sinh không có quan hệ bịa nào, nên bước 3 chỉ được dùng ở chế độ đánh giá. Phần chạy lặp bên dưới cho thấy hai lượt sạch chỉ là dao động giữa các lần chạy.

## Làm thêm: tách quan hệ gián tiếp

Thêm bước **quét kế thừa** vào sau quét trước. Nếu không thấy tên class đích trong code của A, script đi lên class cha và interface của A (tối đa 3 tầng, tính cả class ngoài package). Class nào trên đường đi có tham chiếu tới class đích thì quan hệ được ghi là **gián tiếp**, kèm chuỗi bằng chứng (A.java:dòng extends X, X.java:dòng extends B). Bước này không dùng LLM.

Ngoài ra, nếu agent xác nhận một quan hệ mà lý do có chữ "indirect" hoặc "transitive", quan hệ đó cũng vào nhóm gián tiếp. Trên sơ đồ, quan hệ gián tiếp vẽ bằng `--o` và báo cáo có bảng riêng cho nhóm này.

- ✅ Chạy lại `arch-sba5-r1`: quét kế thừa tách được 10/10 quan hệ gián tiếp, không cần gọi agent ($0.00).
- 📝 Trong 10 quan hệ đó, `FeiShuNotifier->AbstractStatusChangeNotifier` được nhãn Spoon ghi là trực tiếp. Nhưng code của nó chỉ có `extends AbstractContentNotifier`, không nhắc tên đích. Đây là khác nhau về định nghĩa: Spoon có lẽ tính cả lời gọi phương thức được kế thừa.

## Làm thêm: chạy sinh lặp (4 package × 5 lần)

`run_lap.sh` chạy 20 lượt, `score_lap.py` chấm. Nhãn là quan hệ trực tiếp theo Spoon.

| Package | Đề xuất | Ngoài nhãn trước lọc | Ngoài nhãn sau lọc (trực tiếp) | Gián tiếp (tách riêng) | Bỏ (bỏ nhầm) | Chi phí |
|---|---|---|---|---|---|---|
| apollo `portal.service` | 191 | 1 | 0 | 0 | 1 (0) | $0.29 |
| jabref `logic.integrity` | 296 | 26 | 26 | 0 | 0 (0) | $0.38 |
| maven `lifecycle.internal` | 212 | 24 | 5 | 0 | 19 (0) | $0.63 |
| sba `server.notify` | 104 | 36 | 0 | 40 | 0 (0) | $0.28 |
| **Tổng** | **803** | **87 (10.8%)** | **31** | **40** | **20 (0)** | **$1.58** |

- ✅ **Lúc sinh vẫn có quan hệ ngoài nhãn: 87/803 (10.8%)**, gần với 9.8% của tập test F5. Hai lượt sạch ở trên đúng là dao động.
- ✅ **Không bỏ nhầm quan hệ có thật nào** (0/20 quan hệ bị bỏ nằm trong nhãn).
- ✅ Ở sba, cả 36 quan hệ ngoài nhãn đều là kế thừa gián tiếp, và đều sang nhóm gián tiếp, không lẫn vào sơ đồ trực tiếp.
- 📝 Đọc từng dòng code của 31 quan hệ trực tiếp ngoài nhãn còn lại:
  - 26 ở jabref là **nhãn Spoon sót tham số generic**, ví dụ `List<IntegrityMessage> check()` ở IntegrityCheck.java:58 và `List<FieldChecker> getAll()` ở FieldCheckers.java:61. Code có tham chiếu thật.
  - 3 ở maven là nhãn sót hằng trong annotation: `@Requirement(hint = DefaultLifecycleMappingDelegate.HINT)`.
  - 2 (`LifecycleDebugLogger->TaskSegment`, maven r2 và r4) đi qua getter `projectBuild.getTaskSegment()`. Ở cả 2 lần, báo cáo gắn 📝 vì bằng chứng không nhắc tên đích. Lý do agent ghi không có chữ "indirect", nên quan hệ chưa vào nhóm gián tiếp.
  - Tóm lại: trong 803 quan hệ đề xuất, **không quan hệ nào được giữ mà không có tham chiếu trong code**. Chỉ có 2 quan hệ qua getter được giữ ở nhóm trực tiếp, và cả hai đều có cờ 📝.
- 📝 Luật tách gián tiếp và cờ 📝 được viết trước 20 lượt này, nhưng sau khi đã xem sơ đồ F5 của chính 4 package này, nên đây vẫn là số đo trên tập dev, chưa phải tập test.

## Tập test (package mới, luật chốt trước)

✅ **ĐẠT**: bỏ nhầm 0/478, không quan hệ trực tiếp nào thiếu dấu vết, 0/20 lượt hỏng. Trước khi chạy đã thêm luật getter: agent xác nhận mà bằng chứng không nhắc tên đích thì quan hệ vào nhóm gián tiếp / cần xem. 📝 Tìm được một chỗ yếu: bằng chứng ở file khác vẫn được tính, nên 2 quan hệ qua getter lọt vào nhóm trực tiếp ở 1 lượt. Chi tiết ở [tap-test/README.md](tap-test/README.md).

## Chưa có trong MVP

Chỉ hỗ trợ Java, mức class trong một package. Quan hệ qua getter đã có luật (nhóm gián tiếp / cần xem), trừ khi agent dẫn thêm bằng chứng ở file khác. Chưa có mức service hoặc microservice (bộ quét gateway, config của F3/F4), chưa có giao diện. Bằng chứng agent dẫn ở file khác vẫn được tính (xem tập test).
