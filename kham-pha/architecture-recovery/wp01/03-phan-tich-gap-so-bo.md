# Phân tích research gap sơ bộ

[← Tóm tắt WP01](../00-tom-tat.md)

> Viết ở WP01; trạng thái từng gap cập nhật theo kết quả WP02–WP05 (2026-12-23). Tóm tắt ngắn ở [06](../../../06-huong-nghien-cuu.md). Đây vẫn là gap **ứng viên**: "chưa tìm thấy paper nào làm X" không có nghĩa là X là gap.

## Phần 1. Quan sát có bằng chứng

Quan sát là điều tài liệu cho thấy; chưa suy ra điều cần làm.

| ID | Quan sát | Bằng chứng | Độ tin cậy | Còn chưa chắc |
|---|---|---|---|---|
| O1 | Các hệ thống LLM sinh sơ đồ từ code không gắn node/edge với file/dòng và không kiểm chứng quan hệ một cách deterministic trong vòng sinh | A01–A06 (cột K4, K5 ở [02](02-so-sanh-phuong-phap.md)). Ngoại lệ một phần: gói replication Code2UML kiểm sau khi sinh, mức class; A27 (ICSA-C 2026) mới là kế hoạch | **Trung bình** | Đã chạy citation graph hai đợt (C2, C2b); công cụ thương mại (DeepWiki...) chưa xét |
| O2 | Metric "relationship precision" hiện có có thể đánh giá quá cao độ đúng của cạnh | Code2UML §3.7: cạnh được tính là đúng khi hai đầu mút tồn tại, kể cả khi không có phụ thuộc | **Cao** (đọc trực tiếp định nghĩa) | Đã đo một phần: 60/69 quan hệ Code2UML có căn cứ; ngược lại audit của họ gắn sai "not_found" ít nhất 63% ([pilot/06](../pilot/06-artifact-subscription.md)) |
| O3 | Khôi phục cạnh khó hơn khôi phục node | R2ABench: Edge F1 ≤ 0.1758 so với NodeCov 0.67–0.85; ToCS: recall `calls_api` ≤ 0.15; Code2DFD: recall flow 0.84 so với service 1.00 (đã đối chiếu PDF); ECSA 2025: LLM yếu ở quan hệ giữa class | **Cao**: 4 nguồn độc lập, bối cảnh khác nhau | Mức độ khi input là code thật, cỡ vừa, chưa rõ |
| O4 | Output thường sai mức trừu tượng (quá chi tiết, ở mức code) | ArchView (phát hiện trung tâm); Code of Theseus: correctness, abstraction, usefulness điểm thấp nhất (đã đối chiếu PDF); CIAO: sơ đồ yếu nhất | **Cao** về hiện tượng | Đo "mức trừu tượng đúng" cần chuyên gia: khó kiểm chứng (Rule E) |
| O5 | Đánh giá trong dòng G chủ yếu dùng LLM judge hoặc cảm nhận người dùng; ít dùng ground truth kiểm chứng được | A01, A03, A06, A07; A04 dùng người chấm | **Cao** | — |
| O6 | Đối chiếu tài liệu↔code để tìm thành phần bị thiếu đã có dòng nghiên cứu trưởng thành với benchmark công khai | A10–A14 | **Cao** | Chưa rõ dòng này xử lý **quan hệ** (không chỉ thành phần) tới đâu: cần đọc A13 |
| O7 | Ground truth có truy vết file/dòng ở mức kiến trúc tồn tại nhưng hẹp | Code2DFD/microSecEnD: 17 app Java/Spring | **Cao** | Đã kiểm (WP02): tải được nhưng phải làm sạch; 42% cặp phải đảo chiều theo quy ước |
| O8 | Không có bằng chứng multi-agent tốt hơn single-agent hoặc pipeline trong domain này | Mục 3.3 ở [02](02-so-sanh-phuong-phap.md); Code2UML replication: multi 0.35 so với single 0.671, đắt hơn 18 lần; bài C4 agents: single tốt hơn | **Cao** | — |

## Phần 2. Gap ứng viên

