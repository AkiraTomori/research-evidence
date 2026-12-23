# Đánh giá đề tài khóa luận

[← Về trang chính](../RESEARCH_CONTEXT.md)

> **Nguồn:** [Training lúc bắt đầu đồ án / khóa luận](https://app.notion.com/p/tdquang7/Training-l-c-b-t-u-n-kh-a-lu-n-4238139672a080aca969fd05a0176cab), các trang con *"Các câu hỏi phải trả lời của đồ án / khóa luận"* và *"Loại đề tài nào thì khó trong thời AI coding agent?"*. Truy cập 2026-12-11.
> Đây là **khung đánh giá** từ training. Các đề tài ví dụ bên dưới chỉ để minh họa, **không** phải hướng nhóm đã chọn.

Đồ án/khóa luận CNPM phải cân bằng giữa **đóng góp kỹ thuật** và **lập luận khoa học**. **Phần mềm chạy được chưa đủ** để thành một khóa luận tốt.

## Sáu câu hỏi một khóa luận phải trả lời

### 1. Bài toán (Problem): "Tại sao cần làm?"

- Vấn đề cụ thể là gì? Ai gặp vấn đề, ở quy mô nào?
- Tại sao giải pháp hiện tại **chưa đủ** (không phải "chưa có")?
- Nếu không làm thì hậu quả là gì?

> ⚠️ Lỗi phổ biến: mô tả chung chung ("hệ thống hiện tại còn nhiều hạn chế") mà không chỉ ra hạn chế cụ thể nào, đo bằng gì.

### 2. Khảo sát (Related Work & Research Gap): "Người khác đã làm gì?"

- Các công trình/hệ thống liên quan giải quyết vấn đề thế nào?
- Điểm mạnh, điểm yếu cụ thể của từng hướng?
- Khóa luận kế thừa gì, khắc phục gì?

> ⚠️ Lỗi phổ biến: liệt kê công trình liên quan nhưng không so sánh, không rút ra **research gap**.

### 3. Giải pháp (Solution): "Đề xuất gì và tại sao chọn hướng đó?"

- Giải pháp đề xuất là gì (kiến trúc, thuật toán, quy trình…)?
- Tại sao chọn hướng này mà không phải hướng khác (trade-off)?
- Các quyết định thiết kế quan trọng dựa trên cơ sở nào?

> ⚠️ Lỗi phổ biến: nhảy thẳng vào "dùng React + Node.js + MySQL" mà không giải thích lý do chọn so với phương án thay thế.

### 4. Hiện thực (Implementation): "Làm được đến đâu?"

- Hệ thống/công cụ có đủ các tính năng đã cam kết không?
- Kiến trúc có nhất quán với thiết kế đề xuất không?
- Gặp những thách thức kỹ thuật nào và xử lý ra sao?

> ⚠️ Lỗi phổ biến: chương hiện thực chỉ là "chụp màn hình + mô tả giao diện", thiếu phân tích kỹ thuật bên trong.

### 5. Đánh giá (Evaluation): "Giải pháp có thực sự tốt hơn không?"

Đây là **chương yếu nhất** trong đa số luận văn CNPM.

- Tiêu chí đánh giá là gì? Có gắn với bài toán ban đầu không?
- Phương pháp: functional test, performance, user study…?
- So sánh với **baseline** nào? Kết quả có **ý nghĩa thống kê** không?
- Giới hạn của đánh giá là gì?

> ⚠️ Lỗi phổ biến: chỉ có kiểm thử chức năng (pass/fail), không có benchmark, không so sánh định lượng với giải pháp khác.

### 6. Kết luận (Contribution): "Đóng góp thực sự là gì?"

- Đóng góp mới là gì, so với việc chỉ triển khai lại?
- Kết quả có trả lời đúng câu hỏi đặt ra ban đầu không?
- Hướng phát triển tiếp theo có thực tế và có cơ sở không?

Không bắt buộc phát minh thuật toán hoàn toàn mới, nhưng contribution phải **rõ ràng và kiểm chứng được**.

### Rubric nhận xét nhanh

| Tiêu chí | Tốt | Trung bình | Yếu |
|---|---|---|---|
| Xác định bài toán | Cụ thể, đo được | Chung chung | Mơ hồ |
| Khảo sát liên quan | Phân tích gap rõ | Liệt kê có nhận xét | Chỉ liệt kê |
| Lý do chọn giải pháp | Có trade-off analysis | Giải thích sơ lược | Không giải thích |
| Đánh giá | Định lượng, có baseline | Một phần định lượng | Chỉ functional test |
| Đóng góp mới | Rõ ràng, kiểm chứng được | Không rõ | Không có |

## Đề tài nào "khó thật" trong thời AI coding agent?

Đề tài **chỉ coding** thì coding agent làm được. Muốn đề tài khó và có giá trị, phải chuyển từ *coding problem* sang **thinking + system + evaluation problem**.

### Tránh: thứ AI làm tốt

CRUD app (quản lý sinh viên, quán ăn, ví điện tử…), clone app (Shopee, Facebook, chat app…), API + frontend + database cơ bản. Coding agent làm được trong 1–2 ngày vì pattern quá quen, không cần suy nghĩ sâu, không có phần "đúng/sai" rõ ràng.

### Sáu hướng tạo chiều sâu

| Hướng | Ví dụ trong training | Điểm khó |
|---|---|---|
| **Evaluation problem**: phải định nghĩa đúng/sai (training gọi là hướng mạnh nhất) | Đánh giá chất lượng câu trả lời chatbot; RAG vs không RAG; đo hallucination; benchmark GUI agent | Thiết kế dataset, định nghĩa metric, thiết kế experiment. AI không tự nghĩ ra "đúng/sai" thay mình. |
| **Human-in-the-loop** | Hệ gợi ý học lại từ chỉnh sửa của người dùng; AI hỗ trợ dạy có giáo viên kiểm soát; tool debug có dev xác nhận | Thiết kế interaction, logging + feedback loop, phân tích hành vi người dùng |
| **Constraint-heavy** | Privacy-aware RAG; AI trên edge device (giới hạn RAM, latency); hệ nhiều người dùng có conflict | Trade-off (accuracy vs speed vs cost); ràng buộc không có lời giải hoàn hảo. Gần với research. |
| **Multi-stage pipeline** | GUI agent: detect → hiểu → hành động; video → keyframe → caption → search; document → chunk → retrieve → generate | Nhiều thành phần, lỗi lan truyền (error propagation), debug khó. AI code từng phần được nhưng không tối ưu cả pipeline. |
| **Data-centric** | Dataset UI Việt Nam; dataset hành vi sinh viên; dataset lỗi code | Thu thập, làm sạch, gán nhãn. AI không có dữ liệu của mình. |
| **Method design** | Cải tiến RAG (HyDE, rerank, permission filtering); chunking thông minh hơn; giảm hallucination | Không có tutorial, phải thử nghiệm nhiều. Mức "paper-lite". |

### Công thức A–B–C–D

> Xây dựng hệ thống **A** để giải quyết bài toán **B**, trong điều kiện **C**, và đánh giá bằng **D**.
> ("Build system **A** to solve problem **B** under constraints **C**, evaluated using **D**.")

Ví dụ: A = hệ thống RAG cho tài liệu nội bộ; C = ràng buộc phân quyền; D = precision + leakage rate.

Training lưu ý: **đề tài không có phần D thì gần như chắc chắn là quá dễ.**

### Checklist: đề tài có "khó thật" không?

- [ ] Có cần thiết kế dataset không?
- [ ] Có cần đo lường kết quả không?
- [ ] Có nhiều trade-off không?
- [ ] Có failure case không?
- [ ] Có phần nào mà AI "không biết đúng sai" không?

Trả lời "không" cho tất cả thì đề tài quá dễ.

**Tóm lại:** đừng làm *feature*, *app*, *UI đẹp*. Hãy làm **problem**, **evaluation**, **trade-off**.

### Ví dụ đề tài theo mức độ (từ training, chỉ để minh họa)

| Mức | Ví dụ |
|---|---|
| 🟢 Ứng dụng + có chiều sâu | RAG cho tài liệu trường học + đánh giá chất lượng; AI chấm bài code + phân tích lỗi sinh viên |
| 🟡 Semi-research | So sánh các chiến lược chunking trong RAG; benchmark LLM trên một task cụ thể (ví dụ hiểu GUI) |
| 🔴 Research-lite | Inferring access control for RAG; human feedback loop cho AI tutor; giảm hallucination bằng filter pipeline |

Mười ví dụ theo form A–B–C–D trong training:

| # | Đề tài | B (bài toán) | C (ràng buộc) | D (đánh giá) |
|---|---|---|---|---|
| 1 | Privacy-aware RAG | Hỏi đáp trên dữ liệu nội bộ có phân quyền | Mỗi đoạn có mức quyền khác nhau | Answer accuracy + data leakage rate |
| 2 | Chunking Strategy Optimization | Truy xuất từ tài liệu dài | So sánh fixed-size, semantic, sliding window | Retrieval precision/recall + answer quality |
| 3 | Hallucination Reduction Pipeline | Không trả lời sai khi thiếu dữ liệu | Retrieval + verification + fallback | Hallucination rate + user trust score |
| 4 | AI Code Grader with Feedback Loop | Phân tích lỗi, feedback cho sinh viên | Giảng viên chỉnh feedback (human-in-the-loop) | Feedback usefulness + grading consistency |
| 5 | GUI Agent Benchmark | Đo khả năng hiểu và thao tác giao diện | Dataset screenshot + task (click, nhập, điều hướng) | Task success rate + step accuracy |
| 6 | Video-to-Knowledge Pipeline | Trích xuất nội dung video bài giảng | Keyframe + OCR + caption + indexing | Information coverage + search accuracy |
| 7 | Edge AI Optimization | Nhận diện/hỏi đáp đơn giản trên thiết bị | Giới hạn RAM, latency, không dùng cloud | Latency + accuracy + resource usage |
| 8 | Multi-user RAG Conflict Handling | Truy xuất khi dữ liệu mâu thuẫn | Nhiều nguồn, độ tin cậy khác nhau | Conflict resolution accuracy + user satisfaction |
| 9 | AI Tutor with Adaptive Learning | Điều chỉnh nội dung theo trình độ | Theo dõi lịch sử học và lỗi sai | Learning gain + engagement rate |
| 10 | Retrieval-Augmented Debugging Assistant | Tìm nguyên nhân lỗi, đề xuất sửa | Stack trace + tài liệu + Q&A | Bug localization accuracy + fix success rate |

Mọi ví dụ đều có **C** (làm bài toán khó) và **D** (bắt buộc có evaluation). Có thể làm ở mức **ứng dụng + experiment nhẹ** (an toàn) hoặc đẩy lên **research-lite**.

### Về nền tảng phần cứng (tóm tắt)

Trang training còn một phần dài về các nền tảng phần cứng: Raspberry Pi, NVIDIA Jetson, Google Coral, Arduino/ESP32, robot, mobile, cloud/distributed, browser/GUI environment, và các hướng hợp với Việt Nam (IoT giá rẻ, AgriTech, logistics, OCR/giọng nói tiếng Việt offline…). Phần này được **tóm lược** ở đây vì lệch khỏi hướng SE/AI agent hiện tại của nhóm; xem bản gốc trên Notion khi cần. Thông điệp chính:

- Nền tảng **không làm đề tài dễ hơn**. Nó chỉ tạo ra **constraint thật** (CPU, RAM, latency, privacy, chi phí).
- Đề tài mạnh = **AI + constraint + evaluation**. Bật đèn, đọc sensor, hiển thị dashboard thì quá dễ.
- Chọn nền tảng nào không quan trọng bằng việc có bài toán, ràng buộc và cách đánh giá rõ ràng.

## Điều cần nhớ

- Đánh giá đề tài dựa trên: **dataset, metrics, baseline, trade-offs, failure cases, reproducibility**.
- Không chọn công nghệ, phần cứng hoặc AI chỉ để đề tài trông phức tạp. Chúng phải gắn với **research question** (xem thêm D7, D8 ở [01](../01-boi-canh-va-uu-tien.md)).
