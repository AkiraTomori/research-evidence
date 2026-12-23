# Nhật ký quyết định nghiên cứu (Research Decision Log)

[← Về trang chính](RESEARCH_CONTEXT.md)

## Các trạng thái

Tên trạng thái giữ nguyên tiếng Anh. Phần ý nghĩa là **định nghĩa đề xuất, cần xác nhận**.

| Trạng thái | Ý nghĩa |
|---|---|
| `Exploring` | Mới được nhắc đến hoặc đang khảo sát |
| `Shortlisted` | Được giữ lại sau khi thu hẹp |
| `Baseline Verification` | Đang kiểm tra baseline có chạy được không |
| `Reproduced` | Đã chạy được baseline và có ghi lại bằng chứng |
| `Experimenting` | Đang chạy cheap experiment hoặc thí nghiệm nghiên cứu |
| `Selected` | Người dùng đã chọn một cách rõ ràng |
| `Rejected` | Đã loại, có ghi lý do |
| `On Hold` | Tạm dừng |

## Nhật ký

Chỉ thêm dòng mới ở cuối, không sửa dòng cũ. Cột **Bước tiếp theo** do agent đề xuất, người dùng chưa phê duyệt.

| Ngày | Hướng nghiên cứu | Quyết định / Quan sát | Bằng chứng | Trạng thái | Bước tiếp theo |
|---|---|---|---|---|---|
| 2026-12-11 | Domain: Repository Understanding | Người dùng chọn Repository Understanding làm domain **ưu tiên khảo sát** (research brief); chưa chọn đề tài | Research brief của người dùng, 2026-12-11 | `Exploring` | Đọc [tóm tắt khám phá](kham-pha/repository-understanding/00-tom-tat.md) |
| 2026-12-11 | D1. Task-aware repository context retrieval | Hoàn thành khảo sát tài liệu: 2 nguồn độc lập cho thấy retriever tốt nhất khác nhau theo task; trần oracle-per-task ước lượng ~0.297 so với 0.238 MRR (cận trên lạc quan) | [05-ung-vien-gap G1, G2](kham-pha/repository-understanding/05-ung-vien-gap.md) | `Exploring` | Chạy baseline lexical/BM25/RepoMap của ARB bằng CPU |
| 2026-12-11 | D2. Evidence-grounded repository comprehension | Hoàn thành khảo sát tài liệu: chưa thấy benchmark đo độ đúng của trích dẫn; bằng chứng về vấn đề còn gián tiếp | [05-ung-vien-gap G3](kham-pha/repository-understanding/05-ung-vien-gap.md) | `Exploring` | Đọc full text SWE-QA; xem output DeepRepoQA |
| 2026-12-11 | D3. Temporal & version-aware understanding | Hoàn thành khảo sát tài liệu: bằng chứng chỉ có ở completion (n = 17); tác giả đã nêu hướng mở rộng nên rủi ro trùng lặp cao | [05-ung-vien-gap G4](kham-pha/repository-understanding/05-ung-vien-gap.md) | `Exploring` | Liên hệ tác giả xin artifact; nhắm vào QA/localization |
| 2026-12-11 | D4. Change ripple / co-change (mới) | Phát hiện trong khảo sát: agent bỏ sót tài liệu đi kèm và file mới | [05-ung-vien-gap G5](kham-pha/repository-understanding/05-ung-vien-gap.md) | `Exploring` | Kiểm tra corpus ARB có git history không |
| 2026-12-11 | D5. Context interaction ngoài completion | Ghi nhận nhưng không khuyến nghị: chi phí tính toán vượt nguồn lực sinh viên | [06-so-sanh-huong](kham-pha/repository-understanding/06-so-sanh-huong.md) | `Exploring` | Không có (chờ người dùng quyết định) |
| 2026-12-11 | D1. Task-aware repository context retrieval | Sửa ước lượng ở dòng trước: trần oracle-per-task là ~0.298 MRR (edit2ripple dùng nomic-embed-code 0.2860, không phải Qwen3-4B 0.2791); các số đã đối chiếu văn bản gốc | [04-phan-tich-that-bai HF04](kham-pha/repository-understanding/04-phan-tich-that-bai.md) | `Exploring` | Không đổi |
| 2026-12-11 | D4. Change ripple / co-change | Vòng tìm kiếm thứ hai: lan truyền thay đổi trong code đã có nhiều công trình (CodePlan, Coeditor, Next Edit Prediction); phần còn mở thu hẹp về file không phải code và file mới | [05-ung-vien-gap G5](kham-pha/repository-understanding/05-ung-vien-gap.md) | `Exploring` | Đọc CodePlan, Coeditor trước khi đầu tư |