Mỗi ứng viên theo [mẫu thẻ ý tưởng](../../../tham-khao/mau/the-y-tuong.md), bổ sung rủi ro trùng lặp.

### G1. Kiểm chứng quan hệ trong sơ đồ kiến trúc do LLM sinh bằng bằng chứng deterministic

| Mục | Nội dung |
|---|---|
| Trạng thái | `Exploring`. **Kill criterion không bị kích hoạt:** ở mức class, khoảng 30% quan hệ LLM sinh từ code không có căn cứ (540 sơ đồ Dokovic, ngưỡng loại là < 5%); static analysis thuần (Code2DFD) đạt P 0.97 nhưng R 0.78 trên microSecEnD, chưa thay được. Ở mức service, baseline gần đúng hết (apollo, mall). Nền của hướng B và C ở [06](../../../06-huong-nghien-cuu.md) |
| Problem | Sơ đồ kiến trúc do LLM sinh có thể chứa quan hệ không có căn cứ trong code. Metric hiện có không phát hiện được loại lỗi này (O1, O2, O3). |
| Câu hỏi nghiên cứu (nháp) | (1) Trong sơ đồ do các hệ thống hiện có sinh ra, bao nhiêu % cạnh **không có** bằng chứng static (import, call, config, message channel)? (2) Có phân loại được nguyên nhân không? (3) Kiểm chứng deterministic + sửa có giảm tỉ lệ đó mà không làm giảm recall không? |
| Existing work | Code2UML (kiểm đầu mút), R2ABench (edge hallucination so với tham chiếu, input là yêu cầu), ToCS (code tổng hợp), Code2DFD (rule-based, không có LLM) |
| Phần có thể còn mở | Đo và giảm cạnh không có căn cứ **trên code thật**, với **ground truth có file/dòng**, cho output của LLM |
| Chiều sâu kỹ thuật nằm ở đâu | Không phải ở việc gọi LLM, mà ở **bằng chứng cho các quan hệ ngầm**: dependency injection, message broker, REST call qua config, docker-compose. Static analysis đơn giản bỏ sót các quan hệ này (MicroDepGraph recall 0.58). |
| Cheap experiment | Chạy CIAO hoặc cách của ArchView trên 3–5 app trong microSecEnD; trích cạnh từ PlantUML; so với DFD ground truth và với import graph; đếm cạnh không có căn cứ. Chi phí API ước tính dưới $10 (CIAO khoảng $1.19/repo). |
| Kill criterion (đề xuất) | Loại hoặc thu hẹp nếu: tỉ lệ cạnh không có căn cứ trong baseline < 5% trên mẫu ≥ 5 app; **hoặc** static analysis thuần (không LLM) đã đạt F1 cạnh ngang/hơn LLM, khiến việc kiểm chứng LLM không còn giá trị |
| Rủi ro trùng lặp | Trung bình. R2ABench đã đặt tên "edge hallucination". Nhóm Code2DFD/TUHH có thể đã thử LLM trên dataset của họ: 2 lượt tìm (2026-12-23) **chưa thấy** (Q3 ở [04](04-cau-hoi-mo-va-ke-hoach-wp02.md)). |
| Đánh giá kiểm chứng được? | **Có, phần lớn:** cạnh đúng/sai so với ground truth có file/dòng là thuộc tính khách quan, không cần chuyên gia. Phần "sơ đồ có hữu ích không" thì không đo được: phải nói rõ là ngoài phạm vi. |

### G2. Benchmark có truy vết cho sinh sơ đồ kiến trúc từ code

| Mục | Nội dung |
|---|---|
| Trạng thái | `Exploring` |
| Problem | Dòng G thiếu ground truth kiểm chứng được (O5). Dataset có truy vết (O7) chỉ có 17 app Java/Spring. |
| Ý tưởng | Mở rộng hoặc chuyển đổi microSecEnD và benchmark của ArDoCo thành benchmark chấm tự động cho LLM, theo kiểu ba tầng của R2ABench |
| Rủi ro | Dựng ground truth tốn công: Garcia et al. ước tính khoảng 100 giờ cho một dự án cỡ vừa. Một benchmark thuần có thể bị xem là "đóng góp dữ liệu", ít chiều sâu kỹ thuật. |
| Ghi chú | Phù hợp làm **phần phụ** cho G1 (cần để đánh giá G1) hơn là đề tài riêng |

