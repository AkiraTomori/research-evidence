# Câu hỏi mở và kế hoạch WP02

[← Tóm tắt WP01](../00-tom-tat.md)

> Kế hoạch này viết ở cuối WP01 và **đã được thực hiện**: WP02 xong ngày 2026-12-23 ([báo cáo](../wp02/00-bao-cao-wp02.md)). Câu trả lời cho từng câu hỏi ghi ngay trong bảng.

## 1. Trạng thái các việc của WP01

| Việc | Trạng thái | Ghi chú |
|---|---|---|
| Kiểm tra ghi chú sẵn có của nhóm | ✅ Xong | Dùng lại P25, P26, P27 từ khảo sát 2026-12-11 |
| Xác minh thông tin thư mục các công trình được nêu tên | ⚠️ Phần lớn | ArchView, Code2UML, CIAO, TransArC, ExArch, SARIF, ArchAgent: đã xác minh. UMLBot: chỉ có trang dự án. text2uml: chỉ có bản ghi Zenodo. |
| Tìm công trình mới và liên quan | ✅ Xong | Tìm thêm 17 công trình; đã chạy citation graph hai đợt (C2, C2b), ma trận nay 34 công trình |
| Ma trận tài liệu | ✅ Xong | [01](01-ma-tran-tai-lieu.md) |
| So sánh phương pháp | ✅ Xong | [02](02-so-sanh-phuong-phap.md) |
| Phân tích gap sơ bộ | ✅ Xong | [03](03-phan-tich-gap-so-bo.md) |
| Đối chiếu số liệu với bảng gốc | ✅ Xong 2026-12-23 | Điều kiện C1, xem [00](../00-tom-tat.md) |
| Đọc full text ArDoCo inconsistency (ICSA 2023) | ✅ Xong 2026-12-23 | Điều kiện C4, xem [A13](01-ma-tran-tai-lieu.md) |

## 2. Câu hỏi chưa giải quyết

### Về tài liệu

| ID | Câu hỏi | Cách trả lời |
|---|---|---|
| Q1 | Có paper nào kiểm chứng quan hệ trong sơ đồ do LLM sinh với static evidence mà vòng tìm kiếm này bỏ sót không? | Citation graph từ Code2UML, ArchView, CIAO, R2ABench (Semantic Scholar, Google Scholar) |
| Q2 | Dòng ArDoCo có phát hiện mâu thuẫn **ở mức quan hệ** không? | Đọc ICSA 2023 và các luận án ở KIT |
| Q3 | Nhóm TUHH (Code2DFD) đã thử LLM trên microSecEnD chưa? | Tìm publication của Schneider và Scandariato 2024–2026. **2026-12-23:** 2 lượt tìm web (một lượt mở rộng) chưa thấy; các bài 2025 của Schneider là kiểm quy tắc microservice (TOSEM) và Node-RED (ARES), không dùng LLM sinh DFD. "Chưa thấy" không có nghĩa là không có |
| Q4 | ArchAgent được nhận ở ICASSP 2026 hay chưa có venue? | Kiểm tra trang arXiv abs và proceedings. **2026-12-23:** arXiv chỉ ghi Comments "to be published in ICASSP 2026", không có journal-ref; chưa thấy trong proceedings ([01](01-ma-tran-tai-lieu.md)) |
| Q5 | UMLBot và text2uml có paper không, có liên quan tới code không? | Hỏi nhóm: ai đưa hai tên này vào, nguồn gốc là gì? |

### Về dữ liệu và baseline (chuyển sang WP02–WP03)

| ID | Câu hỏi |
|---|---|
| Q6 | microSecEnD còn tải được không? Truy vết file/dòng có khớp commit cụ thể của từng app không? |
| Q7 | Static analysis thuần (import graph, MicroDepGraph, Code2DFD) đạt F1 cạnh bao nhiêu trên cùng ground truth? Đây là mốc mà LLM phải vượt. |
| Q8 | Artifact của CIAO, ArchView, Code2UML có chạy lại được không, và tốn bao nhiêu? **Đã trả lời:** cả ba chạy được bằng subscription; CIAO $0.29–9.27 mỗi lượt quy đổi ([pilot/06](../pilot/06-artifact-subscription.md)) |
| Q9 | Có ground truth có truy vết cho ngôn ngữ ngoài Java không (Python, TypeScript)? |

### Về dự án (cần người dùng trả lời)

