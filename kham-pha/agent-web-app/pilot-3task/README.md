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

## Lượt 2: cả 20 task project react (2026-12-24)

Cấu hình giống lượt 1, chỉ đổi `endTask` thành `task-20` ([config_r2_20task.json5](config_r2_20task.json5), SHA-256: [prereg_r2_sha256.txt](prereg_r2_sha256.txt)). Lời giải mẫu qua 59/59 test của 20 task. Model thực tế (theo log của harness): `claude-sonnet-5-5`, Claude Code dùng thêm `claude-haiku-5-5` cho việc phụ.

| Chỉ số (theo báo cáo của harness) | Kết quả |
|---|---|
| pass@1 | **40%** |
| pass@2 | **100%** |
| error@1 | 5% |
| Task qua ngay lần đầu | 19/20 (chỉ task-9 hỏng lần đầu, qua ở lần 2) |
| Chi phí | $1.45 theo giá API, 21 lượt gọi, tổng 371 giây agent |

Báo cáo gốc: [report_r2_20task.md](report_r2_20task.md). Log từng lượt: [calls_r2_20task.jsonl](calls_r2_20task.jsonl).

**Cách đọc pass@1 = 40%:** Web-Bench tính pass@1 theo chuỗi: task nối tiếp nhau, nên nếu không có lần thử lại thì project dừng ở task hỏng đầu tiên. Task-9 hỏng lần đầu nên pass@1 chỉ tính 8/20. Thực tế agent làm đúng 19/20 task ngay lần đầu, và với một lần phản hồi lỗi test thì xong cả 20/20. Con số 13.4% của WatchPoint (Sonnet 4.6) cũng tính theo cách này.

**Đọc kết quả (n = 1, một project):** với model hiện tại, project react gần như đã được giải: lỗi duy nhất được sửa ngay khi nhận thông báo lỗi test. Chưa biết các project khác (backend, canvas, three.js) có khó hơn không.

## Lượt 3: expressjs và threejs (2026-12-24)

Cấu hình giống lượt 2, chạy hai project liền nhau, không giới hạn task ([config_r3_express_three.json5](config_r3_express_three.json5), SHA-256: [prereg_r3_sha256.txt](prereg_r3_sha256.txt)). Lời giải mẫu qua hết test: expressjs 92/92, threejs 70/70.

| Project | Loại | pass@1 (harness) | pass@2 (harness) | Qua ngay lần đầu | Hỏng hẳn |
|---|---|---|---|---|---|
| expressjs | backend (Express, SQLite) | 25% | **100%** | 17/20 | không |
| threejs | đồ hoạ 3D (game rắn), 15/21 task khó | 20% | **65%** | 12/15 bước đã chạy | task-14, dừng project |

Chi phí lượt 3: $2.92 theo giá API, 41 lượt gọi. Báo cáo gốc: [report_r3_expressjs.md](report_r3_expressjs.md), [report_r3_threejs.md](report_r3_threejs.md). Log: [calls_r3_express_three.jsonl](calls_r3_express_three.jsonl).

**Các lần hỏng ở lần đầu đều sửa được bằng một thông báo lỗi**, trừ threejs task-14. Ví dụ threejs task-5: đề nói "đầu ở trên, đuôi ở dưới", lần 1 agent đặt thân theo trục Y (chìm dưới sàn); lần 2, sau khi thấy lỗi test, agent tự suy ra "camera nhìn từ +z nên +z là phía dưới màn hình" và chỉ sửa một dòng.

**Threejs task-14 (xoay camera bằng chuột, di chuyển ngang theo hướng camera) hỏng cả 2 lần**, ở cùng một test (`task-14.spec.js:134`): test lấy ba góc Euler của camera (rotation x, y, z) làm như một vector hướng, rồi đòi vector di chuyển phải vuông góc với nó (nhận 0.90 rad, cần 1.57 rad). Góc Euler không phải vector hướng, nên test này có vẻ đang kiểm một cách cài đặt cụ thể (của lời giải mẫu) chứ không kiểm hành vi. Đây là nhận định của agent, chưa có người thứ hai kiểm. 59/60 test khác của task 1–14 đều qua. Code lần 2 của agent: [threejs_task14_attempt2_control.js](threejs_task14_attempt2_control.js).

## Tổng hợp 3 project (61 task, n = 1)

- Tính theo task: 48/55 task qua ngay lần đầu; 54/55 task qua trong 2 lần; lần hỏng hẳn duy nhất là threejs task-14, nơi test có vẻ không đo đúng hành vi.
- Theo chỉ số của harness: pass@2 là 100%, 100%, 65%; pass@1 (tính theo chuỗi) là 40%, 25%, 20%.
- Tổng chi phí cả ba lượt: $4.61 theo giá API.
- **So với điều kiện dừng đã chốt (từ 85% trở lên thì bỏ):** tính theo task, agent đạt 98% khi có một lần phản hồi lỗi. Không thấy kiểu lỗi nào lặp lại để một hệ thống có thể sửa. Theo tiêu chí đó, H1 chạm trần với model hiện tại (`claude-sonnet-5-5`).
