# So sánh các hướng (Direction Comparison)

[← Tổng quan khám phá](00-tom-tat.md) · [← Trang chính](../../RESEARCH_CONTEXT.md)

> Đánh giá ngày 2026-12-11, **chỉ dựa trên tài liệu** (chưa chạy baseline). Bảng 9 tiêu chí dùng mức định tính **Cao / Trung bình / Thấp / Unknown**, không cho điểm, vì chưa có bằng chứng thực nghiệm để phân biệt mức 3 với mức 4. Bảng Lookahead bên dưới dùng thang 1–5 theo đúng format của quy trình MAP, và chỉ là ước lượng sơ bộ.
> **Feasibility** đánh giá theo giả định "không có GPU lớn, ngân sách API thấp", vì phần cứng và ngân sách thật của nhóm vẫn là `TBD` ([01](../../01-boi-canh-va-uu-tien.md)). Khi có thông tin, phải đánh giá lại cột này.
> Đây là so sánh để **thảo luận**. Agent không chọn hướng.

## Các hướng được so sánh

| Hướng | Gồm ứng viên | Nguồn gốc |
|---|---|---|
| **D1. Task-aware repository context retrieval** | [G1](05-ung-vien-gap.md#g1-chọn-chiến-lược-retrieval-theo-loại-task-task-conditioned-retrieval), [G2](05-ung-vien-gap.md#g2-nhận-biết-khi-không-nên-retrieve-hoặc-chưa-đủ-bằng-chứng-selective-retrieval--insufficient-evidence-detection) | Brief |
| **D2. Evidence-grounded repository comprehension** | [G3](05-ung-vien-gap.md#g3-kiểm-chứng-khẳng-định-có-trích-dẫn-code-trong-repository-qa-code-grounded-claim-verification) (+ G2 phần QA) | Brief |
| **D3. Temporal & version-aware understanding** | [G4](05-ung-vien-gap.md#g4-stale-và-mixed-revision-context-ngoài-thay-đổi-chữ-ký-ngoài-completion) | Brief |
| **D4. Change ripple / co-change localization** | [G5](05-ung-vien-gap.md#g5-bỏ-sót-file-đi-kèm-khi-định-vị-thay-đổi-co-change-tài-liệu-test-config-file-mới) | **Mới**, phát hiện trong khảo sát |
| D5. Context interaction ngoài completion | [G6](05-ung-vien-gap.md#g6-tương-tác-giữa-các-context-ngoài-code-completion) | Mới, ưu tiên thấp |

## Đánh giá theo 9 tiêu chí của brief

| Tiêu chí | D1 Task-aware retrieval | D2 Evidence-grounded QA | D3 Temporal / version-aware | D4 Change ripple | D5 Context interaction |
|---|---|---|---|---|---|
| **Problem Significance** | Cao: retrieval miss là lỗi lớn nhất của semantic QA (53.6%, P15); retriever bỏ sót file cần sửa ở 26–28% issue (P19) | Cao: câu trả lời sai vẫn tự tin (P15); lỗi chính là hiểu sai và giải thích hời hợt (P06) | Trung bình: lỗi rõ ràng khi xảy ra (P13), nhưng **tần suất trong thực tế chưa ai đo** (P24 chỉ đo khả năng xảy ra) | Trung bình–Cao: đa số issue thực tế sửa nhiều file (P17); bỏ sót gây regression (P22) | Trung bình: có thật ở completion (P10, P11) |
| **Research Evidence** | Trung bình: 2 nguồn độc lập (P01, P18) cho thấy method tốt nhất đổi theo task; trần oracle-per-task ước lượng +0.06 MRR (cận trên lạc quan) | Trung bình–Thấp: có bằng chứng gián tiếp; **chưa có số đo trực tiếp** về tỉ lệ trích dẫn sai | Trung bình: P13 có ý nghĩa thống kê nhưng n = 17; P24, P25 bổ trợ | Trung bình: P17 có số liệu rõ nhưng 3 repo; ARB có task riêng | Thấp ngoài completion |
| **Research Novelty** (câu hỏi còn mở, không phải "novel") | Trung bình: chưa thấy router trên benchmark repository retrieval nhiều task; có router cho document RAG và cho sinh code (chưa đọc) | Trung bình: chưa thấy benchmark đo độ đúng citation trong repo QA (một vòng tìm kiếm) | Trung bình: hướng mở rộng đã được tác giả P13 nêu là future work, **rủi ro trùng lặp cao** | Thấp–Trung bình: co-change và edit propagation cho code đã có nhiều công trình (CodePlan, Coeditor, Next Edit Prediction); phần còn mở hẹp hơn: file không phải code và file mới trong bối cảnh agent | Unknown |
| **Baseline Availability** | Cao: ARB có 8 baseline, code MIT | Trung bình: SWE-QA baseline (direct/RAG/agent), DeepRepoQA (Apache-2.0) | Thấp–Trung bình: artifact P13 chưa công khai; Codetrip (Go) có | Trung bình: ARB `edit2ripple` + baseline; TDAD | Thấp: RepoShapley cần H100; CODEFILTER không có code |
| **Evaluation Quality** | Cao: metric xác định (MRR, Recall, BCY), gold rõ, không cần LLM judge. Hạn chế: 345 mẫu, lệch repo | Trung bình–Thấp: phụ thuộc LLM judge; phải tự gán nhãn ở mức khẳng định | Trung bình: có thể dùng oracle chạy được (test) hoặc regex | Trung bình: Recall theo loại file xác định được; 58 mẫu `edit2ripple` ít | Trung bình (completion có EM/ES) |
| **Technical Depth** | Trung bình: chỉ là một classifier thì nông; sâu hơn nếu phân tích **vì sao** method thắng ở từng task | Cao: định nghĩa "hỗ trợ", thiết kế dataset, metric. Đúng loại "evaluation problem" mà training gọi là hướng mạnh nhất ([05](../../tham-khao/05-danh-gia-khoa-luan.md)) | Trung bình–Cao: thiết kế thí nghiệm có kiểm soát theo loại thay đổi | Trung bình: kết hợp tín hiệu lịch sử, cấu trúc, ngữ nghĩa | Cao, nhưng vượt nguồn lực |
| **Reproducibility** | Cao (theo tài liệu): lexical/BM25/RepoMap chạy CPU | Trung bình: cần API cho cả model trả lời và judge | Cao nếu tự xây lại (quy mô nhỏ, model 7B) | Cao (theo tài liệu) cho phần retrieval; cần kiểm tra corpus ARB có git history không | Thấp |
| **Feasibility** (giả định nguồn lực thấp) | Cao | Trung bình: tốn công gán nhãn và API | Cao | Trung bình–Cao | Thấp |
| **Research Interest** | Trung bình | Cao: liên quan trực tiếp tới độ tin cậy của coding agent | Trung bình–Cao: còn ít người làm, gắn với agent đang sửa code | Trung bình | Trung bình |

## Bảng Lookahead (theo [quy trình MAP](../../tham-khao/03-quy-trinh-chon-de-tai.md#bước-1--map-lookahead-table))

Thang 1–5, sơ bộ, **chỉ để thảo luận**. Cột "Mình hiểu đến đâu?" là của nhóm, agent không điền.

| Hướng | Có ích? | Có mới? | Có làm được? | Có dữ liệu? | Mình hiểu đến đâu? |
|---|---|---|---|---|---|
| D1 Task-aware retrieval | 4 | 3 | 4 | 4 | `TBD` |
| D2 Evidence-grounded QA | 5 | 3 | 3 | 3 | `TBD` |
| D3 Temporal / version-aware | 3 | 3 | 4 | 2 | `TBD` |
| D4 Change ripple | 4 | 2 | 3 | 3 | `TBD` |
| D5 Context interaction | 3 | 2 | 1 | 3 | `TBD` |

## Kiểm tra theo công thức A–B–C–D và checklist "khó thật" ([05](../../tham-khao/05-danh-gia-khoa-luan.md))

| Hướng | B (bài toán) | C (ràng buộc) | D (đánh giá) | Cần thiết kế dataset? | Có failure case? | Phần AI "không biết đúng sai"? |
|---|---|---|---|---|---|---|
| D1 | Chọn file cần đọc cho từng loại task | Token budget; không biết loại task trước; không nhìn gold | MRR, Recall@k, BCY@B, selective success trên ARB | Không bắt buộc (có ARB) | Có (FM03, FM04) | Một phần: định nghĩa relevance theo workflow |
| D2 | Đảm bảo khẳng định về repo có căn cứ | Không có đáp án duy nhất; judge LLM không hoàn hảo | Tỉ lệ khẳng định có trích dẫn đúng; đồng thuận với người | **Có** (nhãn mức khẳng định) | Có (FM10, FM12–14) | **Có, rõ nhất** |
| D3 | Context phản ánh đúng phiên bản hiện tại | Repo thay đổi liên tục; chi phí dựng lại index | Stale-reference rate, pass rate, chất lượng QA theo độ trễ index | **Có** (cặp commit theo loại thay đổi) | Có (FM18–20) | Một phần |
| D4 | Tìm đủ file phải đổi cùng nhau | File không phải code; file mới; ít dữ liệu | Recall theo loại file trên `edit2ripple` | Có thể (mở rộng nhãn loại file) | Có (FM15, FM17) | Một phần |

## Nhận xét để thảo luận

Mỗi nhận xét dưới đây là `[Suy luận]` của người khảo sát.

**Vì sao D1 đáng khảo sát tiếp:** có benchmark tốt, rẻ nhất để bắt đầu, và có một **thí nghiệm quyết định** chạy được bằng CPU trong 1–2 tuần (oracle-per-query trên ARB, xem Kill Criterion của G1). Điểm yếu: nếu đóng góp chỉ là "một router", chiều sâu có thể không đủ cho khóa luận. Cần gắn với câu hỏi "vì sao" (phân tích failure theo task).

**Vì sao D2 đáng khảo sát tiếp:** khớp nhất với tiêu chí "evaluation problem" trong training, và giải quyết vấn đề thật (câu trả lời sai mà tự tin). Điểm yếu: bằng chứng **trực tiếp** về vấn đề chưa có; phải tự đo trước (HF03). Tốn công gán nhãn và API.

**Vì sao D3 cần thận trọng:** thí nghiệm rẻ và rõ, nhưng **tác giả P13 đã công khai đúng hướng mở rộng** (40–60 mẫu, rename/move/xóa). Nếu chọn, nên nhắm vào phần họ chưa nêu (ảnh hưởng lên QA/localization, HF02) thay vì mở rộng completion.

**Vì sao D4 là phát hiện đáng chú ý nhưng cần thu hẹp:** bằng chứng về việc bỏ sót tài liệu và file mới khá rõ (P17), có task sẵn trong ARB, hợp với định hướng Software Engineering của nhóm. Tuy nhiên vòng tìm kiếm thứ hai cho thấy **lan truyền thay đổi trong code đã là một dòng nghiên cứu lâu đời** (CodePlan, Coeditor, Next Edit Prediction, NES), nên phần còn mở chỉ là file không phải code và file mới. Dữ liệu ít (58 mẫu `edit2ripple`, 105 issue P17).

**Vì sao D5 không nên ưu tiên:** chi phí tính toán vượt nguồn lực sinh viên; chưa có thí nghiệm rẻ.

**Kết hợp có thể cân nhắc:** D1 và G2 dùng chung ARB và baseline. Có thể làm cheap experiment của cả hai cùng lúc. D2 và G2 (phần QA) liên quan tự nhiên: "trả lời có căn cứ" và "biết khi nào chưa đủ căn cứ".
