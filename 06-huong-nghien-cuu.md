# Các hướng nghiên cứu đã đề cập

[← Về trang chính](RESEARCH_CONTEXT.md)

> **Cập nhật 2026-12-11:** paper, source code, điều kiện chạy của các benchmark dưới đây và một số hướng mới đã được khảo sát sơ bộ tại [09-khao-sat-2026-12-11.md](09-khao-sat-2026-12-11.md). Các bảng bên dưới giữ nguyên trạng thái ban đầu.

> **Lưu ý khi đọc:** các hướng và tên benchmark dưới đây mới chỉ được người dùng **nhắc đến**; chưa hướng nào được khảo sát hoặc xác minh trong workspace này. Mô tả vấn đề một dòng lấy từ bản mô tả nhiệm vụ, không phải phát biểu vấn đề dựa trên tài liệu khoa học. Chưa ghi nhận paper, hệ thống, URL hay kết quả nào. Các dòng **Câu hỏi còn mở** do agent soạn làm gợi ý điều tra; người dùng chưa nêu hay phê duyệt.

## 1. Software Engineering

### A. Repository Understanding

Khảo sát sâu hơn: [10-repository-understanding.md](10-repository-understanding.md).

| Mục | Nội dung |
|---|---|
| Vấn đề nghiên cứu | Hiểu source code và quan hệ giữa các file |
| Paper / hệ thống đã đề cập | `TBD` |
| Baseline / benchmark | `TBD` |
| Source code cần kiểm tra | `TBD` |
| Khả năng tái lập | `Not verified` |
| Research gap tiềm năng | `Needs investigation` |
| Câu hỏi còn mở | Tác vụ nào đo được mức độ "hiểu"? Quan hệ nào giữa các file là quan trọng, và để dùng vào việc gì? |

### B. Multi-Agent Code Generation

| Mục | Nội dung |
|---|---|
| Vấn đề nghiên cứu | Phân rã yêu cầu và xây dựng phần mềm |
| Paper / hệ thống đã đề cập | `TBD` |
| Baseline / benchmark | `TBD` |
| Source code cần kiểm tra | `TBD` |
| Khả năng tái lập | `Not verified` |
| Research gap tiềm năng | `Needs investigation` |
| Câu hỏi còn mở | Đo chất lượng phân rã và chất lượng phần mềm tạo ra bằng cách nào? So sánh với single-agent baseline nào? |

### C. Agent Coordination

| Mục | Nội dung |
|---|---|
| Vấn đề nghiên cứu | Nghiên cứu cơ chế phối hợp giữa các agent |
| Paper / hệ thống đã đề cập | `TBD` |
| Baseline / benchmark | `TBD` (xem mục 3) |
| Source code cần kiểm tra | `TBD` |
| Khả năng tái lập | `Not verified` |
| Research gap tiềm năng | `Needs investigation` |
| Câu hỏi còn mở | Những cơ chế phối hợp nào thuộc phạm vi? Làm sao tách ảnh hưởng của việc phối hợp khỏi ảnh hưởng của model? |

### D. Agent-Desktop / Computer-Use Agents

| Mục | Nội dung |
|---|---|
| Vấn đề nghiên cứu | `TBD` |
| Paper / hệ thống đã đề cập | `TBD`. "Agent-Desktop" là một hệ thống cụ thể hay tên chung của hướng: `Not verified` |
| Baseline / benchmark | OSWorld (được nhắc cùng hướng này) |
| Source code cần kiểm tra | Implementation của OSWorld; vị trí `TBD` |
| Khả năng tái lập | `Not verified` |
| Research gap tiềm năng | `Needs investigation` |
| Câu hỏi còn mở | Yêu cầu về môi trường, phần cứng và quyền truy cập model là gì? Có chạy được một tập con không? |

## 2. Multi-Agent theo lĩnh vực

| Mục | Software Engineering | Data Analytics | Machine Learning | Lĩnh vực khác |
|---|---|---|---|---|
| Vấn đề nghiên cứu | Xem mục 1B và 1C | `TBD` | `TBD` | `TBD`; chưa nêu tên lĩnh vực |
| Paper / hệ thống đã đề cập | `TBD` | `TBD` | `TBD` | `TBD` |
| Baseline / benchmark | `TBD` | `TBD` | `TBD` | `TBD` |
| Source code cần kiểm tra | `TBD` | `TBD` | `TBD` | `TBD` |
| Khả năng tái lập | `Not verified` | `Not verified` | `Not verified` | `Not verified` |
| Research gap tiềm năng | `Needs investigation` | `Needs investigation` | `Needs investigation` | `Needs investigation` |
| Câu hỏi còn mở | Chọn bài toán con nào? | Tác vụ phân tích nào? Có thật sự cần nhiều agent? | Tác vụ ML nào? Có thật sự cần nhiều agent? | Lĩnh vực nào đáng khảo sát? |

## 3. Benchmark và baseline đã được nêu tên

| Tên | Hướng liên quan | Là benchmark hay baseline? | Paper | Source code | Trạng thái chạy |
|---|---|---|---|---|---|
| AsynCodeBench | `Not verified` | `Not verified` | `TBD` | `TBD` | `Not run` |
| CooperBench | `Not verified` | `Not verified` | `TBD` | `TBD` | `Not run` |
| OSWorld | Computer-Use Agents | `Not verified` | `TBD` | `TBD` | `Not run` |

Cách viết các tên này giữ đúng như trong bản mô tả nhiệm vụ; cần đối chiếu với nguồn gốc.

## 4. Giả thuyết

Chưa ghi nhận giả thuyết nào.
