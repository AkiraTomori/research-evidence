# Bản đồ nghiên cứu (Research Landscape): sáu nhánh A–F

[← Tổng quan khám phá](00-tom-tat.md) · [← Trang chính](../../RESEARCH_CONTEXT.md)

> Truy cập nguồn: 2026-12-11. Mã P01–P27 trỏ tới [ma trận paper](02-ma-tran-paper.md).
> Nhãn `[Suy luận]` đánh dấu nhận định của người khảo sát. Mọi thứ khác có nguồn.

## Bức tranh chung

Sáu nhánh đều xoay quanh một câu hỏi: **làm sao đưa đúng phần nhỏ của một repository lớn vào tầm xử lý của người hoặc model, đúng lúc và đúng phiên bản, rồi suy luận đúng trên phần đó.**

```text
            ┌──────────── F. Architecture & Evolution ───────────┐
            │ (repository thay đổi theo thời gian; kiến trúc      │
            │  thực tế khác kiến trúc được tài liệu hóa)          │
            ▼                                                     ▼
A. Exploration ──► B. Context Retrieval ──► D. Comprehension / QA
(agent tự đi tìm)   (chọn file/chunk cho task)  (trả lời, giải thích)
        ▲                    ▲                        │
        └──── C. Dependency Understanding ────────────┤
              (graph, call/data flow)                 ▼
                                             E. Change Impact
                                             (sửa X thì còn ảnh hưởng gì)
```

`[Suy luận]` Ranh giới giữa các nhánh trong literature 2025–2026 rất mờ. Một paper thường thuộc 2–3 nhánh. Ví dụ ARB (P01) là benchmark retrieval (B), nhưng task `edit2ripple` là change impact (E), còn track agent là exploration (A).

## Xu hướng 2025–2026 quan sát được

1. **Chuyển từ "sinh code" sang "hiểu repository".** Có ít nhất 6 benchmark QA mức repository mới trong 2025–2026: SWE-QA (P05), SWE-QA-Pro (P07), RepoProbe (P06), StackRepoQA (P09), RepoEviQA (P21), CoReQA.
2. **Chuyển từ một chiến lược retrieval sang đánh giá theo task và ngân sách.** ARB đo theo workflow và token budget (BCY@B); JetBrains (P18) so sánh theo task và compute.
3. **Agentic exploration không còn được mặc định là tốt hơn.** P15: semantic search thắng deep agent 65.2% so với 46.2%. P17: lợi ích đến chủ yếu từ khám phá nhiều lượt, không phải từ multi-agent. P04: model nhỏ giữ được phần lớn chất lượng với chi phí thấp hơn nhiều.
4. **Context nhiều hơn hoặc "liên quan hơn" không có nghĩa là kết quả tốt hơn.** RepoGraph 2-hop (P02), harmful chunk (P11, P10), recall dependency tăng mà Pass@1 không đổi (P12).
5. **Bắt đầu chú ý tới thời gian và phiên bản**: stale context (P13), mixed-revision (P24), context file lỗi thời (P25). Phần lớn là preprint nửa cuối 2026, cỡ mẫu nhỏ.
6. **LLM-as-judge có mặt ở gần như mọi benchmark QA.** Độ tin cậy của judge được báo cáo không đồng đều (P06, P07 không có số đồng thuận với người; P09, P15, P20 có).

---

## A. Repository Exploration

**Scope.** Developer hoặc agent tự khám phá một repository chưa biết: dùng shell/grep/đọc file nhiều lượt, dùng index hoặc graph làm công cụ, hoặc dùng bản đồ repo tĩnh.

**Khái niệm kỹ thuật.** Agentic exploration (vòng lặp ReAct với tool chỉ đọc); repository map (Aider RepoMap: tree-sitter + PageRank trong một token budget, P03); code graph làm tool (LocAgent P16, `codebase_graph` trong P23); orchestrator + sub-agent (P15); cost-aware exploration (P04).

**Bằng chứng chính.**
- Cho model khám phá nhiều lượt là yếu tố quan trọng nhất: F1 từ 0.199 (không truy cập repo) lên 0.677 (có REPL); thêm tool repo, registry map hay multi-agent bắt buộc không giúp thêm có ý nghĩa (P17, Table V, X).
- Deep agent (orchestrator + sub-agent) thua semantic search trên SWE-QA, và 41.8% lỗi của nó là lỗi handoff "im lặng" (P15).
- Model nhỏ (Qwen3-4B) giữ 78–94% Hit@3 của model tham chiếu với 84–95% ít token hơn (P04).
- Agent có log trong ARB không chạm vào gold file nào ở 27–35% mẫu (P01, Sec. 8.7).
- Có index cấu trúc trong cùng harness tăng resolve +7.9 điểm (P23), nhưng so với một agent khác chỉ dùng ripgrep thì không có ý nghĩa thống kê.

**Còn bỏ ngỏ.**
- Khi nào nên dùng index dựng sẵn, khi nào nên để agent tự khám phá? P15 chỉ xét snapshot cố định, điều kiện có lợi cho index. Tác giả gợi ý router lai nhưng chưa thử.
- Tác động của exploration lên chi phí và chất lượng ở repository đang thay đổi: chưa thấy nghiên cứu.

