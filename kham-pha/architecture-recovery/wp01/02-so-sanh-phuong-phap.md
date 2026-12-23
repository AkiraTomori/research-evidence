# So sánh các phương pháp hiện có

[← Tóm tắt WP01](../00-tom-tat.md) · Nguồn của từng ô: [ma trận tài liệu](01-ma-tran-tai-lieu.md)

## 1. Tám tiêu chí so sánh

Các tiêu chí được chọn theo **chức năng mà ý tưởng ban đầu của nhóm muốn có**, để thấy rõ phần nào đã có người làm.

| # | Tiêu chí | Câu hỏi |
|---|---|---|
| K1 | Nguồn đầu vào | Code? Tài liệu NL? Cả hai? |
| K2 | Static analysis | Có dùng AST, dependency graph, parse config không? |
| K3 | Quan hệ (edge) | Có sinh quan hệ giữa các thành phần không? |
| K4 | Evidence | Mỗi node/edge có gắn với file/dòng code làm căn cứ không? |
| K5 | Kiểm chứng deterministic | Có kiểm tra node/edge sinh ra bằng phương pháp không dùng LLM không? |
| K6 | Đối chiếu nhiều nguồn | Có so tài liệu với code để tìm mâu thuẫn không? |
| K7 | Ground truth | Đánh giá so với cái gì? |
| K8 | Kiến trúc agent | Single LLM, pipeline, hay multi-agent? Có ablation chứng minh không? |

## 2. Bảng so sánh

Ký hiệu: ✅ có · ⚠️ một phần · ❌ không · — không áp dụng · ? chưa rõ

| Công trình | K1 Input | K2 Static | K3 Edge | K4 Evidence | K5 Kiểm chứng | K6 Đối chiếu | K7 Ground truth | K8 Agent |
|---|---|---|---|---|---|---|---|---|
| A01 ArchView | Code (qua tóm tắt LLM) | ❌ | ✅ | ❌ | ⚠️ chỉ cú pháp | ❌ | View vẽ tay (Migliorini) + LLM judge + người | "Multi-agent", không ablation sạch |
| A02 Code2UML | Code | ✅ nén IR | ✅ | ❌ | ⚠️ chỉ kiểm đầu mút tồn tại | ❌ | Không có (metric tự động) | 5 agent, không baseline |
| A03 CIAO | Code (làm phẳng) | ❌ | ✅ | ❌ | ❌ | ❌ | Không có (cảm nhận developer) | Single LLM |
| A04 ArchAgent | Code + tài liệu | ✅ AST graph | ✅ | ❌ | ❌ | ❌ | Tài liệu công khai, người chấm | Pipeline |
| A05 Hatahet | Code C++ | ✅ (Enterprise Architect) | ✅ | ❌ | ❌ | ❌ | Sơ đồ Rhapsody, 2 ví dụ | Single LLM |
| A06 Code of Theseus | Code | ✅ Arcan | ✅ | ❌ | ⚠️ render + phần tử đã khai báo | ❌ | Code gốc + test | Single LLM |
| A09 ROS 2 | Code + launch file | ✅ | ✅ | ? | ⚠️ bước trích node deterministic | ❌ | Model tay, 1 case | Pipeline "agent" |
| A10 TransArC | Tài liệu + model + code | ✅ | — (trace link) | ✅ link tới file | ✅ heuristic | ✅ | Gold standard 5 dự án | Không LLM |
| A11–12 ExArch/ArTEMiS | Tài liệu và/hoặc code | ⚠️ tên package | ❌ chỉ tên component | ⚠️ qua TransArC | ⚠️ | ⚠️ | Gold standard 5 dự án | Single LLM |
| A13 ArDoCo inconsistency | Tài liệu + model | — | — | ✅ | ✅ heuristic | ✅ UME/MME | Gold standard | Không LLM |
| A15–16 SARIF/SemRef | Code | ✅ | ⚠️ cụm module | ❌ | ✅ (SARIF) / ❌ (SemRef) | ❌ | 9 hệ thống có ground truth | — / Single LLM |
| A18 Code2DFD | Code + config | ✅ | ✅ | ✅ file/dòng | ✅ rule-based | ❌ | 17 DFD có truy vết | Không LLM |
| A20 R2ABench | Yêu cầu (SRS) | ❌ | ✅ | ❌ | ⚠️ so tham chiếu | ❌ | 68 sơ đồ tham chiếu | Nhiều framework |
| A24 ToCS | Code tổng hợp | ⚠️ (baseline) | ✅ | ⚠️ trường evidence có, không kiểm | ✅ so graph sinh ra | ❌ | Theo cấu trúc generator | Single agent |

