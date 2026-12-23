# Phạm vi baseline theo đề tài đã đăng ký

[← Tóm tắt WP01](../00-tom-tat.md) · [Báo cáo WP02](../wp02/00-bao-cao-wp02.md)

| | |
|---|---|
| Ngày | 2026-12-23 |
| Mục tiêu | **Không** tái lập toàn bộ. Chạy một số ít baseline **khớp với đề tài**, trên phạm vi nhỏ, để tìm **điểm gãy (breakpoint)**: baseline sai ở đâu, sai thế nào, vì sao |
| Trạng thái | **Đã chạy:** B1/B2 trên 3 app microSecEnD ([pilot](../pilot/00-ket-qua-pilot.md)); B1/B2 trên MediaStore, TeaStore với code ± SAD ([pilot/02](../pilot/02-ardoco.md)); CIAO, ArchView, Code of Theseus, Code2UML ([pilot/06](../pilot/06-artifact-subscription.md)); B2 và CIAO trên 2 repo lớn apollo, mall ([apollo](../pilot/runs-dev-large/apollo/README.md), [mall](../pilot/runs-dev-large/mall/README.md)). Chưa chạy tập test. |

## 1. Đề tài (đăng ký 2026-11-05)

**"Hệ thống đa tác tử có kiểm chứng bằng bằng chứng để sinh và đánh giá sơ đồ kiến trúc phần mềm từ mã nguồn và đặc tả ngôn ngữ tự nhiên"**: CLC, Kỹ thuật phần mềm, 6 tháng, 6 sinh viên.

Đề tài yêu cầu rõ:

| Yêu cầu trong đề tài | Hệ quả cho việc chọn dataset và baseline |
|---|---|
| Input là **mã nguồn + đặc tả NL** | Dataset phải có cả code lẫn tài liệu kiến trúc |
| Đánh giá trên dự án có **sơ đồ tham chiếu** | Dataset phải có kiến trúc tham chiếu chấm được tự động |
| So sánh với **sinh trực tiếp bằng LLM** và **tác tử đơn** | Đây chính là 2 baseline tối thiểu |
| Tiêu chí: độ chính xác thành phần, quan hệ, độ đầy đủ, **tỷ lệ phần tử có bằng chứng**, nhất quán với tham chiếu | Cần ground truth ở mức node và edge; cần kiểm tra được bằng chứng |
| **Ablation** cơ chế đa tác tử và kiểm chứng | Multi-agent phải được kiểm chứng bằng thí nghiệm, đúng với Rule C. Nếu ablation không cho thấy lợi ích thì báo cáo trung thực |

> **Lưu ý về multi-agent:** tên đề tài đã cố định hướng "đa tác tử", nên nhóm sẽ xây hệ thống đó. Tuy vậy, đóng góp chỉ được khẳng định khi ablation cho thấy nó tốt hơn single agent. Bằng chứng hiện có (WP01, WP02) **chưa** cho thấy điều này: Code2UML có 5 agent tốn khoảng $2.70/lần chạy, trong khi single-agent chỉ khoảng $0.15–0.36, và họ chưa báo cáo chênh lệch chất lượng ([báo cáo WP02](../wp02/00-bao-cao-wp02.md)).

## 2. Dataset cho đợt chạy thử: 4 dự án (2 ArDoCo + 2 trong 17 app microSecEnD)

> 17 app microSecEnD không bị bỏ: cả 17 đã chạy Code2DFD ([wp02 §5](../wp02/00-bao-cao-wp02.md)) và bộ kiểm Spring (3 app dev + 14 app, [spring-verifier](../spring-verifier/README.md)). Chỉ phần chạy LLM (B1/B2) giới hạn ở 3 app (2 app dưới đây và koushikkothagal), vì microSecEnD là tập phụ.

| Dataset | Code | Đặc tả NL | Tham chiếu | Evidence trong GT | Khớp đề tài |
|---|---|---|---|---|---|
| **ArDoCo benchmark** | ✅ Java | ✅ SAD (12–197 dòng) | ✅ model PCM: thành phần + interface cần/cung cấp → suy ra cạnh | ⚠️ ở mức SAD↔model↔code (trace link) | **Đủ cả ba** |
| **microSecEnD** | ✅ Java/Spring | ❌ | ✅ DFD (service + luồng) | ✅ file:dòng (cần làm sạch) | Thiếu đặc tả NL |

Kết quả kiểm tra model PCM (đếm trong file `.repository`):

| Dự án ArDoCo | Java LOC | Thành phần | Required roles | Ghi chú |
|---|---|---|---|---|
| MediaStore | 3,709 | 14 | 16 | Nhỏ, dễ chạy |
| TeaStore | 12,295 | 11 | 11 | Microservice, SAD 42 dòng |
| BigBlueButton | (JSON lớn) | 12 | 12 | Đa ngôn ngữ, lớn |
| TEAMMATES | (JSON lớn) | 17 | 41 | Lớn |
| JabRef | 157,288 | 6 | **0** | Không có quan hệ → không dùng để chấm cạnh |

**Đề xuất phạm vi thí nghiệm thăm dò (4 dự án):**

| # | Dự án | Lý do chọn | Kích thước |
|---|---|---|---|
| 1 | ArDoCo **MediaStore** | Đủ code + đặc tả + tham chiếu; nhỏ nhất | ~3.7k LOC |
| 2 | ArDoCo **TeaStore** | Đủ ba thứ; là microservice, nối được với microSecEnD | ~12k LOC |
| 3 | microSecEnD **ewolff/microservice-kafka** | Có message broker (Kafka): loại cạnh gián tiếp | ~20k token |
| 4 | microSecEnD **callistaenterprise/blog-microservices** | Code2DFD bỏ sót nhiều cạnh nhất (24 FN) → nơi dễ thấy điểm gãy của static analysis | ~30k token |