## B. Repository Context Retrieval

**Scope.** Cho một task (issue, failing trace, review comment, câu hỏi), chọn file, symbol hoặc chunk nào đưa vào context trong một ngân sách token.

**Khái niệm kỹ thuật.** Lexical/BM25; dense embedding (Qwen3-Embedding, jina-code, Voyager-code); hybrid và RRF; graph-based (RepoGraph P02, SpIDER); structure-based không dùng vector (RepoMap P03); task-aware design (P18); context filtering (CODEFILTER P11, RepoShapley P10); selective retrieval / abstention (P01); file-level và chunk-level (P19, P18).

**Bằng chứng chính.**
- **Không có phương pháp nào thắng mọi task**: ARB task winner khác nhau theo workflow (P01, Table 6); BM25 thắng code completion còn dense thắng bug localization (P18).
- **Metric retrieval và kết quả cuối cùng có thể không đi cùng nhau**: FeatLens tăng DR@15 thêm 11–17 điểm nhưng Pass@1 không khác biệt có ý nghĩa, và Oracle cũng chỉ ngang bằng (P12, Table 3).
- **Chunk có thể gây hại**, và giá trị của chunk phụ thuộc vào các chunk khác: 5.6% chunk negative, ảnh hưởng 19.81% instance (P11); 24% chunk RepoShapley giữ lại nằm ở đuôi điểm thấp của retriever (P10). Cả hai chỉ đo trên code completion.
- **Retriever bỏ sót file cần sửa**: context của chunk BM25 và dense không chứa file cần sửa ở 26–28% issue (P19, Table 2).
- **Từ chối bằng ngưỡng điểm không hoạt động**: ngưỡng trên raw score làm giảm selective success ở mẫu no-gold tự nhiên (P01, Table 19).

**Còn bỏ ngỏ.** Chọn chiến lược theo task một cách tự động; tín hiệu từ chối tốt hơn raw score; tác động tương tác giữa các context ngoài code completion; retrieval ở mức symbol/span (ARB chỉ ở mức file, evidence trung vị 4.7% của file).

## C. Dependency Understanding

**Scope.** Xác định quan hệ trực tiếp và gián tiếp giữa các thành phần (call, import, inherit, data flow), và dùng chúng để suy luận xuyên file.

**Khái niệm kỹ thuật.** Code graph mức dòng (P02), mức symbol (P16, P23), graph tính năng (P12); Code Property Graph, program slicing, data flow (nền tảng, **chưa có paper 2025–2026 nào được đọc trong đợt này**); dependency recall (DR@K).

**Bằng chứng chính.**
- Graph-RAG tốt hơn File-RAG trên câu hỏi QA Java (6.12 so với 5.66, P09).
- Graph mở rộng quá xa thì gây nhiễu (RepoGraph 2-hop, P02).
- Phân tích tĩnh bỏ sót runtime binding, quy ước framework, cấu hình ngoài (P12 §5.1; P22 §6).
- Câu hỏi Data & Control Flow là loại "Where" khó nhất trong SWE-QA-Pro (P07).

- DependEval (P08): Multi-file Editing khó với mọi model; C# và Java khó hơn Python/JS (Sec. 4.4). Lưu ý task Dependency Recognition cho sẵn chuỗi file, nên đo việc sắp xếp quan hệ hơn là việc tìm dependency.

**Còn bỏ ngỏ.** Static so với runtime dependency trong bối cảnh LLM (chưa tìm thấy nghiên cứu có thực nghiệm trong đợt này); vì sao model hiểu từng file mà vẫn suy luận sai khi ghép nhiều file. `[Suy luận]` Nhánh này **mỏng nhất** trong khảo sát: cần tìm thêm các nghiên cứu về data flow/program slicing kết hợp LLM.

## D. Repository Comprehension / QA

**Scope.** Trả lời câu hỏi đòi hỏi hiểu cả repository (kiến trúc, nghiệp vụ, luồng xuyên module) và đánh giá việc hiểu thay vì sinh code.

**Khái niệm kỹ thuật.** Repository-level QA benchmark; checklist/rubric evaluation (P06, P21); LLM-as-judge; contamination control (P07 lọc câu trả lời được mà không cần repo; P09 tách theo knowledge cutoff); evidence-grounded answer có trích file và dòng (P20).

**Bằng chứng chính.**
- Câu hỏi repository QA thật sự đa file: trong SWE-QA, 77.6% câu cần kiến thức xuyên file, 90.9% cần suy luận nhiều bước, đáp án trung bình liên quan 3.19 file (P05 Sec. 2.5). "Architecture exploration" là loại khó nhất (P05 Table 4).
- Model mạnh nhất cũng chỉ đạt ~62% trên RepoProbe, perfect solve 27.5% (P06).
- Lỗi phổ biến nhất: hiểu sai câu hỏi (32.7%) và giải thích hời hợt (28.2%), hơn là hallucination thuần (3.7%) (P06, Table 7).
- Model trả lời từ kiến thức sẵn có thay vì phân tích repository (P09).
- Agent giúp model mạnh nhưng có thể làm hại model yếu khi dùng tool (Llama-3.3-70B trong P07).
- Câu trả lời sai vẫn trôi chảy và tự tin (91% lỗi handoff trong P15).

