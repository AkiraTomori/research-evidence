# Câu hỏi mở và bước tiếp theo (cập nhật 2026-12-23)

[← Về trang chính](RESEARCH_CONTEXT.md)

## Quyết định còn mở (của người dùng và giảng viên)

1. **Trọng tâm:** hướng A, B hay C ở [06](06-huong-nghien-cuu.md).
2. **Có giữ chữ "đa tác tử" trong tên đề tài không**, khi số liệu nghiêng về một agent (Code2UML, bài C4 agents, bài Anthropic giảng viên gửi).
3. **Thực tập và khóa luận có dùng chung đề tài không.**
4. **Đánh giá:** giảng viên yêu cầu chuyên gia (2026-10-30), nhóm không có (D9). Cần thống nhất đánh giá bằng đáp án dựa trên code có đủ không.

## Câu hỏi kỹ thuật còn mở

1. Cách nào tìm được quan hệ bị thiếu? Vòng sửa hiện tại chỉ xem lại quan hệ bị bác, nên recall TeaStore đứng ở 0.76.
2. Cách nào kiểm được quan hệ không đi qua import (URL, cấu hình, cờ profile, SpEL)? Đây là chỗ cả Code2DFD, bộ kiểm của nhóm và Spoon đều hụt.
3. Khi bộ kiểm báo "không có bằng chứng", hệ thống bác hay chỉ đánh dấu "chưa xác nhận"? Bộ kiểm Spring sót 5/10 mẫu.
4. Biểu diễn thế nào cho quan hệ chỉ đúng khi bật cấu hình (Logstash ở mall, Eureka ở apollo)?

## Bước tiếp theo (đề xuất, chưa duyệt)

1. Gửi giảng viên tin ngắn: ba chỗ gãy kèm số liệu, hỏi câu 2 ở trên.
2. Xây MVP chạy từ đầu đến cuối: đưa vào một repo, nhận lại sơ đồ mà mỗi quan hệ phụ thuộc có bằng chứng đã được bộ kiểm xác nhận; chạy trên apollo và mall; so với CIAO và B2 bằng số liệu đã có.
3. Song song, nợ cũ: người thứ hai gán nhãn phiếu 48 quan hệ MediaStore theo [hướng dẫn](kham-pha/architecture-recovery/proto-huong3/labeling-guide.md); duyệt luật định chiều microSecEnD (gồm 9 quan hệ petclinic ngược chiều), ánh xạ BBB và G-R2A, mẫu "not_found" của Code2UML.
4. Trước khi chạy tập test (TEAMMATES, JabRef, BigBlueButton): đóng băng giao thức (model, số lần lặp, SHA-256 của prompt và script chấm) và lập bảng chi phí.
5. Cài chế độ chấm hai điểm (chặt và theo quy ước R1–R8) vào script chấm; hiện mới có trong tài liệu.

## Không cần làm thêm

- Đọc thêm tài liệu: ma trận 34 công trình đã đủ. Riêng bài El Outmani (ICSA-C 2026) cần lấy toàn văn qua thư viện hoặc tác giả.
- Chạy thêm baseline ở mức service: apollo và mall cho kết quả như nhau.
