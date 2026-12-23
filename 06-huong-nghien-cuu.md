# Các hướng nghiên cứu (cập nhật 2026-12-23)

[← Về trang chính](RESEARCH_CONTEXT.md)

Domain đang làm: sinh và kiểm chứng sơ đồ kiến trúc phần mềm từ code. Chi tiết và bằng chứng: [kham-pha/architecture-recovery/](kham-pha/architecture-recovery/00-tom-tat.md). Khảo sát Repository Understanding (2026-12-11) đã khép lại: [luu-tru/repository-understanding/](luu-tru/repository-understanding/00-tom-tat.md).

Chưa chọn trọng tâm. Ba hướng dưới đây cùng dùng chung dữ liệu, baseline và bộ kiểm đã có; khác nhau ở chỗ đóng góp nằm đâu. Người dùng (và giảng viên) quyết định.

## Hướng A. Agent sinh sơ đồ tốt hơn baseline

| Mục | Nội dung |
|---|---|
| Đóng góp sẽ là | Agent (hoặc nhiều agent) vẽ sơ đồ đúng hơn CIAO, ArchView, B1, B2 |
| Bằng chứng ủng hộ | Ở mức class, LLM chỉ đọc code đạt precision 0.705, recall 0.205 (540 sơ đồ Dokovic); B2 khám phá nông (dừng sau 4–10 lượt) |
| Bằng chứng chống | Ở mức service, baseline gần đúng hết: CIAO 1.00/1.00 trên MediaStore, TeaStore; 6/6 apollo; B2 12/12 mall. Multi-agent không tốt hơn single-agent (Code2UML 0.35 so với 0.671, đắt gấp 18 lần; bài C4 agents; bài Anthropic giảng viên gửi 2026-10-31) |
| Trạng thái | `Exploring`, khó chứng minh ở mức service |

## Hướng B. Công cụ kiểm sơ đồ với code

| Mục | Nội dung |
|---|---|
| Đóng góp sẽ là | Nhận một sơ đồ (người vẽ hoặc LLM sinh) và repo, báo từng quan hệ phụ thuộc có bằng chứng hay không, quan hệ nào thiếu, quan hệ nào chỉ đúng khi bật cấu hình |
| Bằng chứng ủng hộ | Sơ đồ lệch code ở mọi nguồn đã kiểm: PCM ArDoCo (4/4 dự án), microSecEnD (42% đảo chiều), JabRef (code vi phạm 6/9 quy tắc), sơ đồ chủ repo apollo (2018, cũ) và mall (vẽ Logstash đang tắt); sơ đồ LLM có khoảng 30% quan hệ không có trong code |
| Đã có | Bộ kiểm `build_gt.py` và bộ kiểm Spring: precision cao (mẫu 15/15), recall thấp (sót 5/10 mẫu) |
| Phần khó còn lại | Quan hệ không đi qua import: gọi qua URL, kết nối khai báo trong cấu hình, cờ profile, SpEL |
| Trạng thái | `Exploring`. Nếu chọn, có thể phải chỉnh tên đề tài |

## Hướng C. Kết hợp: agent sinh, bộ kiểm duyệt từng quan hệ trong vòng sinh

| Mục | Nội dung |
|---|---|
| Đóng góp sẽ là | Sơ đồ mà mỗi quan hệ có bằng chứng đã được bộ kiểm (không dùng LLM) xác nhận; so với CIAO và B2 về độ đúng, tỉ lệ bằng chứng đúng, chi phí, độ ổn định trên repo lớn |
| Bằng chứng ủng hộ | Prototype sửa được 5/5 quan hệ có bằng chứng sai; CIAO nguyên bản trả tài liệu rỗng ở 2/2 repo lớn; B2 rẻ ($0.07) nhưng có bằng chứng không chứng minh được; 6.7% trích dẫn LLM nói về sai thành phần |
| Bằng chứng chống | Vòng sửa không tìm được quan hệ bị thiếu (TeaStore đứng ở recall 0.76); bộ kiểm recall thấp nên không bác cứng được quan hệ "không có bằng chứng" |
| Trạng thái | `Exploring`. Khớp tên đề tài đã đăng ký; chữ "đa tác tử" cần cân nhắc theo bằng chứng của hướng A |

## Gap ứng viên từ WP01 và trạng thái hiện tại

Định nghĩa đầy đủ: [03-phan-tich-gap-so-bo](kham-pha/architecture-recovery/wp01/03-phan-tich-gap-so-bo.md).

| Gap | Nội dung | Trạng thái |
|---|---|---|
| G1 | Quan hệ không có căn cứ trong sơ đồ LLM sinh, và kiểm chứng deterministic giảm được bao nhiêu | Kill criterion không bị kích hoạt: tỉ lệ không có căn cứ khoảng 30% ở mức class (ngưỡng loại là < 5%). Ở mức service tỉ lệ thấp. Nền của hướng B và C |
| G2 | Benchmark có truy vết | Đã có đáp án cho ArDoCo, microSecEnD (làm sạch), G-R2A, apollo, mall. Giữ làm phần phụ |
| G3 | Đối chiếu tài liệu với code ở mức quan hệ | Lệch có thật ở mọi nguồn đã kiểm (xem hướng B); LLM phát hiện lệch tốt khi được đưa mô hình và code. Gộp vào hướng B |
| G4 | Mức trừu tượng | `On Hold` (cần chuyên gia, D9) |
