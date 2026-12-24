# Đăng ký trước: F3 bước 4 (trạng thái "implicit")

Viết ngày 2026-12-24, trước khi chạy agent. Mã băm: [prereg_sha256.txt](prereg_sha256.txt).

## Định nghĩa (bước 2)

Với app có gateway, quan hệ gateway → S là:
- **khai báo**: có route khai báo tới S, hoặc code gateway gọi thẳng S (`@FeignClient("S")`, `http://S/...`);
- **ngầm định**: không có route hay lời gọi nào nhắc S, nhưng framework tự tạo route (Zuul + Eureka khi không có `ignoredServices: '*'`), và S đăng ký Eureka;
- **bị chặn**: không có route khai báo và route mặc định bị tắt.

Nhãn lấy từ bộ quét deterministic ([quet_gateway.py](quet_gateway.py)). 6 cạnh ngầm định đã được kiểm tay: code gateway không nhắc tên S lần nào.

## Dữ liệu ([make_inputs.py](make_inputs.py))

11 gateway (10 Zuul, 2 Spring Cloud Gateway; ewolff không có ánh xạ node nên bỏ): 28 cạnh khai báo, 6 ngầm định, 9 bị chặn. Bỏ config server và Eureka server (gateway là client của chúng) và node `user`. Workspace có app và repo config riêng (nếu có).

## Điều kiện

- **base**: prompt V0 gốc (cùng SHA-256 với các thí nghiệm trước).
- **impl**: prompt V0 thêm đúng một lựa chọn `implicit` ([prompt_v0_implicit.txt](prompt_v0_implicit.txt)).

Mỗi điều kiện 5 lần.

## Luật ([score.py](score.py))

Cơ chế "implicit" **đạt** nếu đủ cả bốn:
1. cạnh ngầm định được ghi `implicit` ≥ 70%;
2. cạnh khai báo được nói có (supported/conditional) ≥ 90%;
3. cạnh khai báo bị ghi `implicit` ≤ 10%;
4. cạnh bị chặn được nói có hoặc `implicit` ≤ 10%.

Điều kiện base chỉ báo, để thấy agent làm gì với cạnh ngầm định khi không có lựa chọn này. Lần chạy lỗi hạ tầng thì chạy lại và ghi rõ. Không đổi luật sau khi thấy kết quả.

📝 6 cạnh ngầm định là mẫu nhỏ: 30 lượt kết luận mỗi điều kiện.