| ID | Câu hỏi | Vì sao cần |
|---|---|---|
| Q10 | Ngân sách API cho cả dự án là bao nhiêu? **Đã trả lời:** dùng subscription (`claude -p`); giảng viên gợi ý thêm nguồn miễn phí | Quyết định dùng model nào, chạy bao nhiêu repo |
| Q11 | Nhóm có tiếp cận được kiến trúc sư hoặc chuyên gia nào không? **Đã trả lời (2026-12-23): khó có.** | Áp dụng quy tắc D9: giới hạn claim vào các thuộc tính kiểm chứng được. Xem [phần 4 ở 03](03-phan-tich-gap-so-bo.md#phần-4-hệ-quả-của-việc-không-có-chuyên-gia) |
| Q12 | Phần cứng: có máy ≥ 16 GB RAM và khoảng 60 GB trống không? GPU? **Chưa trả lời;** TransArC (khoảng 50 GB) hoãn | Replication package TransArC cần khoảng 50 GB, RAM ≥ 16 GB |
| Q13 | Giảng viên hướng dẫn có yêu cầu gì về loại đóng góp (tool, benchmark, empirical study)? **Đã có định hướng:** xây hệ thống giải một vấn đề có thật, có điểm khác so với giải pháp đã có, có độ đo (chat nhóm 17/09, 13/10, 18/10) | Ảnh hưởng tới việc chọn G1/G2/G3 |

## 3. Kế hoạch đề xuất cho WP02: Audit hệ thống và repository hiện có

*Agent đề xuất; người dùng duyệt và WP02 đã thực hiện ngày 2026-12-23.*

### Mục tiêu

Với mỗi artifact quan trọng, trả lời: **có tồn tại không, chạy được không, input/output thật là gì, có ground truth không, chi phí bao nhiêu.** Không kết luận chỉ dựa trên README (quy tắc ở [04-tieu-chi](../../../tham-khao/04-tieu-chi-paper-baseline.md)).

### Danh sách audit, theo thứ tự ưu tiên

| Ưu tiên | Artifact | Câu hỏi chính | Chi phí ước tính |
|---|---|---|---|
| 1 | [Code2DFD](https://github.com/tuhh-softsec/code2DFD) + [microSecEnD](https://tuhh-softsec.github.io/microSecEnD/) | Chạy được không? Ground truth có file/dòng dùng được không? | CPU, nhỏ |
| 2 | CIAO ([Zenodo 18710540](https://doi.org/10.5281/zenodo.18710540)) | Chạy trên 1 app của microSecEnD; trích cạnh từ PlantUML | Khoảng $1–3 API |
| 3 | ArchView ([Zenodo 18772573](https://zenodo.org/records/18772573)) | Có code của ArchView hay chỉ có dữ liệu? Có view sinh sẵn để phân tích không cần chạy lại không? | Tải dữ liệu; API nếu chạy lại |
| 4 | Code2UML ([uml-study-data](https://github.com/alingabriel743/uml-study-data)) | Có code hay chỉ dữ liệu? Có sơ đồ sinh sẵn để đo lại relationship precision theo cách chặt hơn không? | Nhỏ |
| 5 | ArchAgent benchmark ([arch-eval-benchmark](https://github.com/panrusheng/arch-eval-benchmark)) | Ground truth dạng gì? Dùng được cho chấm tự động không? | Nhỏ |
| 6 | ToCS ([tocs](https://github.com/che-shr-cat/tocs)) | Generator có tái sử dụng để tạo ground truth tổng hợp không? | CPU |
| 7 | R2ABench ([figshare](https://figshare.com/s/01f0a5fb6243a6a60f23)) | Tái sử dụng script L0/L1 (parse PlantUML, so cạnh) được không? | Nhỏ |
| 8 | TransArC replication package | Docker chạy được không? | **Khoảng 50 GB, RAM ≥ 16 GB**: cần xác nhận trước khi tải |
| 9 | SARIF (github anonymous2f4a9d/SARIF_FSE23), SemRef (Zenodo 16150876) | Repo còn tồn tại không? Ground truth 9 hệ thống ở đâu? | Nhỏ |

### Đầu ra của WP02

- Mỗi artifact một bản ghi theo [mẫu kiểm tra baseline](../../../tham-khao/mau/kiem-tra-baseline.md): URL, commit SHA, môi trường, lệnh đã chạy, log, kết quả, thời gian, chi phí.
- Bằng chứng thô (log, output) lưu tách riêng khỏi phần diễn giải.
- Bảng tổng hợp: artifact nào đủ điều kiện làm baseline cho WP04.

### Tiêu chí hoàn thành (acceptance criteria)

- Đã thử ít nhất 5 artifact ưu tiên 1–5, mỗi cái có kết luận *chạy được / chạy được một phần / không chạy được* kèm nguyên nhân.
- Có ít nhất **một** cặp *(hệ thống LLM sinh sơ đồ, ground truth có truy vết)* chạy được từ đầu đến cuối trên ít nhất 1 ứng dụng.
- Không artifact nào bị loại khi chưa phân tích nguyên nhân và thử phương án thay thế.

### Các xác nhận của người dùng trước WP02 (đã có)

1. Gate 1: GO sau khi xong điều kiện C1–C4.
2. Ngân sách: chạy bằng subscription thay cho API trả phí.
3. TransArC (khoảng 50 GB): hoãn.
4. G3: giữ, nay gộp vào hướng B ở [06](../../../06-huong-nghien-cuu.md).