## 3. Baseline: 3 loại, đúng như đề tài yêu cầu

| ID | Baseline | Cách chạy | Ghi chú |
|---|---|---|---|
| B0 | **Static analysis** | Code2DFD bản 2023 (đã tái lập) | Chỉ cho dự án 3, 4 (Java/Spring microservice). Cho biết static bắt được gì, bỏ sót gì |
| B1 | **Sinh trực tiếp bằng LLM** | Một lời gọi: code đã làm phẳng (+ SAD nếu có) → sơ đồ thành phần dạng PlantUML, yêu cầu ghi evidence file:dòng cho mỗi cạnh | Giống CIAO về bản chất, nhưng thêm Java và config |
| B2 | **Tác tử đơn** | Claude Code chế độ không tương tác (`claude -p`), được dùng Read/Grep/Glob để tự khám phá repo; cùng yêu cầu output như B1 | Giống cấu hình "general-purpose agent" của ArchView |

Với 2 dự án ArDoCo, B1 và B2 chạy **hai điều kiện**: chỉ code, và code + SAD. Mục đích là xem đặc tả NL giúp hay gây nhiễu.

**Số lần chạy:** 4 dự án × 2 baseline LLM + 4 lần thêm cho điều kiện có SAD = **12 lần**, mỗi cấu hình chạy 1 lần trước. Chỉ lặp lại 3 lần ở những chỗ thấy điểm gãy, để kiểm tra lỗi đó có ổn định không.

**Chạy bằng gì:** subscription Claude hiện có (Claude Code headless). Mỗi lần chạy ghi: prompt, model ID mà CLI báo về, token (`--output-format json`), thời gian, output, log. Đây là thí nghiệm **thăm dò**. Kết quả so sánh chính thức sau này vẫn cần chạy bằng API (có thể ghim model).

## 4. Chấm điểm (deterministic, không dùng LLM làm giám khảo)

| Đo gì | Cách đo | Ứng với tiêu chí nào trong đề tài |
|---|---|---|
| Node P/R | Ghép tên thành phần với tham chiếu (chuẩn hóa; ghép bằng tay có ghi lại nếu tên khác nhau) | Độ chính xác trích xuất thành phần |
| Edge P/R | So cạnh với tham chiếu | Độ chính xác phát hiện quan hệ |
| Phân loại từng cạnh dư | **có căn cứ** (tìm thấy evidence trong code) / **mâu thuẫn với code** / **không xác định bằng static** | Quan hệ không có bằng chứng hỗ trợ |
| Evidence mà LLM trích dẫn có hợp lệ không | File có tồn tại, dòng có tồn tại, dòng có liên quan (dùng lại script [validate_trace_locations.py](../wp02/scripts/validate_trace_locations.py)) | Tỷ lệ phần tử có bằng chứng hỗ trợ |
| Mâu thuẫn SAD↔code có được nêu ra không | So với gold standard UME của ArDoCo | Phát hiện điểm không nhất quán |

## 5. Các loại điểm gãy cần tìm

| Mã | Điểm gãy | Dấu hiệu |
|---|---|---|
| BP1 | Thành phần không tồn tại | Node không có trong code lẫn tham chiếu |
| BP2 | Quan hệ không có căn cứ | Cạnh dư, không tìm được evidence |
| BP3 | Bỏ sót quan hệ gián tiếp | Thiếu cạnh qua service discovery, config server, message broker |
| BP4 | Sai chiều quan hệ | Cạnh đúng cặp nhưng ngược chiều |
| BP5 | Sai mức trừu tượng | Vẽ class thay vì thành phần (ghi nhận, nhưng không chấm điểm: G4 đang `On Hold`) |
| BP6 | Bỏ qua mâu thuẫn đặc tả↔code | SAD nói có, code không có (hoặc ngược lại), nhưng sơ đồ không nêu |
| BP7 | Evidence giả | Trích dẫn file hoặc dòng không tồn tại, hoặc không liên quan |

## 6. Tiêu chí ra quyết định sau thí nghiệm thăm dò

| Kết quả | Quyết định đề xuất |
|---|---|
| Có ≥ 2 loại điểm gãy (BP2, BP3, BP6, BP7), mỗi loại ≥ 3 trường hợp trên ≥ 2 dự án | Đủ cơ sở cho Gate 3 → sang WP05–WP06 (phân loại, tìm nguyên nhân gốc) |
| B1 và B2 gần như không có cạnh sai, recall cao | Tiền đề "cần kiểm chứng" của đề tài yếu → báo người dùng và giảng viên trước khi đi tiếp |
| Lỗi chủ yếu là BP5 (mức trừu tượng) | Khó đánh giá khách quan → cần xem lại tiêu chí đánh giá với giảng viên |

## 7. Chi phí và thời gian ước tính

| Hạng mục | Ước tính |
|---|---|
| API | **$0** (dùng subscription). Nếu chạy bằng API: khoảng $3–8 cho 12 lần chạy |
| Hạn mức subscription | 12 lần chạy, mỗi lần khoảng 20–100k token đầu vào. B2 có thể tốn hơn vì agent đọc nhiều file |
| Công sức chấm điểm | Phần tự động: script. Ghép tên node và phân loại cạnh dư: cần 2 người kiểm tra độc lập một mẫu |