**Còn bỏ ngỏ.** Kiểm tra tự động xem bằng chứng được trích dẫn có hỗ trợ khẳng định hay không (P20 trích file/dòng nhưng không kiểm tra; P21 chỉ dùng rubric); nhận biết khi chưa đủ bằng chứng để trả lời (chỉ thấy SlackBench có câu không trả lời được, chưa đọc); độ tin cậy của judge.

## E. Change Impact Analysis

**Scope.** Một thay đổi ảnh hưởng tới đâu: file sửa đồng thời, test liên quan, regression.

**Khái niệm kỹ thuật.** Impact analysis trên graph code–test (P22); co-change / evolutionary coupling (CoRanker, 2024); multi-file change localization (P17); task `edit2ripple` (P01); regression test selection (TestPrune, FSE 2026, chưa đọc).

**Bằng chứng chính.**
- Phần lớn issue thực tế cần sửa nhiều file: 85.6% trong SWE-bench Pro so với 14.2% trong SWE-bench Verified (P17).
- Agent bỏ sót thay đổi tài liệu đi kèm (recall tài liệu 0–29% ở Ansible) và hầu như không đề xuất được file mới (P17).
- Đưa bản đồ test cho agent giảm regression từ 6.08% xuống 1.82%; chỉ dặn "hãy làm TDD" lại tăng lên 9.94% (P22).

**Còn bỏ ngỏ.** Chưa tìm thấy benchmark chuẩn cho change impact mức repository dành cho LLM/agent (một lần tìm kiếm không ra kết quả liên quan). `[Suy luận]` Nhánh này có bằng chứng vấn đề rõ nhưng **thiếu benchmark đánh giá chung**, vừa là cơ hội vừa là rủi ro.

## F. Architecture Recovery & Repository Evolution

**Scope.** Khôi phục kiến trúc từ code; khoảng cách giữa kiến trúc tài liệu hóa và kiến trúc thực tế; giữ cho biểu diễn repository (index, graph, tài liệu) đúng khi code thay đổi.

**Khái niệm kỹ thuật.** Architecture recovery (ACDC, Bunch, ARC... được LLM tinh chỉnh trong P26); LLM pipeline sinh sơ đồ (P27); architecture drift/erosion; stale context (P13); mixed-revision context (P24); incremental indexing (Merkle diff P23, content hash Codebase-Memory, regenerate-per-file P14, mtime cache của Aider P03).

**Bằng chứng chính.**
- Code stale làm model gọi sai chữ ký ở 13–15/17 mẫu; trộn thêm code hiện tại giảm còn ~25% (P13).
- Hai công cụ code-intelligence công khai trả context trộn revision ở 30/30 lần thử trong cửa sổ refresh (P24).
- 29% quy tắc dependency ghi trong context file của agent bị code vi phạm; 2.6% path claim bị stale (P25).
- LLM tinh chỉnh kết quả recovery nâng MoJoFM trung bình 0.39 → 0.67 (P26).

**Còn bỏ ngỏ.**
- Stale context ngoài thay đổi chữ ký (rename, move, xóa, đổi ngữ nghĩa); ảnh hưởng tới QA và localization, không chỉ completion. P13 tự nêu đây là hướng tiếp theo.
- Các cơ chế cập nhật tăng dần đều **chưa được đo** về độ đúng sau cập nhật (P23 nói rõ incremental "not load-bearing"; P14 không đo; P24 chỉ đo tính nhất quán revision của hệ thống của chính tác giả).

---

## Quan hệ giữa các nhánh: những điểm nối có bằng chứng

| Điểm nối | Bằng chứng | Hệ quả cho việc chọn hướng |
|---|---|---|
| B → D: chọn context ảnh hưởng tới QA | Retrieval miss là 53.6% lỗi của semantic search (P15) | Có thể nghiên cứu retrieval bằng metric QA, không chỉ Recall@k |
| A ↔ B: index hay khám phá | P15 (index thắng ở snapshot tĩnh), P17 (khám phá nhiều lượt thắng), P23 (index giúp trong cùng harness) | Câu hỏi "khi nào dùng cái nào" chưa có lời giải |
| B ↔ E: `edit2ripple` | ARB có task riêng; P17 cho thấy tài liệu và file mới bị bỏ sót | Change impact có thể được đặt bài toán thành retrieval |
| F → B, D: phiên bản | P13 (completion), P24 (tool), P25 (tài liệu) | Chưa có nghiên cứu nào đo stale context trên QA hoặc localization |
| C → B: graph | P02, P12, P16, P09 | Graph giúp recall nhưng mở rộng quá xa thì hại; chưa rõ ngưỡng theo task |
