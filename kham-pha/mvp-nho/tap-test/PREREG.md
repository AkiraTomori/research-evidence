# PREREG: tập test MVP (chốt 2026-12-24, trước khi chạy lượt nào)

**Câu hỏi:** Trên package mới, MVP có (1) không bỏ nhầm quan hệ có thật và (2) không để ở nhóm trực tiếp quan hệ nào thiếu dấu vết trong code không?

**Dữ liệu:** 4 package chưa từng dùng để sinh sơ đồ, chọn bằng luật cơ học trong `make_inputs.py`: mỗi repo lấy package 15–40 class có nhiều quan hệ nội bộ Spoon nhất.
- apollo `common.dto`: 18 class, 16 quan hệ
- jabref `gui`: 24 class, 45 quan hệ
- maven `repository.metadata`: 21 class, 40 quan hệ
- sba `server.services`: 18 class, 18 quan hệ

Class của apollo, maven và sba có thể đã có trong sơ đồ test F1/F2. Ở đó V0 chỉ kiểm quan hệ, không sinh sơ đồ, và luật MVP không được viết từ dữ liệu này.

**Hệ thống đóng băng:** `../archcheck.py`, `../prompt_gen.txt`, `../prompt_verify.txt` (SHA trong `prereg_sha256.txt`). Model sonnet, chế độ sinh, không `--spec`. Mỗi package chạy 5 lần, tổng 20 lượt.

**Nhãn:** quan hệ trực tiếp theo Spoon (`depends_on_internal`).

**Chỉ số và luật:**
- **M1 bỏ nhầm:** số quan hệ có trong nhãn mà bị bỏ, chia cho số quan hệ có trong nhãn được đề xuất. Ngưỡng ≤ 2%.
- **M2 không dấu vết:** số quan hệ ở nhóm trực tiếp mà không dòng bằng chứng nào (±3 dòng) nhắc tên lớp đích. `score.py` kiểm lại độc lập bằng `evidence_ok`. Ngưỡng = 0. Chỉ số này phần lớn đúng theo cách thiết kế (quét trước luôn dẫn dòng có tên đích; luật getter chuyển phần còn lại sang nhóm khác). Mục đích của nó là kiểm việc cài đặt, không phải kiểm agent.
- **Lượt hỏng** (không ra `result.json`): tối đa 2/20.
- **ĐẠT** khi cả M1, M2 và giới hạn lượt hỏng đều đạt. Ngược lại là **KHÔNG ĐẠT**. Không đổi luật sau khi đã thấy kết quả.

**Chỉ báo cáo, không có ngưỡng:**
- M3: quan hệ trực tiếp được giữ mà nhãn không có. Đọc tay từng quan hệ khác nhau và phân loại: nhãn sót (code có tham chiếu thật) hay công cụ sai.
- Số quan hệ ngoài nhãn trước lọc, số quan hệ gián tiếp / cần xem, chi phí theo giá API.
