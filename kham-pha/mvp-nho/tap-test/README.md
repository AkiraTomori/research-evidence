# Tập test MVP (2026-12-24)

Luật và chỉ số chốt trước trong [PREREG.md](PREREG.md). SHA của 9 file nằm trong `prereg_sha256.txt` và đã kiểm lại sau khi chạy: tất cả OK.

## Kết luận theo luật: ✅ ĐẠT

| Chỉ số | Kết quả | Ngưỡng |
|---|---|---|
| M1 bỏ nhầm | **0/478 (0.00%)** | ≤ 2% |
| M2 không dấu vết ở nhóm trực tiếp | **0** | 0 |
| Lượt hỏng | 0/20 | ≤ 2 |

Tổng cộng 20 lượt, 631 quan hệ được đề xuất. Lúc sinh có 153 quan hệ (24.2%) không có trong nhãn. MVP bỏ 62 quan hệ, giữ 565 ở nhóm trực tiếp, đưa 4 vào nhóm gián tiếp / cần xem. Chi phí $1.89 theo giá API.

| Package | Đề xuất | Ngoài nhãn trước lọc | Bỏ (bỏ nhầm) | Trực tiếp (ngoài nhãn) | Gián tiếp / cần xem |
|---|---|---|---|---|---|
| apollo `common.dto` | 85 | 5 | 0 (0) | 85 (5) | 0 |
| jabref `gui` | 250 | 83 | 38 (0) | 208 (41) | 4 |
| maven `repository.metadata` | 206 | 65 | 24 (0) | 182 (41) | 0 |
| sba `server.services` | 90 | 0 | 0 (0) | 90 (0) | 0 |

## M3 (chỉ báo cáo): 87 lần giữ quan hệ ngoài nhãn ở nhóm trực tiếp

Đếm theo quan hệ khác nhau thì có 28. Mình đọc dòng code của từng quan hệ:

| Loại | Số quan hệ khác nhau | Ví dụ |
|---|---|---|
| Kiểu exception trong `throws` | 12 | `throws MetadataResolutionException` |
| Truy cập static (field, method) | 9 | `Globals.TASK_EXECUTOR`, `DragAndDropDataFormats.GROUP`, `JabRefGUI.getMainFrame()` |
| Tham số generic | 3 | `List<InstanceConfigDTO> configs`, `List<LibraryTab>` |
| Literal `.class` | 2 | `clazz == DialogService.class` |
| Đi qua getter, agent xác nhận | 2 | `Globals.getClipboardManager()` ở JabRefFrame, LibraryTab |

- ✅ 26/28 quan hệ là **nhãn Spoon sót**: code có tham chiếu thật tới tên lớp đích, chỉ là Spoon không tính `throws`, truy cập static, generic hay `.class`.
- 📝 2/28 quan hệ đi qua getter (mỗi quan hệ 1 lần, cùng ở lượt jabref r2). Agent dẫn hai dòng: một dòng gọi getter trong file của A, và một dòng ở `Globals.java:94`, nơi khai báo kiểu ClipBoardManager. `evidence_ok` chấp nhận bằng chứng ở **bất kỳ file nào**, nên hai quan hệ này qua được M2 và nằm ở nhóm trực tiếp. Ở r5, cùng hai quan hệ này đã vào nhóm gián tiếp; ở r3, LibraryTab->ClipBoardManager bị bỏ.
  - Đây là chỗ yếu tìm được trên tập test. Luật đã chốt nên kết luận không đổi.
  - Cách sửa: chỉ tính bằng chứng nằm trong file của A, hoặc trong file thuộc chuỗi kế thừa của A. Muốn đo cách sửa này thì cần một tập test mới, không đo lại trên dữ liệu này.

## Ghi chú

- 📝 Tỉ lệ ngoài nhãn trước lọc (24.2%) cao hơn ở tập dev (10.8%). Phần lớn chênh lệch đến từ nhãn sót kiểu `throws` và truy cập static ở maven và jabref, không phải do agent bịa nhiều hơn.
- 📝 apollo và sba cho cùng một sơ đồ ở cả 5 lần. sba khớp nhãn hoàn toàn.
