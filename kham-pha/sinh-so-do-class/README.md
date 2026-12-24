# Ngách 1: agent SINH sơ đồ class, chấm bằng nhãn Spoon

Chạy ngày 2026-12-24 · $1.13 theo giá API · n = 1 mỗi cấu hình · Trạng thái: thăm dò

## Câu hỏi

Agent đã **kiểm** sơ đồ đúng 97–99%. Khi agent tự **sinh** sơ đồ class thì có đúng như vậy không? Luận văn Dokovic (A28) cho LLM sinh sơ đồ chỉ từ code và đạt precision 0.705, recall 0.205.

## Cách làm

- 4 package Java, chọn theo luật ghi trong [make_inputs.py](make_inputs.py): maven `model.building` (32 class, 78 quan hệ), maven `project` (40 class, 76 quan hệ), apollo `biz.service` (19 class, 41 quan hệ), JabRef `gui.fieldeditors` (41 class, 87 quan hệ). Bỏ mall vì không package nào đủ quan hệ nội bộ.
- Nhãn là quan hệ nội bộ package theo Spoon (`depends_on_internal`), cùng nguồn với các thí nghiệm kiểm sơ đồ.
- Agent nhận tên package và danh sách class kèm đường dẫn file. Agent không thấy nhãn. Claude Code sonnet, chỉ Read/Grep/Glob.
- Hai chế độ:
  - **full** ([prompt_full.txt](prompt_full.txt)): liệt kê mọi phụ thuộc trực tiếp.
  - **arch** ([prompt_arch.txt](prompt_arch.txt)): vẽ sơ đồ C3 cho tài liệu kiến trúc, được phép lược quan hệ phụ. Chỉ số chính là precision.
- Đóng băng trước khi chạy: [prereg_sha256.txt](prereg_sha256.txt). Luật quyết định: arch P ≥ 0.85 **và** full F1 ≥ 0.85 thì coi là "sinh cũng gần đúng".

## Kết quả ([score_gen.py](score_gen.py))

| Chế độ | maven0 | maven1 | apollo | JabRef | Tổng P / R / F1 | Chi phí |
|---|---|---|---|---|---|---|
| full | F1 0.945 | 0.938 | 1.000 | 0.891 | 0.909 / 0.961 / **0.934** | $0.94 |
| arch | P 0.800 | 0.831 | 1.000 | 0.878 | **0.869** / 0.706 / 0.779 | $0.19 |
| *A28, LLM chỉ đọc code (tham khảo)* | | | | | *0.705 / 0.205* | |

Theo luật đã đóng băng, kết quả là **sinh cũng gần đúng** (0.869 và 0.934 đều ≥ 0.85).

**Kiểm thêm các quan hệ Spoon không có** (kiểm tự động xem tên class đích có xuất hiện trong code của class nguồn không, đã bỏ comment):
- **full:** 27/27 có tên class đích trong code (6 qua `throws`/`catch`). Đây là lệch quy ước với Spoon, giống các thí nghiệm kiểm sơ đồ trước, không phải agent bịa. Tính theo cách này thì precision gần 1.0.
- **arch:** 13/30 có tên trong code. **17/229 quan hệ (7.4%) không có tham chiếu trực tiếp nào**, ví dụ `ModelProcessor -> ModelSource`, `ProjectUtils -> MavenProject`. Đây có thể là quan hệ "theo khái niệm" agent tự thêm cho dễ hiểu. Chưa kiểm tay từng quan hệ.

## Đọc kết quả thế nào

- Agent có công cụ đọc code sinh sơ đồ class tốt hơn hẳn LLM trong A28. Khoảng cách "sinh sai nhiều" mà A28 cho thấy phần lớn đã khép lại.
- Chỗ còn hở: khi vẽ **sơ đồ cho tài liệu**, khoảng 7% quan hệ không có căn cứ trực tiếp trong code. Đây đúng là chỗ một bước kiểm từng quan hệ bắt được, nhưng tỉ lệ nhỏ.
- Recall của chế độ arch (0.71) thấp là do được phép lược quan hệ, không tính là lỗi.

## Giới hạn

- n = 1, mỗi cấu hình chạy 1 lần; 4 package, tất cả là Java.
- Kiểm "có căn cứ" bằng tìm tên class trong code, chưa đọc tay. Có tên trong code chưa chắc là phụ thuộc thật (ví dụ chỉ trùng tên), và quan hệ qua wildcard import hoặc kiểu lồng nhau có thể bị đếm sai.
- JabRef không có `.git`; bản code theo pilot/05 là ArDoCo/jabref `6269698`, chưa xác nhận lại.
