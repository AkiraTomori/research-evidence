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

1. **Hướng quan hệ (BP4)** trông như nguồn lỗi lớn nhất, nhưng phần lớn là lệch quy ước: model vẽ theo chiều "ai gọi ai" (`order → postgres`), GT microSecEnD vẽ theo chiều dữ liệu của DFD (`postgres → order`). Người dùng đã chốt quy ước "A gọi hoặc phụ thuộc B"; chấm lại với GT đã làm sạch, P có hướng của B2 tăng từ 0.40 lên 0.90 (ewolff-kafka) và từ 0.48 lên 0.88 (callista) ([wp03/02](../wp03/02-js-bbb-va-lam-sach-microsecend.md)).
2. **Đặt tên** cũng làm điểm sập. Không chuẩn hóa tên thì F1 vô nghĩa. Cần có bước ánh xạ tên và ghi rõ trong log.
3. **Tác tử đơn khám phá nông.** B2 chỉ dùng 4–6 lượt rồi dừng, nên ở callista nó bỏ sót cả cụm ELK (logstash, elasticsearch, kibana) và user (edge recall 0.52). Ở cấu hình này, B2 kém B1 dù repo vẫn vừa context window.
4. **Không thấy bịa (BP1/BP7):** 0 thành phần không tồn tại, và 195/195 evidence trỏ đúng file và dòng có thật. Bước này chỉ kiểm vị trí. Kiểm nội dung về sau (328 trích dẫn, [04](04-gt-kiem-chung.md)) cho thấy 6.7% trích dẫn đúng vị trí nhưng nói về sai thành phần.
5. **"FP" chưa chắc là sai.** Lấy ví dụ `product_service → rabbitmq` ở callista: model trích `build.gradle:50 spring-cloud-starter-bus-amqp`. Quan hệ này có bằng chứng thật nhưng gián tiếp, còn GT không có. Đây đúng là loại cạnh "không xác định được bằng static analysis" đã nêu trong [03-phan-tich-gap-so-bo.md](../wp01/03-phan-tich-gap-so-bo.md). GT cũng có lỗi gõ (`product_servive`).
6. **Quan hệ bị sót (BP3)** đều là quan hệ gián tiếp: `github_repository → config_server` (khai báo qua URL trong config), `auth_server → composite_service` (OAuth token), `turbine → monitor_dashboard`.

## Ý nghĩa với đề tài

- Với repo nhỏ và vừa, LLM sinh trực tiếp đã khá mạnh. Hai repo lớn chạy sau đó (apollo, mall) cho kết quả tương tự ở mức service; chỗ gãy nằm ở khâu đưa repo vào và ở quan hệ gián tiếp ([TOM-TAT-NHANH, mục 4](../../../TOM-TAT-NHANH.md)).
- Đóng góp có thể kiểm chứng khách quan nằm ở **kiểm chứng nội dung evidence** và **phân loại quan hệ** (có bằng chứng trực tiếp / gián tiếp / mâu thuẫn), hơn là ở P/R thuần.
- Mỗi cấu hình chạy n = 1 trên 3 app; chưa chạy lặp.
