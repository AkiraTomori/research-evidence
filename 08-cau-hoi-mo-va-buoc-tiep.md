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

1. **Điền các ràng buộc dự án** còn thiếu. Chưa có chúng thì chưa đánh giá được tính khả thi.
2. **Xác minh ba benchmark đã nêu** (AsynCodeBench, CooperBench, OSWorld): paper gốc, source code, license, yêu cầu chạy, chi phí, metrics.
3. **Khảo sát nhẹ từng hướng:** vài paper ứng viên (từ 2025 trở đi khi phù hợp) có code công khai, ghi kèm nguồn.
4. **Điền một [thẻ ý tưởng](mau/the-y-tuong.md) cho mỗi ý tưởng còn lại**, viết Kill Criterion *trước* khi thử nghiệm.
5. **Thu hẹp còn 3–5 hướng**, người dùng quyết định.
6. **Kiểm tra baseline ở mức tối thiểu** ([mẫu](mau/kiem-tra-baseline.md)) cho 1–2 hướng.
7. **Chạy cheap experiment trong 1–2 tuần**, sau đó so sánh bằng chứng.
8. **Người dùng chọn đề tài.** Agent không được tự chọn.

## Tiếp tục, thu hẹp hay loại bỏ?

Ngưỡng cụ thể: `TBD`, cần đặt riêng cho từng ý tưởng.

Quy tắc duy nhất đã thống nhất: baseline không chạy được **chưa đủ** để loại một hướng, trừ khi đã phân tích nguyên nhân và thử phương án thay thế hoặc reproduction một phần ([tiêu chí](04-tieu-chi-paper-baseline.md)).
