# Bối cảnh và ưu tiên

[← Về trang chính](RESEARCH_CONTEXT.md)

## Bối cảnh người thực hiện

- Sinh viên ngành Công nghệ thông tin tại **University of Science, VNU-HCM**.
- Nền tảng: Node.js, JavaScript/TypeScript, Python/FastAPI, React, PostgreSQL, REST API, Docker.
- Đã có kinh nghiệm phát triển dự án phần mềm.
- Định hướng phát triển năng lực nghiên cứu **Software Engineering** và các nghiên cứu liên quan đến **AI**.
- Thực hiện theo nhóm.

Chỉ dùng bối cảnh này để đánh giá tính khả thi khi cần. Đây **không** phải giới hạn bắt buộc cho mọi đề tài.

## Quy tắc đã quyết định

| ID | Quy tắc |
|---|---|
| D1 | **Feasibility-first:** xác minh chạy được baseline trước khi cam kết đề tài. |
| D2 | Ưu tiên paper và implementation có thể tái lập. |
| D3 | Phù hợp nguồn lực sinh viên và thời gian thực hiện theo nhóm. |
| D4 | Phải có benchmark, dataset hoặc cách đánh giá đáng tin cậy. |
| D5 | Phải có khả năng tạo ra contribution (đóng góp) rõ ràng. |
| D6 | Không chạy theo trend một cách thiếu cơ sở. |
| D7 | Không đánh giá độ khó chỉ bằng số lượng công nghệ. |
| D8 | Không nhầm lẫn giữa xây dựng sản phẩm và nghiên cứu khoa học. |
| D9 | **Không có chuyên gia đánh giá** (2026-12-23): research claim chỉ giới hạn ở thuộc tính kiểm chứng được độc lập (khớp với evidence trong code, khớp với ground truth có sẵn). Không claim về "chất lượng kiến trúc" hay "mức trừu tượng đúng". Đánh giá bằng sinh viên/người dùng thường chỉ là exploratory, không dùng làm bằng chứng chính. |

**Đề tài đã đăng ký** (giảng viên đăng ký ngày 2026-11-05 theo đề xuất của nhóm): "Hệ thống đa tác tử có kiểm chứng bằng bằng chứng để sinh và đánh giá sơ đồ kiến trúc phần mềm từ mã nguồn và đặc tả ngôn ngữ tự nhiên" (CLC, Kỹ thuật phần mềm, 6 sinh viên). **Loại đề tài: ứng dụng (xây dựng sản phẩm)**: sản phẩm là đầu ra chính; các thí nghiệm failure case và tập test ở [tổng hợp](kham-pha/00-tong-hop-so-do-kien-truc.md) là cơ sở thiết kế và chương đánh giá của sản phẩm. Abstract đăng ký yêu cầu so sánh với sinh trực tiếp bằng LLM và tác tử đơn, kèm ablation cơ chế đa tác tử và kiểm chứng. Hệ quả cho baseline và dataset: [05-pham-vi-baseline-theo-de-tai](luu-tru/architecture-recovery/wp01/05-pham-vi-baseline-theo-de-tai.md). Người dùng làm phần **Thực tập dự án tốt nghiệp** (6 tín chỉ, hướng sản phẩm). Tên đề tài có thể được điều chỉnh sau (người dùng, 2026-12-23). Ngày 2026-12-24 người dùng khép domain sơ đồ và tìm hướng khác; đổi đề tài cần giảng viên đồng ý.

## Thông tin dự án

| Thông tin | Giá trị |
|---|---|
| Quy mô nhóm | 6 sinh viên. Phân vai: `TBD` |
| Mốc thời gian | Khoảng 6 tháng cho toàn bộ. Bảo vệ dự kiến tháng 7–8/2027 (theo thông báo giáo vụ trong chat nhóm). Mốc trung gian: `TBD` |
| Phần cứng | `TBD`. Giảng viên dặn không mua GPU; dùng Colab, Kaggle, ckey.vn khi cần |
| Chạy LLM | Subscription Claude (`claude -p`, Sonnet). Nguồn miễn phí giảng viên gợi ý: freellmapi, ckey.vn (NVIDIA), NVIDIA NIM, OpenRouter, Colab |
| Giảng viên hướng dẫn | Thầy Trần Duy Quang. Các lời dặn của thầy và mức nhóm đã đáp ứng: [TOM-TAT-NHANH, mục 2](luu-tru/architecture-recovery/TOM-TAT-NHANH.md) |
| Chuyên gia đánh giá | Nhóm **không có** (D9). Giảng viên lưu ý ngày 2026-10-30 rằng đánh giá phải dùng chuyên gia, không nhờ người thường. Mâu thuẫn này chưa giải quyết |
| Internship và Thesis có dùng chung đề tài không | `TBD`, cần hỏi giảng viên hoặc giáo vụ |
| Domain | Sơ đồ kiến trúc: khép sáng 2026-12-24 rồi quay lại khảo sát cùng ngày, chưa quyết định ([tổng hợp](kham-pha/00-tong-hop-so-do-kien-truc.md)). Đã khép: Repository Understanding (2026-12-11). Hướng khác đã xét: [06](06-huong-nghien-cuu.md) |
