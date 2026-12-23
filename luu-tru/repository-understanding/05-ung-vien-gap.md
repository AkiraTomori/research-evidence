# Ứng viên research gap (Research Gap Candidates)

[← Tổng quan khám phá](00-tom-tat.md) · [← Trang chính](../../RESEARCH_CONTEXT.md)

> **Đây là ứng viên, chưa phải gap đã xác nhận.** Không ứng viên nào được gọi là "novel". Mỗi ứng viên đã qua **một vòng** tìm kiếm "đã có ai làm chưa" (ngày 2026-12-11, web search + arXiv). Một vòng tìm kiếm **không đủ** để kết luận chưa ai làm.
> Mỗi ứng viên đi theo chuỗi: **Problem → Evidence → Existing Method → Observed Limitation → Unresolved Question**.
> Mỗi thẻ dùng các trường của [mẫu thẻ ý tưởng](../../tham-khao/mau/the-y-tuong.md) (Problem / Existing Work / Research Gap / Cheap Experiment / Kill Criterion), cộng thêm các trường brief yêu cầu (Evidence, Partial prior work, Required validation, Risks).
> Trạng thái tất cả: `Exploring` (theo [07](../../07-nhat-ky-quyet-dinh.md)). Agent **không** chọn đề tài.

## Tổng quan

| ID | Ứng viên | Direction | Độ mạnh bằng chứng vấn đề | Baseline rẻ nhất |
|---|---|---|---|---|
| G1 | Chọn chiến lược retrieval theo loại task | D1 | Trung bình (2 nguồn độc lập) | ARB, CPU |
| G2 | Nhận biết khi không nên retrieve hoặc chưa đủ bằng chứng | D1, D2 | Trung bình (1 kết quả âm có số) | ARB selective track, CPU |
| G3 | Kiểm chứng khẳng định có trích dẫn code trong repository QA | D2 | Gián tiếp (chưa có số đo trực tiếp) | SWE-QA/DeepRepoQA, cần API |
| G4 | Stale/mixed-revision context ngoài thay đổi chữ ký và ngoài completion | D3 | Trung bình (n nhỏ) | Tự xây theo P13, rẻ |
| G5 | Bỏ sót file đi kèm (tài liệu, test, config, file mới) khi định vị thay đổi | Mới (nhánh E); edit propagation cho code đã có nhiều công trình | Trung bình (1 nghiên cứu, 3 repo) | ARB `edit2ripple`, CPU |
| G6 | Tương tác giữa các context ngoài code completion | D1 | Gián tiếp | Chưa có baseline rẻ |

---

## G1. Chọn chiến lược retrieval theo loại task (task-conditioned retrieval)

