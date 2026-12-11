# Tiêu chí chọn paper, baseline và benchmark

[← Về trang chính](RESEARCH_CONTEXT.md)

## Tiêu chí lựa chọn

- [ ] Paper từ **năm 2025 trở đi**, khi phù hợp với chủ đề.
- [ ] Có **source code công khai**.
- [ ] Có **benchmark hoặc dataset** đủ rõ ràng.
- [ ] Có **hướng dẫn tái lập** thí nghiệm.
- [ ] Chạy được trong giới hạn **phần cứng và thời gian** của nhóm.
- [ ] Kiểm tra được **Input, Output, Dependencies, Runtime, Evaluation Metrics**.

## Quy tắc xác minh

- Đối chiếu paper với **implementation thực tế**.
- **Không** kết luận baseline khả thi chỉ dựa trên abstract, README hoặc việc repository tồn tại.
- Nếu baseline không chạy được: phân tích nguyên nhân, thử phương án thay thế hoặc **reproduction một phần** trước khi loại bỏ hướng nghiên cứu.

## Ghi lại kết quả kiểm tra

Dùng [mẫu kiểm tra baseline](mau/kiem-tra-baseline.md).