## 3. Đọc bảng như thế nào

### 3.1. Phần "đã có người làm tốt"

- **Trích thành phần (node) từ code hoặc tài liệu:** ExArch đạt F1 0.86, ngang TransArC dùng model viết tay. R2ABench: NodeCov 0.67–0.85.
- **Truy vết tài liệu↔code và phát hiện thành phần bị thiếu:** dòng ArDoCo/TransArC, có benchmark và gold standard công khai.
- **Trích kiến trúc microservice bằng rule có truy vết dòng code:** Code2DFD, precision/recall 0.93/0.85.
- **Sinh sơ đồ hợp lệ về cú pháp:** gần như mọi công trình dòng G; Code2UML 91.5%, ArchView có vòng sửa compile.

### 3.2. Phần "còn mỏng"

| Khía cạnh | Hiện trạng | Nguồn |
|---|---|---|
| Kiểm chứng **từng quan hệ** do LLM sinh với code | Không công trình dòng G nào làm trong vòng sinh. Paper Code2UML chỉ kiểm hai đầu mút; gói replication (10/2026) có thêm bước kiểm deterministic chạy sau khi sinh, mức class ([WP02](../wp02/00-bao-cao-wp02.md)). A27 (ICSA-C 2026) có kế hoạch gắn bằng chứng, chưa có kết quả. Code of Theseus đếm tham chiếu tới phần tử chưa khai báo (lỗi render), không kiểm quan hệ có thật không. | A02 §3.7, A06 |
| Đo **tỉ lệ cạnh không có căn cứ** trên code thật | R2ABench đo edge hallucination nhưng so với sơ đồ tham chiếu và input là yêu cầu. ToCS đo trên code tổng hợp. | A20, A24 |
| Quan hệ "ngầm": DI, message broker, config, launch file | Code2DFD xử lý bằng extractor riêng cho từng công nghệ; ROS 2 paper nói quan hệ do launch tạo vẫn khó; ToCS: `calls_api`, `data_flows_to` có recall thấp nhất | A18, A09, A24 |
| Đánh giá khách quan cho output của LLM | Dòng G chủ yếu dùng LLM judge hoặc cảm nhận người dùng | A01, A03, A06, A07 |

### 3.3. Multi-agent: bằng chứng hiện có

| Công trình | Có multi-agent? | Có chứng minh multi-agent cần thiết? |
|---|---|---|
| Code2UML | 5 agent | **Không.** Không có baseline; ablation duy nhất là bỏ CorrectorAgent (post-hoc). |
| ArchView | Tự gọi là multi-agent | **Không rõ.** Thắng Claude Code và prompting, nhưng khác nhau cả về prompt, kiến thức kiến trúc và vòng sửa lỗi cùng lúc. |
| ArchAgent | Pipeline | Ablation chỉ cho ngữ cảnh dependency, không cho số lượng agent |
| ToCS | Single agent | Baseline rule-based (0.577) gần bằng LLM tốt nhất (0.646) |
| CIAO, Code of Theseus, Hatahet | Single LLM | — |

**Kết luận:** hiện không có bằng chứng multi-agent mang lại lợi ích trong domain này. Theo quy tắc của nhóm (Rule C trong brief), chỉ xét multi-agent khi WP05–WP06 chỉ ra một yêu cầu kỹ thuật cụ thể cần nó.

## 4. Các baseline đơn giản phải so sánh, nếu nhóm đi tiếp

| Loại baseline | Ứng viên cụ thể | Lý do |
|---|---|---|
| Static analysis thuần | Dependency graph (import/call) + gom theo package; Code2DFD cho microservice; Arcan | Nếu static analysis đã đủ thì LLM không cần thiết |
| Rule-based verification | Kiểm cạnh bằng import/call graph; parse docker-compose, Spring config | Câu hỏi: LLM thêm được gì ngoài rule? |
| Single LLM | Cách của CIAO (làm phẳng repo + prompt) | Baseline rẻ và đã có code |
| Graph-based | Clustering SARIF/ACDC; ToCS Config-Aware | Đã có ground truth và metric chuẩn |
| Hybrid | Static graph → LLM đặt tên và trừu tượng hóa (ArchAgent, Code of Theseus) | Ứng viên mạnh nhất, cần đánh giá lại bằng metric khách quan |
