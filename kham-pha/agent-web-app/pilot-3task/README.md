# Chạy thử 3 task đầu Web-Bench với Claude Code (2026-12-24)

[← Khảo sát H1](../00-tom-tat.md) · Mục đích: kiểm tra harness chạy được và đo chi phí, **không phải kết luận về độ khó**

## Thiết lập

- Web-Bench commit `7b31ca2`, project `@web-bench/react`, task 1–3 (cả 3 đều mức `easy`; project có 5 easy, 5 moderate, 10 challenging). Harness gốc của Web-Bench, `retry` mặc định 2 (Pass@2), task chạy nối tiếp, hỏng thì dừng.
- Agent: Claude Code 2.1.348, `--model sonnet`, chỉ công cụ đọc/ghi file trong thư mục làm việc, không chạy lệnh (giống Web-Agent của paper: agent sửa file, harness tự build và test). Server: [claude_agent_server.py](claude_agent_server.py), cấu hình: [config.json5](config.json5), SHA-256: [prereg_sha256.txt](prereg_sha256.txt).
- Kiểm harness trước: lời giải mẫu của project qua 8/8 test của task 1–3; bản khởi đầu trống hỏng test task 1.
- Máy: macOS arm64, Node 26. Playwright tự cài Chromium bị treo ở bước giải nén, phải tải zip và giải nén tay.

## Kết quả (n = 1)

| Task | Mức | Lần 1 | Thời gian agent | Lượt tool | Chi phí |
|---|---|---|---|---|---|
| task-1 | easy | qua | 16.5 s | 10 | $0.072 |
| task-2 | easy | qua | 18.1 s | 12 | $0.074 |
| task-3 | easy | qua | 23.4 s | 14 | $0.093 |

Tổng $0.24 theo giá API. Log từng lượt gọi: [calls_r1.jsonl](calls_r1.jsonl).

## Đọc kết quả

- 3/3 task dễ qua ngay lần đầu. Chưa nói được gì về độ khó: 15/20 task của project này là moderate hoặc challenging.
- Ước chi phí (ngoại suy từ 3 task dễ, task khó có thể đắt hơn): khoảng $0.08 mỗi lượt, nên một project 20 task khoảng $2–4, toàn bộ 50 project khoảng $100–200 nếu agent đi hết.