### G3. Đối chiếu tài liệu↔code ở mức quan hệ

| Mục | Nội dung |
|---|---|
| Trạng thái | `Exploring` |
| Problem | Tài liệu kiến trúc nói "A gọi B" nhưng code không có, hoặc ngược lại. Agent's Map (A25): 29% quy tắc dependency trong context file bị code vi phạm. |
| Existing work | ArDoCo/TransArC/ExArch: truy vết và mâu thuẫn **ở mức thành phần**. **Đã đọc A13 (C4, 2026-12-23):** ArDoCo 2023 chỉ phát hiện UME/MME (phần tử), giữa SAD và SAM (không phải code), và tự ghi việc truy vết quan hệ là hướng tương lai. Chưa thấy bài sau nào của KIT làm mức quan hệ (C2), nhưng chưa đọc hết. |
| Rủi ro trùng lặp | **Trung bình** (trước là Cao). Mức quan hệ + đối chiếu trực tiếp với code chưa thấy ai làm. Nhưng KIT hoạt động mạnh và liên tục, có thể đang làm; phải so với ArDoCo ở mức phần tử. |
| Ghi chú | Nếu đi hướng này, benchmark ArDoCo (5 dự án, MIT) là điểm xuất phát tự nhiên |
| Bằng chứng (2026-12-23) | Lệch ở mức quan hệ có thật ở mọi nguồn đã kiểm: PCM của ArDoCo lệch code ở 4/4 dự án, chỉ đạt recall 0.14–0.73 so với đáp án có bằng chứng ([02-ardoco](../pilot/02-ardoco.md), [04-gt-kiem-chung](../pilot/04-gt-kiem-chung.md)); JabRef: code vi phạm 6/9 quy tắc cấm trong SAD, LLM bắt 5/6 ([05](../pilot/05-jabref-kiem-mu.md)); sơ đồ chủ repo apollo và mall lệch code. Khi được đưa mô hình và code, LLM (B1/B2) phát hiện lệch tốt, không gắn cờ nhầm ([03-phat-hien-lech](../pilot/03-phat-hien-lech.md)). Vì vậy G3 dưới dạng "LLM không làm được" yếu; phần còn mở là đáp án đáng tin và kiểm chứng nội dung bằng chứng. Gộp vào hướng B ở [06](../../../06-huong-nghien-cuu.md) |

### G4. Mức trừu tượng (granularity) của sơ đồ sinh tự động

| Mục | Nội dung |
|---|---|
| Trạng thái | `Exploring`, **không khuyến nghị** |
| Lý do | Hiện tượng có thật (O4), nhưng "mức trừu tượng đúng" phụ thuộc chuyên gia. Không có kiến trúc sư, nhóm không đánh giá khách quan được (Rule E). ArchView đã khảo sát hiện tượng này với 340 repo. |

## Phần 3. Ý tưởng ban đầu của nhóm, đặt cạnh tài liệu

| Chức năng trong ý tưởng ban đầu | Đã có ai làm? | Nhận xét |
|---|---|---|
| Phân tích repository, trích thực thể và quan hệ | Có: dòng R, S, G | Không phải đóng góp mới |
| Hiểu đặc tả kiến trúc bằng NL | Có: ExArch, ArTEMiS, ArDoCo | Không phải đóng góp mới |
| Đối chiếu nhiều nguồn | Có ở mức thành phần (dòng T) | Mức quan hệ: chưa rõ (G3) |
| Kiểm chứng phần tử bằng evidence | Có cho rule-based (Code2DFD); cho output của LLM chỉ có bước kiểm sau khi sinh của Code2UML (mức class) | Ứng viên mạnh nhất (G1) |
| Sinh sơ đồ | Có: dòng G | Không phải đóng góp mới |
| Phát hiện quan hệ không có căn cứ | Một phần (R2ABench so với tham chiếu) | Gắn với G1 |
| Multi-agent | Có người dùng, không ai chứng minh cần thiết | Chưa có cơ sở để coi là đóng góp |

