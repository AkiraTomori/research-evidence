# Câu hỏi mở và các bước tiếp theo

[← Về trang chính](RESEARCH_CONTEXT.md)

## Câu hỏi nghiên cứu còn mở

1. Baseline nào có khả năng chạy được trong điều kiện thực tế?
2. Paper nào có implementation đáng tin cậy?
3. Benchmark nào phù hợp với research question?
4. Research gap nào có thể kiểm chứng?
5. Có thể thực hiện cheap experiment nào trong 1–2 tuần?
6. Điều kiện nào khiến nhóm nên tiếp tục, thu hẹp hoặc loại bỏ một hướng?

Thông tin dự án còn thiếu được liệt kê tại [01-boi-canh-va-uu-tien.md](01-boi-canh-va-uu-tien.md).

## Các bước tiếp theo, theo thứ tự ưu tiên

*Do agent đề xuất, người dùng chưa phê duyệt.*

> **Cập nhật 2026-12-23 (sau WP03 và hai prototype):** việc trước WP04, chưa duyệt:
> 1. Người dùng chốt: ~~danh sách baseline chính thức~~ (đã chốt 2026-12-23: B1, B2, CIAO; thêm Code2DFD trên microSecEnD); ~~có áp dụng R3–R8 khi chấm không~~ (đã chốt 2026-12-23: báo cả điểm chặt và điểm theo quy ước); trọng tâm đề tài (agent, bộ kiểm hay kết hợp).
> 2. Chốt giao thức chạy (số lần lặp, model, đóng băng prompt và script chấm bằng SHA-256) và lập bảng chi phí trước khi chạy tập test.
> 3. Song song: người thứ hai gán nhãn phiếu mù MediaStore theo [hướng dẫn](kham-pha/architecture-recovery/proto-huong3/labeling-guide.md), duyệt các cạnh microSecEnD bị bộ kiểm Spring thấy ngược chiều.
>
> Câu hỏi mở mới: nếu bộ kiểm nằm trong hệ thống thì kết quả no_evidence xử lý thế nào (bác hay chỉ đánh dấu chưa xác nhận), khi bộ kiểm Spring bỏ sót 5/10 mẫu? Cơ chế nào tìm cạnh thiếu, khi phản hồi của bộ kiểm chỉ sửa được bằng chứng sai?

> **Cập nhật 2026-12-23 (sau pilot):** đề tài đã đăng ký. Bước tiếp theo đề xuất (chưa duyệt):
> 1. Người dùng chốt quy ước chiều mũi tên (ai gọi ai, hay dòng dữ liệu như microSecEnD).
> 2. Chạy B1/B2 trên 2 dự án ArDoCo (code + SAD) để kiểm tra phần "đặc tả NL" của đề tài.
> 3. Thêm 1 app lớn hơn context window (piggymetrics, 83k token) và chạy lặp ×3 ở chỗ có điểm gãy.
> 4. Viết bộ kiểm chứng *nội dung* evidence (dòng trích có thật sự chứng minh mũi tên không). *Đã làm thử cho 3 dự án Java, kèm GT mũi tên: [04-gt-kiem-chung](kham-pha/architecture-recovery/pilot/04-gt-kiem-chung.md). Còn lại: tự suy marker kênh, cho người duyệt GT. Đã kiểm mù trên JabRef: [05](kham-pha/architecture-recovery/pilot/05-jabref-kiem-mu.md).*
>
> Tiến độ: [tóm tắt domain](kham-pha/architecture-recovery/00-tom-tat.md).

> **Cập nhật 2026-12-23:** domain được thu hẹp về Architecture Recovery. WP01 đã xong; câu hỏi mở và kế hoạch WP02 nằm ở [04-cau-hoi-mo-va-ke-hoach-wp02](kham-pha/architecture-recovery/wp01/04-cau-hoi-mo-va-ke-hoach-wp02.md). Việc đầu tiên thuộc về người dùng: xác nhận Gate 1, ngân sách API và việc tải dữ liệu lớn.

> **Cập nhật 2026-12-11:** bước 2–3 đã làm cho domain Repository Understanding ([tóm tắt khám phá](luu-tru/repository-understanding/00-tom-tat.md)). Kế hoạch chi tiết cho bước 4–7 của domain này nằm ở [lộ trình](luu-tru/repository-understanding/07-lo-trinh.md). Câu hỏi còn thiếu bằng chứng của domain cũng được liệt kê ở đó.

1. **Điền các ràng buộc dự án** còn thiếu. Chưa có chúng thì chưa đánh giá được tính khả thi.
2. **Lập bản đồ hướng nghiên cứu** (bước MAP ở [03](tham-khao/03-quy-trinh-chon-de-tai.md)) và ghi vào [06](06-huong-nghien-cuu.md).
3. **Khảo sát nhẹ từng hướng:** vài paper ứng viên (từ 2025 trở đi khi phù hợp) có code công khai, ghi kèm nguồn.
4. **Điền một [thẻ ý tưởng](tham-khao/mau/the-y-tuong.md) cho mỗi ý tưởng còn lại**, viết Kill Criterion *trước* khi thử nghiệm.
5. **Thu hẹp còn 3–5 hướng**, người dùng quyết định.
6. **Kiểm tra baseline ở mức tối thiểu** ([mẫu](tham-khao/mau/kiem-tra-baseline.md)) cho 1–2 hướng.
7. **Chạy cheap experiment trong 1–2 tuần**, sau đó so sánh bằng chứng.
8. **Người dùng chọn đề tài.** Agent không được tự chọn.

## Tiếp tục, thu hẹp hay loại bỏ?

Ngưỡng cụ thể: `TBD`, cần đặt riêng cho từng ý tưởng.

Quy tắc duy nhất đã thống nhất: baseline không chạy được **chưa đủ** để loại một hướng, trừ khi đã phân tích nguyên nhân và thử phương án thay thế hoặc reproduction một phần ([tiêu chí](tham-khao/04-tieu-chi-paper-baseline.md)).