- **Ngày:** 2026-12-11 · **Trạng thái:** `Exploring`
- **Problem:** Với cùng một repository, loại tín hiệu đầu vào (failing trace, review comment, PR intent, issue) đòi hỏi kiểu file khác nhau. Một retriever cố định có thể tốt ở task này nhưng rất kém ở task khác.
- **Evidence:**
  - ARB: method thắng khác nhau theo task (P01 Table 6). `trace2code`: RepoMap MRR 0.2742 so với Qwen3-4B 0.0827 (Table 20).
  - JetBrains: BM25 tốt nhất cho completion, Voyager-3-code tốt nhất cho bug localization (P18).
  - Ước lượng trần (đã tính, xem [HF04](04-phan-tich-that-bai.md#hf04-chọn-retriever-theo-task-vượt-mọi-retriever-đơn-lẻ)): MRR ~0.298 nếu chọn đúng method cho từng task, so với 0.238 của method đơn tốt nhất. **Đây là cận trên lạc quan.**
- **Existing Work:** RRF lai Qwen3-8B + RepoMap (P01 Sec. 8.4); lọc ứng viên theo task (P01 Sec. 10, có tác dụng ngược ở `trace2code`); phân loại query thành 5 loại rồi chọn retriever cho sinh code multi-agent ([2605.05657](https://arxiv.org/abs/2605.05657), NeurIPS 2026 E&D under review, **chưa đọc**); router cho document retrieval ([RetrievalRouter 2608.25625](https://arxiv.org/abs/2608.25625), EMNLP 2026, không phải code); ORDER task-conditioned routing cho RAG ([2609.17012](https://arxiv.org/abs/2609.17012), chưa đọc).
- **Observed Limitation:** chưa thấy nghiên cứu nào đánh giá một bộ chọn chiến lược retrieval theo từng query trên benchmark repository retrieval có nhiều loại task như ARB.
- **Research Gap (câu hỏi chưa trả lời):** Có thể dự đoán chiến lược retrieval tốt hơn từ đặc trưng của tín hiệu đầu vào (không nhìn gold) đủ để thu hẹp một phần đáng kể khoảng cách tới trần oracle-per-task không? Lợi ích còn lại sau khi kiểm soát hiệu ứng repo là bao nhiêu?
- **Potential RQ:** *RQ1.1:* Khoảng cách giữa method đơn tốt nhất và oracle-per-query trên ARB là bao nhiêu, và còn bao nhiêu khi đánh giá theo repo-grouped cross-validation? *RQ1.2:* Bộ chọn đơn giản (luật theo loại tín hiệu, hoặc classifier nhẹ) đạt bao nhiêu phần khoảng cách đó?
- **Cheap Experiment (1–2 tuần):** chạy lexical, BM25, RepoMap (CPU) và một embedding nhỏ (jina-0.5B) trên ARB; tính oracle-per-query và oracle-per-task; so với RRF. Chưa cần xây bộ chọn.
- **Kill Criterion:** nếu oracle-per-query trên các method chạy được với CPU chỉ hơn method đơn tốt nhất < 0.02 MRR / < 3 điểm Recall@20, hoặc lợi ích biến mất khi tính macro theo repo, thì dừng hướng này.
- **Required validation:** chạy lại baseline ARB và đối chiếu với Table 4 (lưu ý RepoMap đã đổi sau bản paper); đọc full text 2605.05657 và ORDER để xem đã có ai làm cho code chưa.
- **Risks:** ARB chỉ có 345 mẫu dương, lệch repo (Gin 25.5%), nên dễ overfit; bộ chọn dễ trở thành "học repo" thay vì "học task"; hướng này nghiêng về kỹ thuật, có thể bị chê thiếu chiều sâu nếu chỉ là một classifier.

## G2. Nhận biết khi không nên retrieve hoặc chưa đủ bằng chứng (selective retrieval / insufficient-evidence detection)

- **Ngày:** 2026-12-11 · **Trạng thái:** `Exploring`
- **Problem:** Có những câu hỏi hoặc issue mà repository hiện tại không chứa câu trả lời (lỗi ở dependency upstream, câu hỏi sai repo). Retriever vẫn trả về danh sách file, và model vẫn trả lời tự tin.
- **Evidence:**
  - Ngưỡng raw score làm **giảm** selective success ở no-gold tự nhiên (P01 Table 19). README ARB: raw confidence "is not yet a reliable repository-independent abstention signal".
  - Câu trả lời sai mà vẫn trôi chảy, tự tin ở 91% lỗi handoff (P15).
  - CODEFILTER/RepoShapley có token "cần retrieve thêm / không cần" nhưng chỉ cho completion (P11, P10).
- **Existing Work:** SlackBench ([2611.05512](https://arxiv.org/abs/2611.05512), có câu không trả lời được/sai tiền đề trên repo thật, **chưa đọc**); AbstentionBench, AgentAbstain (abstention tổng quát, không phải code); trigger `<NEED>/<DONE>` (P10).
- **Observed Limitation:** tín hiệu từ chối duy nhất đã được thử trên repository retrieval (ngưỡng raw score) thất bại; mẫu no-gold tự nhiên của ARB chỉ có 50.
- **Research Gap:** Tín hiệu nào (độ đồng thuận giữa nhiều retriever, phân bố điểm, kiểm tra tham chiếu symbol, hỏi model tự đánh giá) phân biệt được "không có câu trả lời cục bộ" với "có nhưng khó tìm", và có giữ được khi đổi repo không?
- **Potential RQ:** *RQ2.1:* Với các retriever đã có, những tín hiệu không dùng gold nào cải thiện selective success@20 so với "luôn trả kết quả" khi dùng repo-grouped CV? *RQ2.2:* Với repository QA, model có nhận biết được khi evidence không đủ không?
- **Cheap Experiment:** trên ARB selective track, tính một vài tín hiệu rẻ (khoảng cách điểm top-1/top-2, độ chồng lấn giữa top-k của BM25 và RepoMap, tỉ lệ identifier trong query có xuất hiện trong repo) rồi đánh giá theo protocol của paper.
- **Kill Criterion:** nếu không tín hiệu nào vượt "luôn trả kết quả" dưới repo-grouped CV trên mẫu no-gold tự nhiên, **và** không mở rộng được tập no-gold (ví dụ không tìm được thêm issue "upstream"), thì dừng hoặc chuyển sang G3.
- **Required validation:** đọc SlackBench; tìm thêm literature về "unanswerable code question", "selective retrieval code".
- **Risks:** 50 mẫu quá ít để có ý nghĩa thống kê; tự xây thêm mẫu no-gold tốn công gán nhãn; định nghĩa "không có câu trả lời cục bộ" có thể gây tranh cãi.

## G3. Kiểm chứng khẳng định có trích dẫn code trong repository QA (code-grounded claim verification)

- **Ngày:** 2026-12-11 · **Trạng thái:** `Exploring`
- **Problem:** Câu trả lời về repository (giải thích luồng, kiến trúc, dependency) gồm nhiều khẳng định. Người đọc khó biết khẳng định nào thật sự có căn cứ trong code.
- **Evidence:**
  - Lỗi phổ biến là hiểu sai và giải thích hời hợt, không phải hallucination thuần (P06 Table 7).
  - DeepRepoQA trích file và dòng nhưng không kiểm tra span có hỗ trợ khẳng định không; lỗi F1 của họ là nhầm khớp ngữ nghĩa với khớp chính xác "without verification" (P20).
  - RepoEviQA tự gọi là "evidence-grounded" nhưng chỉ chấm bằng rubric, không kiểm tra citation (P21).
  - Model trả lời từ trí nhớ (P09). Câu trả lời sai vẫn tự tin (P15).
  - **Chưa có số đo trực tiếp** về tỉ lệ trích dẫn sai trong repository QA: đây là điểm yếu của ứng viên (xem HF03).
- **Existing Work:** DeepRepoQA (P20, bắt buộc có span); RepoEviQA (P21, rubric); checklist của RepoProbe (P06); citation faithfulness cho văn bản tổng quát (ví dụ [2607.20527](https://arxiv.org/abs/2607.20527), chưa đọc).
- **Observed Limitation:** trong các benchmark đã đọc, không benchmark nào đo riêng **độ đúng của trích dẫn** (span có tồn tại không, có hỗ trợ khẳng định không).
- **Research Gap:** Bao nhiêu phần khẳng định trong câu trả lời repository QA có trích dẫn hỗ trợ đúng? Kiểm tra tự động (tồn tại symbol/dòng, khớp nội dung, judge mức khẳng định) đồng thuận với người đến đâu?
- **Potential RQ:** *RQ3.1:* Với các hệ thống có trích dẫn (DeepRepoQA, agent baseline của SWE-QA), tỉ lệ khẳng định có trích dẫn đúng/sai/không có là bao nhiêu? *RQ3.2:* Tỉ lệ đó tương quan thế nào với điểm judge hiện tại?
- **Cheap Experiment:** lấy 30–50 câu trả lời đã có (nếu artifact DeepRepoQA hoặc SWE-QA có output) hoặc tự sinh bằng model rẻ trên 2 repo SWE-QA; gán nhãn thủ công ở mức khẳng định; viết một bộ kiểm tra deterministic (đường dẫn và dòng có tồn tại không, identifier có xuất hiện trong span không).
- **Kill Criterion:** nếu > 90% khẳng định có trích dẫn đã đúng, hoặc lỗi trích dẫn không liên quan tới điểm judge, thì vấn đề quá nhỏ để thành khóa luận.
- **Required validation:** tìm literature sâu hơn (attribution trong code generation, "code explanation faithfulness"); xem output của DeepRepoQA trên Zenodo.
- **Risks:** gán nhãn thủ công tốn thời gian và cần hiểu repo; ranh giới "hỗ trợ" mơ hồ với khẳng định trừu tượng (kiến trúc); cần API để sinh câu trả lời.

## G4. Stale và mixed-revision context: ngoài thay đổi chữ ký, ngoài completion

- **Ngày:** 2026-12-11 · **Trạng thái:** `Exploring`
- **Problem:** Index, graph, tài liệu và context của agent được dựng ở một thời điểm; repository tiếp tục thay đổi. Context lỗi thời có thể dẫn model tới code không còn đúng.
- **Evidence:**
  - Stale signature context: 13–15/17 output khớp chữ ký cũ (P13).
  - Hai công cụ công khai trả context trộn revision ở 30/30 lần thử trong cửa sổ refresh (P24).
  - 2.6% path claim trong context file bị stale, 39% chưa sửa; 29% rule bị vi phạm (P25).
  - Các cơ chế incremental (P23, P14, Codebase-Memory) chưa được đo về độ đúng sau cập nhật.
- **Existing Work:** P13 (diagnostic completion), P24 (hợp đồng nhất quán revision), Merkle diff (P23), content hash (Codebase-Memory), sinh lại theo file (P14), mtime cache (Aider P03).
- **Observed Limitation:** P13 chỉ có 17 mẫu, chỉ thay đổi chữ ký, chỉ completion, retrieval oracle. P24 chỉ đo tính nhất quán, không đo ảnh hưởng tới kết quả. **Chưa thấy nghiên cứu đo ảnh hưởng của index lỗi thời lên QA hoặc localization.**
- **Research Gap:** Mức lỗi thời nào (số commit, loại thay đổi: rename/move/xóa/đổi ngữ nghĩa) làm giảm chất lượng QA hoặc localization bao nhiêu? Phát hiện context lỗi thời trước khi dùng có rẻ hơn dựng lại index không?
- **Potential RQ:** *RQ4.1:* Trên SWE-QA hoặc IssueLoc, chất lượng thay đổi thế nào khi index dựng lại tại commit cũ hơn N commit? *RQ4.2:* Loại thay đổi nào gây hại nhiều nhất?
- **Cheap Experiment:** tái lập thiết kế P13 với thêm các loại thay đổi rename/move/xóa trên cùng 5 repo, dùng model nhỏ, 40–60 mẫu (đúng con số tác giả đề xuất).
- **Kill Criterion:** nếu với các loại thay đổi khác, khi có cả context hiện tại, tỉ lệ lỗi do stale < 10%, hoặc nhóm tác giả P13 đã công bố bản mở rộng, thì chuyển hướng.
- **Required validation:** liên hệ tác giả P13 xin artifact; kiểm tra xem bản journal của P13 đã mở rộng chưa; đọc Codebase-Memory, CodeNib.
- **Risks:** **Tác giả P13 đã nêu đúng hướng mở rộng này là future work**, có khả năng họ tự làm trước (rủi ro trùng lặp cao). Retrieval oracle làm kết quả kém thực tế. Hiện tượng có thể nhỏ khi agent tự đọc file hiện tại thay vì dùng index.

## G5. Bỏ sót file đi kèm khi định vị thay đổi (co-change: tài liệu, test, config, file mới)

- **Ngày:** 2026-12-11 · **Trạng thái:** `Exploring` · **Hướng mới, ngoài 3 direction ban đầu**
- **Problem:** Một thay đổi thực tế thường chạm nhiều file, gồm cả file không phải code (tài liệu, cấu hình, changelog) và file mới. Agent và localizer tập trung vào code.
- **Evidence:**
  - 85.6% instance SWE-bench Pro sửa ≥ 2 file (P17).
  - Recall tài liệu 0% với Agentless/CoSIL/RRL/LocAgent ở Ansible; tốt nhất đoán đúng 30% file mới (P17).
  - ARB có task `edit2ripple` riêng; method tốt nhất chỉ đạt R@20 ~0.71 (P01 Table 25).
  - Chỉ cho agent biết test liên quan đã giảm regression từ 6.08% xuống 1.82% (P22).
- **Existing Work:** TDAD (P22, graph code–test); ARB `edit2ripple`; CoRanker (2024, learning-to-rank co-change, chưa đọc); TestPrune (FSE 2026, chưa đọc); kỹ thuật kinh điển mining co-change từ lịch sử version (chưa khảo sát trong đợt này).
  **Dòng nghiên cứu edit propagation cho code đã có từ trước** (tìm thấy ở vòng tìm kiếm thứ hai, mới xác minh metadata, chưa đọc): CodePlan ([2309.12499](https://arxiv.org/abs/2309.12499), Microsoft, dùng change may-impact analysis + planning để lan truyền sửa đổi theo dependency); Coeditor ([2305.18584](https://arxiv.org/abs/2305.18584), ICLR 2024); Next Edit Prediction ([2508.10074](https://arxiv.org/abs/2508.10074)); NES ([2508.02473](https://arxiv.org/abs/2508.02473), FSE 2026 Industry); TRACE (ASE 2025, theo kết quả tìm kiếm, chưa xác minh). Các công trình này chủ yếu dự đoán **sửa đổi tiếp theo trong code**.
- **Observed Limitation:** P17 chỉ có 3 repo Python, 105 issue, không đề xuất phương pháp. Chưa thấy so sánh giữa tín hiệu lịch sử (co-change), tín hiệu cấu trúc (graph) và LLM trên cùng một benchmark ripple. Phần **lan truyền thay đổi trong code** đã có nhiều công trình; phần ít được đề cập hơn (theo những gì đã thấy) là **file không phải code** (tài liệu, config) và **file mới** trong bối cảnh agent định vị thay đổi từ issue.
- **Research Gap:** Tín hiệu co-change lịch sử có bổ sung được cho retrieval cấu trúc hoặc ngữ nghĩa ở những loại file mà agent bỏ sót (tài liệu, config, test) không?
- **Potential RQ:** *RQ5.1:* Trên `edit2ripple` của ARB, thêm điểm co-change lịch sử (tính từ git log trước base commit) cải thiện Recall@k bao nhiêu, chia theo loại file? *RQ5.2:* Lỗi bỏ sót tập trung ở loại file nào?
- **Cheap Experiment:** tính co-change từ git history của các repo `edit2ripple` (58 mẫu), kết hợp RRF với BM25/RepoMap; phân loại gold file theo loại (code/test/doc/config).
- **Kill Criterion:** nếu co-change không cải thiện Recall@20 so với retriever tốt nhất, hoặc 58 mẫu quá ít để thấy khác biệt, và không có benchmark ripple lớn hơn, thì dừng.
- **Required validation:** đọc CoRanker, TestPrune, literature co-change kinh điển; kiểm tra corpus ARB có giữ git history không (snapshot có thể không có `.git`, `Needs investigation`).
- **Risks:** co-change mining và edit propagation đều đã được nghiên cứu nhiều; đóng góp phải nằm ở loại file bị bỏ sót và bối cảnh agent, nếu không sẽ trùng với CodePlan/Coeditor/Next Edit Prediction; dữ liệu ripple ít.

## G6. Tương tác giữa các context ngoài code completion

- **Ngày:** 2026-12-11 · **Trạng thái:** `Exploring` · **Ưu tiên thấp**
- **Problem:** Giá trị của một file/chunk phụ thuộc vào những gì đi cùng nó; context "đúng" vẫn có thể làm hại.
- **Evidence:** P10, P11 (completion); P02 2-hop gây hại; P12 recall tăng mà Pass@1 không đổi.
- **Existing Work:** RepoShapley (Shapley qua surrogate), CODEFILTER (đánh giá từng chunk).
- **Observed Limitation:** cả hai chỉ cho completion; dựa trên log-likelihood của đáp án chuẩn, khó áp dụng cho QA mở.
- **Research Gap:** Hiện tượng tương tác có xuất hiện trong localization hoặc QA không?
- **Cheap Experiment:** chưa nghĩ ra thí nghiệm rẻ. Đo cần nhiều lần gọi model cho mỗi tập con.
- **Kill Criterion:** nếu không thiết kế được thí nghiệm dưới ngân sách API của nhóm, thì loại.
- **Risks:** chi phí tính toán cao (2^K tập con); RepoShapley cần H100; khó cho sinh viên.

---

## Câu hỏi "đã có ai làm chưa" đã chạy (2026-12-11)

| Ứng viên | Truy vấn | Kết quả |
|---|---|---|
| G1 | adaptive retrieval strategy selection / router cho code repository | Chỉ thấy 2605.05657 (sinh code multi-agent, phân loại query) và router cho document RAG. Không thấy router trên benchmark repository retrieval nhiều task. |
| G2 | abstention / unanswerable trong codebase QA | SlackBench (chưa đọc), các benchmark abstention tổng quát. |
| G3 | citation verification cho câu trả lời về code | Không thấy công trình riêng cho code; có công trình citation tổng quát. |
| G4 | stale index / version-aware retrieval cho code | P13, P24, P23, Codebase-Memory, AOCI. Không thấy nghiên cứu đo stale trên QA/localization. |
| G5 | change impact / co-change với LLM agent; next edit location prediction; CodePlan, CoEditor | P17, P22, CoRanker (2024). Vòng 2: CodePlan, Coeditor, Next Edit Prediction, NES, TRACE (edit propagation trong code). Không thấy benchmark co-change mức repository gồm cả file không phải code. |

Mỗi ứng viên cần **ít nhất một vòng tìm kiếm nữa** (citation graph của P01, P13, P17 qua Semantic Scholar; Google Scholar) trước khi coi là gap.