## Phần 4. Hệ quả của việc không có chuyên gia

*Người dùng xác nhận ngày 2026-12-23: khó thuê chuyên gia đánh giá. Quy tắc [D9](../../../01-boi-canh-va-uu-tien.md).*

### Claim được và không claim được

| Loại thuộc tính | Ví dụ | Claim được? | Cách đo |
|---|---|---|---|
| **Kiểm chứng được khách quan** | Cạnh A→B có import/call/config tương ứng trong code không; file/dòng được trích có tồn tại và chứa đúng thứ được nói không | ✅ Có | Static analysis, parse config, kiểm tra vị trí evidence |
| **Khớp với ground truth có sẵn** | Precision/recall node và edge so với DFD của microSecEnD, gold standard của ArDoCo | ✅ Có, kèm giới hạn của ground truth đó | So sánh tự động |
| **Lỗi được cài có kiểm soát** | Cài cạnh giả, xóa dependency, đổi tên thành phần rồi xem hệ thống có phát hiện không | ✅ Có | Fault injection |
| Chất lượng kiến trúc | Sơ đồ "tốt", "đúng mức trừu tượng", "hữu ích cho kiến trúc sư" | ❌ Không | Cần chuyên gia |
| Đánh giá bởi sinh viên hoặc LLM judge | Điểm Likert, LLM chấm rubric | ⚠️ Chỉ exploratory | Không dùng làm bằng chứng chính |

### Ảnh hưởng tới các gap ứng viên

| Gap | Ảnh hưởng | Đề xuất |
|---|---|---|
| G1 | Hầu như không ảnh hưởng: cạnh đúng/sai so với code là thuộc tính khách quan | **Ưu tiên** |
| G2 | Không ảnh hưởng nếu ground truth dựng từ evidence trong code; cần chuẩn hóa quy tắc gán nhãn và đo đồng thuận giữa các thành viên | Giữ làm phần phụ của G1 |
| G3 | Ảnh hưởng ít nếu dùng gold standard có sẵn của ArDoCo | Giữ, nhưng rủi ro trùng lặp vẫn cao |
| G4 | Không đánh giá được bằng phương pháp khách quan | **`On Hold`** (người dùng, 2026-12-23): mở lại nếu tổ chức được survey, ví dụ mời developer đánh giá sơ đồ sinh cho chính repo của họ (cách CIAO làm với 22 developer). Kết quả survey là exploratory, trừ khi người tham gia có chuyên môn kiến trúc. |

### Rủi ro cần lưu ý

- **Ground truth có sẵn cũng do người dựng** (microSecEnD do một người dựng, ba người kiểm tra khoảng 10%). Khi dùng phải nói rõ giới hạn này, và có thể kiểm lại một mẫu bằng evidence trong code.
- **Nhóm tự gán nhãn thêm** thì cần quy tắc gán nhãn viết sẵn, ít nhất 2 người gán độc lập, và báo cáo inter-rater agreement (ví dụ Cohen's kappa).
- **Một cạnh "không có căn cứ static" chưa chắc là sai.** Có quan hệ chỉ thấy lúc chạy (reflection, gọi qua service discovery). Cần tách thành ba loại: *có căn cứ*, *mâu thuẫn với code*, *không xác định được bằng static*. Không gộp loại thứ ba vào "hallucination".

**Tóm lại:** phần "engine" hoàn chỉnh là **sản phẩm**, không phải đóng góp nghiên cứu (quy tắc D8). Phần có khả năng thành đóng góp là **một câu hỏi hẹp**, ví dụ G1: *bao nhiêu quan hệ trong sơ đồ LLM sinh ra là không có căn cứ, vì sao, và kiểm chứng deterministic giảm được bao nhiêu*. WP04–WP05 đã tái hiện được failure ở mức class (khoảng 30% quan hệ không có căn cứ) và ở khâu đưa repo lớn vào; ở mức service thì không.
