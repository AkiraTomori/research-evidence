# Đi sâu F2: sót quan hệ cùng package

Làm ngày 2026-12-24 · $0 (phân tích lại 40 lần chạy đã có, không gọi LLM) · Script: [phan_tich_f2.py](phan_tich_f2.py)

**Kết luận:** F2 là lỗi có thật và có hệ thống, tách biệt với F1, nhưng mức sót nhỏ. Bước quét trước chặn được hết.

## Câu hỏi

Trên tập test, F2 bị lẫn vào F1: khi agent đi tắt thì nó sót đủ loại quan hệ. Vậy F2 là lỗi riêng, hay chỉ là một biểu hiện của F1?

## Cách làm

- Dữ liệu: 20 lần chạy tập dev ([di-sau-f1-f2](../di-sau-f1-f2/README.md)) và 20 lần chạy tập test ([tap-test](../tap-test/README.md)), 8 sơ đồ.
- Chỉ xét quan hệ có thật mà build_gt xác nhận được (có tham chiếu trực tiếp trong code).
- Bỏ các lần hỏng (sót rõ ≥ 3, tức F1). Còn 28 lần bình thường.

## Kết quả

| Lần bình thường, dev + test | Bị sót |
|---|---|
| Quan hệ cùng package | **12/1396 (0.86%)** |
| Quan hệ khác package | 1/2481 (0.04%) |

- ✅ **Cùng package bị sót nhiều gấp khoảng 21 lần**, Fisher một phía p = 0.00004 (bỏ quan hệ nhãn sai: p = 0.0001).
- ✅ **Xảy ra ở lần chạy bình thường, trên cả hai tập**, nên F2 không phải biểu hiện của F1.
- ✅ **Lặp lại trên cùng quan hệ:** `SystemRoleManagerService->RoleInitializationService` (apollo) sót 3/4 lần bình thường. Code có `private final RoleInitializationService roleInitializationService;` ở dòng 48.

## Nguyên nhân (kiểm 12 lần sót)

| Nguyên nhân | Số lần | Ví dụ lý do agent ghi |
|---|---|---|
| Kết luận theo import (class cùng package không cần import) | 6 | "Not imported", "No reference in the imports" |
| Tìm không thấy, hoặc tự ghi chưa mở file | 3 | "Same package. I did not open the file body to confirm" |
| Đọc thiếu: thấy interface hoặc quan hệ gián tiếp, bỏ qua `new X()` | 2 | maven `DefaultModelProblemCollector.java:167` `new DefaultModelBuildingResult()`; sba `AdminServerModule.java:57` `new SanitizingMapSerializer(...)` |
| 📝 Agent đúng, nhãn sai | 1 | JabRef `DialogService` chỉ dùng `javafx.scene.control.Dialog` (dòng 204); Spoon và build_gt khớp nhầm theo tên với `org.jabref.gui.Dialog` |

Ba trường hợp ở hai dòng cuối và trường hợp apollo đã được kiểm tay trong code.

## Ý nghĩa

- Nguyên nhân chính là agent dựa vào import. Đây cũng là cách làm của các tool kiểu Arrowproof: kiểm qua import sót gần hết quan hệ cùng package ([kiem-qua-import](../kiem-qua-import/README.md)), còn agent sót 0.86%. Vậy agent mạnh mang cùng điểm mù với đối thủ, ở mức nhẹ hơn nhiều.
- Cơ chế chặn: bước quét trước. Cả 11 lần agent sót thật đều là quan hệ build_gt xác nhận được, nên quét trước nhận chúng trước khi tới lượt agent. Vì P1 nhận mọi quan hệ build_gt xác nhận, cả 11 lần sót này đều được chặn, trên cả tập dev và tập test.

## Giới hạn

- 12 lần sót trên 28 lần chạy; phần lớn nằm ở apollo.
- Nhãn Spoon và build_gt khớp theo tên class; đã thấy 1 nhãn sai do trùng tên.
