# Pilot baseline LLM trên microSecEnD (chạy thử, 2026-12-23)

Trạng thái: **khám phá**, mỗi cấu hình chạy 1 lần. Đây không phải kết luận.

## Cách chạy

- **B1, LLM trực tiếp:** đưa toàn bộ code đã làm phẳng (kèm số dòng) vào một prompt, không cho dùng tool.
- **B2, tác tử đơn:** dùng Claude Code headless, chỉ cho tool Read/Grep/Glob, chạy trên một bản copy của repo.
- Cả hai dùng chung prompt ([scripts/prompt_common.txt](scripts/prompt_common.txt)). Yêu cầu trả về JSON gồm components và edges, mỗi mục kèm evidence dạng `file:line`, cùng PlantUML.
- Model `sonnet`, Claude Code 2.1.348, chạy bằng gói subscription. Chi phí API quy đổi (CLI tự báo): $0.04–0.33 mỗi lần chạy.
- Code lấy đúng snapshot đã dùng cho Code2DFD trong WP02 (`artifacts/run_v2023/analysed_repositories`).
- Chấm điểm deterministic ([scripts/score.py](scripts/score.py)):
  - GT = DFD ∪ traceability.
  - Đo node và edge P/R, cả có hướng lẫn vô hướng.
  - Kiểm tra evidence: file có tồn tại không, dòng có nằm trong file không.
- Kết quả thô: [runs/score-all.txt](runs/score-all.txt) và [runs/score-callista-alias.txt](runs/score-callista-alias.txt).

## Kết quả

| App | | Node P/R | Edge có hướng P/R | Edge vô hướng P/R | Evidence hợp lệ |
|---|---|---|---|---|---|
| koushikkothagal (5k token) | B1 | 0.80/0.80 | 0.83/0.83 | 0.83/0.83 | 18/18 |
| | B2 | 0.80/0.80 | 0.83/0.83 | 0.83/0.83 | 11/11 |
| ewolff/microservice-kafka (20k) | B1 | 1.00/1.00 | 0.64/0.58 | **1.00/1.00** | 26/26 |
| | B2 | 1.00/0.88 | 0.40/0.33 | 1.00/0.91 | 20/20 |
| callista/blog-microservices (30k)* | B1 | 1.00/0.94 | 0.58/0.58 | 0.86/0.88 | 73/73 |
| | B2 | 1.00/0.71 | 0.48/0.28 | 0.88/0.52 | 47/47 |
| *Code2DFD 2023 (WP02, cả 17 app, để tham chiếu)* | | 0.97/0.97 | 0.97/0.78 (union) | | |

\* Riêng callista phải dùng alias 1-1 ([scripts/alias_callista.json](scripts/alias_callista.json)), vì prompt bảo model ưu tiên tên trong docker-compose (`pro`, `rec`, …) còn GT dùng tên mô tả. Nếu không có alias thì node P chỉ còn 0.31.

## Điểm gãy quan sát được

1. **Hướng mũi tên (BP4)** là nguồn lỗi lớn nhất. Model vẽ theo chiều "ai gọi ai" (`order → postgres`, `service → config_server`). GT microSecEnD lại vẽ theo chiều dòng dữ liệu của DFD (`postgres → order`, `config_server → service`). Đây là hai quy ước khác nhau, chưa hẳn là lỗi. Đề tài phải chốt một quy ước trước khi so sánh.
2. **Đặt tên** cũng làm điểm sập. Không chuẩn hóa tên thì F1 vô nghĩa. Cần có bước ánh xạ tên và ghi rõ trong log.
3. **Tác tử đơn khám phá nông.** B2 chỉ dùng 4–6 lượt rồi dừng, nên ở callista nó bỏ sót cả cụm ELK (logstash, elasticsearch, kibana) và user (edge recall 0.52). Ở cấu hình này, B2 kém B1 dù repo vẫn vừa context window.
4. **Không thấy bịa (BP1/BP7):** 0 thành phần không tồn tại, và 195/195 evidence trỏ đúng file và dòng có thật. Lưu ý là bước kiểm tra này chưa xác nhận *nội dung* dòng đó có thực sự chứng minh mũi tên hay không.
5. **"FP" chưa chắc là sai.** Lấy ví dụ `product_service → rabbitmq` ở callista: model trích `build.gradle:50 spring-cloud-starter-bus-amqp`. Mũi tên này có bằng chứng thật nhưng gián tiếp, còn GT không có. Đây đúng là loại cạnh "không xác định được bằng static analysis" đã nêu trong [03-phan-tich-gap-so-bo.md](../wp01/03-phan-tich-gap-so-bo.md). GT cũng có lỗi gõ (`product_servive`).
6. **Mũi tên bị sót (BP3)** đều là quan hệ gián tiếp: `github_repository → config_server` (khai báo qua URL trong config), `auth_server → composite_service` (OAuth token), `turbine → monitor_dashboard`.

## Ý nghĩa với đề tài (giả thuyết, chưa kiểm chứng)

- Với repo nhỏ và vừa, LLM sinh trực tiếp đã khá mạnh nếu bỏ qua chiều mũi tên. Muốn có đất cho multi-agent thì phải tìm ở repo lớn hơn context window, hoặc ở quan hệ gián tiếp.
- Đóng góp có thể kiểm chứng khách quan nằm ở **kiểm chứng nội dung evidence** và **phân loại mũi tên** (có bằng chứng trực tiếp / gián tiếp / mâu thuẫn), hơn là ở P/R thuần.
- Mới chạy n=1 trên 3 app, chưa so được giữa các cấu hình. Muốn kết luận phải chạy lặp và thêm app lớn (piggymetrics 83k token).
