# Phân tích failure mode

[← Tổng quan khám phá](00-tom-tat.md) · [← Trang chính](../../RESEARCH_CONTEXT.md)

> Truy cập nguồn: 2026-12-11. Mã P01–P27: [ma trận paper](02-ma-tran-paper.md).
> **Nhóm chưa tự chạy thí nghiệm nào.** Vì vậy không có failure nào ở đây là kết quả tự kiểm chứng.

## Ba mức bằng chứng (định nghĩa dùng trong file này)

| Mức | Định nghĩa |
|---|---|
| **Documented** | Tác giả báo cáo lỗi của **chính phương pháp họ đề xuất**, có số liệu hoặc ví dụ. |
| **Observed** | Một paper **đo được** lỗi của phương pháp hoặc hệ thống **đã có** (của người khác, hoặc baseline), có số liệu hoặc ví dụ cụ thể. Đây vẫn là kết quả công bố, chưa phải kết quả nhóm tự tái hiện. |
| **Hypothesized** | Giả thuyết của người khảo sát, suy ra từ thiết kế hoặc từ khoảng trống trong thí nghiệm. **Chưa có số liệu.** Cần thí nghiệm để xác nhận hoặc bác bỏ. |

**Ánh xạ sang thuật ngữ của brief:** brief phân biệt "kết quả được công bố" với "kết quả tự kiểm chứng". Ở đây cả **Documented** và **Observed** đều là *kết quả được công bố* (khác nhau ở chỗ lỗi thuộc phương pháp của chính tác giả hay của hệ thống khác). *Kết quả tự kiểm chứng* sẽ mang nhãn riêng **"Reproduced by team"**; hiện **chưa có mục nào** mang nhãn này.

Cột "Tái hiện được?" đánh giá **từ tài liệu**: artifact có công khai không, chi phí bao nhiêu. Chưa ai thử.

## Bảng tổng hợp

| ID | Failure | Nhánh | Mức | Nguồn | Tái hiện được? (theo tài liệu) |
|---|---|---|---|---|---|
| FM01 | Retriever không đưa ra file cần sửa | B | Observed | P19 Table 2 | Trung bình: code P19 chưa phát hành; đo tương tự trên ARB được |
| FM02 | Agent không chạm vào gold file nào | A | Observed | P01 Sec. 8.7 | Có trajectory trên HF |
| FM03 | Embedding xếp test trên implementation (`trace2code`) | B | Observed | P01 Sec. 9.1 | Cao: ARB + embedding |
| FM04 | Từ chối bằng ngưỡng raw score làm giảm selective success | B | Observed | P01 Table 19 | Cao: lexical/BM25 chạy CPU |
| FM05 | Graph mở rộng 2-hop làm kết quả kém hơn baseline | C, B | Documented | P02 Table 4 | Trung bình: cần SWE-bench + GPT-4o |
| FM06 | Chunk retrieve được gây hại cho completion | B | Observed | P11 Sec. 3.2 | Thấp: code P11 không công khai |
| FM07 | Giá trị chunk phụ thuộc tương tác; đánh giá từng chunk riêng là không đủ | B | Documented (ablation) | P10 Table 2, Fig. 4 | Thấp: cần H100 |
| FM08 | Dependency recall tăng nhưng Pass@1 không đổi, kể cả Oracle | C, B | Documented | P12 Table 3 | Thấp: không có code |
| FM09 | Refinement loại bỏ interface cần thiết | C | Documented | P12 Sec. 4.5 | Thấp |
| FM10 | Lỗi handoff orchestrator–sub-agent, câu trả lời sai mà vẫn tự tin | A, D | Observed | P15 Sec. 6.4, Table 5 | `Needs investigation` (chưa rõ trace) |
| FM11 | Agent làm hại model dùng tool kém | A, D | Observed | P07 Table 2 | Trung bình |
| FM12 | Trả lời từ kiến thức sẵn có thay vì phân tích repo | D | Observed | P09 Sec. 4.1, 5.3 | Trung bình (Zenodo) |
| FM13 | Hiểu sai câu hỏi, giải thích hời hợt, sửa code thay vì trả lời | D | Observed | P06 Table 7 | Trung bình (Docker + API) |
| FM14 | QA định vị sai: nhầm khớp ngữ nghĩa với khớp chính xác, không kiểm chứng | D | Documented | P20 App. E | Trung bình |
| FM15 | Bỏ sót thay đổi tài liệu đi kèm và file mới | E | Observed | P17 Table XII–XIII | `Needs investigation` (chưa có URL artifact) |
| FM16 | Bịa đường dẫn khi không truy cập repo | A | Observed | P17 Sec. V | Cao (chỉ cần LLM + danh sách file) |
| FM17 | Prompt "hãy làm TDD" làm tăng regression | E | Observed | P22 Table 4 | Trung bình (model 30B local) |
| FM18 | Context stale khiến model gọi chữ ký lỗi thời | F | Observed | P13 Sec. 4.1 | Cao (17 mẫu; tự xây lại được) |
| FM19 | Công cụ code-intelligence trả context trộn revision | F | Observed | P24 | Trung bình (Go, harness MIT) |
| FM20 | Khẳng định trong context file sai hoặc stale; rule bị code vi phạm | F | Observed | P25 Sec. 4 | Trung bình (dữ liệu lớn) |
| FM21 | Index nén mất identifier nguyên văn | F, D | Documented | P14 Finding B | Thấp (xung đột lợi ích, dữ liệu một phần) |
| FM22 | Compressor sửa văn bản làm patch không apply được | B | Observed | P19 Sec. 4.1 | Trung bình |
| HF01 | Cập nhật index theo từng file để lại quan hệ stale ở file không đổi | F | Hypothesized | Suy từ P14 | Cần thí nghiệm |
| HF02 | Stale context cũng làm hại QA và localization, không chỉ completion | F, D | Hypothesized | Suy từ P13, P15 | Cần thí nghiệm |
| HF03 | Evidence được trích trong câu trả lời QA thường không hỗ trợ khẳng định | D | Hypothesized | Suy từ P20, P21, P15 | Cần thí nghiệm |
| HF04 | Chọn retriever theo loại task có thể vượt mọi retriever đơn lẻ | B | Hypothesized | Suy từ P01 Table 6, P18 | Ước lượng được ngay từ bảng công bố |
| HF05 | Judge LLM chấm cao câu trả lời trôi chảy nhưng sai | D | Hypothesized | Suy từ P15 (91%), P06/P07 không có số đồng thuận | Cần thí nghiệm |

---

## Chi tiết

### FM01. Retriever không đưa ra file cần sửa
1. **Paper/phương pháp:** chunk BM25 và dense CodeRankEmbed, được đo trong P19.
2. **Đầu vào:** issue SWE-rebench, context bị giới hạn bằng budget của phương pháp đề xuất.
3. **Cơ chế:** xếp hạng code theo độ giống với issue.
4. **Sai ở đâu:** context không chứa file cần sửa nào ở 26.2% (BM25) và 27.5% (dense) issue; chỉ 20.9% và 16.5% số dòng thuộc file cần sửa (Table 2). Ví dụ: fix sửa `dvc/repo/diff.py` mà không retriever nào đưa ra (Table 3).
5. **Tác giả ghi nhận:** có, đây là luận điểm chính ("rank code by its similarity to the issue rather than by whether it must change").
6. **Bằng chứng:** số liệu trên 300 issue, 2 model.
7. **Tái hiện:** code hứa phát hành; có thể đo hiện tượng tương tự bằng Recall@k của BM25/dense trên ARB hoặc IssueLoc-Bench.
8. **Đã được khắc phục?** P19 đề xuất để model tự chọn file. SweRank (trained) đạt gần tương đương. Chỉ thử với một lần gọi patch, không thử với agent nhiều lượt.
9. **Chưa xử lý:** repository đa ngôn ngữ; agent nhiều lượt; budget nhỏ.

### FM02. Agent không chạm vào gold file nào
1. **Phương pháp:** GPT-5.4-mini và Codex CLI (GPT-5.4/5.5), track trajectory có log của ARB (P01).
2. **Đầu vào:** tín hiệu workflow (trace, comment, PR intent) + repository tại base commit; tối đa 16 tool call / 20 lượt.
3. **Sai ở đâu:** không đọc gold file nào ở 35.2% mẫu (OpenAI) và 27.2–29.3% (Codex) (Sec. 8.7).
4. **Tác giả ghi nhận:** có.
5. **Tái hiện:** trajectory GPT-5.4-mini được phát hành trên HF (`releases/trajectories/...`), có thể phân tích lại mà không cần chạy agent.
6. **Chưa xử lý:** nguyên nhân (giới hạn lượt, chiến lược tìm kiếm, mô tả task) chưa được phân tích sâu.

### FM03. Embedding xếp test trên implementation (`trace2code`)
1. **Phương pháp:** các embedding retriever trong ARB (P01 Sec. 9.1).
2. **Đầu vào:** output lỗi tái hiện được (failure trace); gold là file gây lỗi, không phải test đang hiện ra.
3. **Cơ chế:** xếp hạng theo độ giống ngữ nghĩa giữa trace và file.
4. **Sai ở đâu:** file test xuất hiện trong trace được xếp trên file implementation gây lỗi. Qwen3-4B (MRR tốt nhất chung) chỉ đạt MRR 0.0827 ở task này, so với RepoMap 0.2742 (Table 20). Chiều ngược lại cũng có (ví dụ Caddy: pplx xếp gold đầu tiên, RepoMap bỏ lỡ).
5. **Tác giả ghi nhận:** có.
6. **Bằng chứng:** Table 20 và ví dụ ở Sec. 9.1.
7. **Tái hiện:** cao (ARB + một embedding nhỏ).
8. **Khắc phục:** lọc ứng viên theo task (Sec. 10) có ảnh hưởng, nhưng chỉ giữ test thì `trace2code` về 0.
9. **Chưa xử lý:** `trace2code` tập trung ở Gin (56/101) và click (26/101), nên chưa rõ hiện tượng có tổng quát không.

### FM04. Từ chối bằng ngưỡng raw score không hoạt động
1. **Phương pháp:** lexical, BM25, jina-code với ngưỡng top-score chọn bằng cross-validation theo repo (P01 Sec. 8.8).
2. **Đầu vào:** 50 mẫu no-gold tự nhiên (issue được giải quyết ở ngoài repository) trộn với mẫu dương.
3. **Sai ở đâu:** theo protocol chỉ dùng no-gold tự nhiên, selective success giảm: lexical 0.499→0.294, jina 0.489→0.334, BM25 0.463→0.220 (Table 19). Raw score không phân biệt được "giải quyết ở nơi khác" với "issue cục bộ hợp lý".
4. **Tác giả ghi nhận:** có, gọi là "negative result".
5. **Tái hiện:** cao, chạy bằng CPU.
6. **Chưa xử lý:** chưa có tín hiệu thay thế nào được thử trên benchmark này. Mẫu no-gold tự nhiên chỉ có 50, phân bố lệch (pytest 14, vite 14).

### FM05. Graph mở rộng quá xa làm kết quả kém hơn
- **Phương pháp:** RepoGraph + Agentless, 2-hop, chèn dạng phẳng (P02, Table 4).
- **Sai ở đâu:** resolve 26.00 so với baseline 27.33, ~10.5k token context. Bản tóm tắt 2-hop đạt 28.67.
- **Tác giả ghi nhận:** có, giải thích là nhiễu.
- **Chưa xử lý:** chọn số hop hoặc lượng context theo task: chưa nghiên cứu. Không có kiểm định thống kê; chênh lệch nhỏ trên 300 mẫu.

### FM06 & FM07. Chunk gây hại và giá trị phụ thuộc tương tác
- **FM06 (P11):** trên top-10 chunk của RepoEval-API, 5.6% là negative, xuất hiện trong 19.81% instance. Bỏ chunk negative nâng EM 47.27→49.96.
- **FM07 (P10):** thay chấm điểm theo coalition bằng đo từng chunk riêng làm giảm kết quả (Table 2, hàng 2). Trên RepoEval-API, 24% chunk được giữ đến từ đuôi điểm thấp của retriever.
- **Chưa xử lý:** cả hai **chỉ ở code completion Python** (P10 có phụ lục Java/C#/TS). Tác giả P11 nêu rõ chưa thử generation, repair, QA. Chưa có nghiên cứu về tương tác context trong repository QA hoặc localization.

### FM08. Dependency recall tăng mà kết quả cuối không đổi
- **Phương pháp:** FeatLens (P12).
- **Sai ở đâu:** DR@15 tăng 11.2–17.4 điểm so với UniXcoder, nhưng Pass@1 trên DevEval (DeepSeek-V3.2) là 42.24 so với 41.40, không có ý nghĩa thống kê. **Oracle dependency chỉ đạt 42.73.** DIR (tỉ lệ thật sự gọi dependency) của Oracle chỉ 76.68–81.02.
- **Tác giả ghi nhận:** có, ghi rằng khác biệt không có ý nghĩa thống kê.
- **`[Suy luận]`:** hoặc Pass@1 của DevEval không nhạy với context, hoặc nút thắt nằm ở việc model **dùng** context chứ không ở việc **tìm** context. Đây là lý do cần đánh giá retrieval bằng tác động lên kết quả cuối, không chỉ bằng recall.

### FM09. Bước refinement loại bỏ interface cần thiết
1. **Phương pháp:** FeatLens (P12), bước refinement bằng personalized PageRank.
2. **Đầu vào:** task Boto `Table._put_item` trong DevEval.
3. **Cơ chế:** mở rộng graph từ feature hạt giống, chấm điểm, giữ Top-K.
4. **Sai ở đâu:** interface ghi DynamoDB có trong hạt giống nhưng bị loại (giữ 15/42 node); code sinh ra dùng `self.name` không tồn tại và fail, trong khi BM25 và UniXcoder pass (Sec. 4.5).
5. **Tác giả ghi nhận:** có, kèm danh sách trường hợp khó (runtime binding, quy ước framework, cấu hình ngoài, interface mức thấp ít liên quan tới feature).
6. **Bằng chứng:** một ví dụ định tính, chưa có tần suất.
7. **Tái hiện:** thấp (không có code).
8–9. **Chưa xử lý:** chọn K theo task; tác giả cố định K = 15, không tune trên tập giữ lại.

### FM10. Lỗi handoff và câu trả lời sai mà vẫn tự tin
- **Phương pháp:** Deep Agents (orchestrator + sub-agent), P15.
- **Đầu vào:** câu hỏi SWE-QA, repo Python.
- **Sai ở đâu:** 414 lỗi handoff = 41.8% lỗi của Deep; **91% vẫn cho câu trả lời trôi chảy, tự tin** (Sec. 6.4). Deep không trả lời ở 24.2% lỗi.
- **Ý nghĩa:** người dùng hoặc judge khó phát hiện lỗi chỉ từ văn bản câu trả lời. Liên quan HF03, HF05.
- **Tái hiện:** chưa xác nhận trace được phát hành.

### FM11. Agent làm hại model dùng tool kém
1. **Phương pháp:** Llama-3.3-70B-Instruct với agent trong SWE-QA-Pro (P07).
2. **Sai ở đâu:** điểm tổng giảm từ 24.32 (direct) xuống 23.73 (agent), trong khi model mạnh tăng 10–14 điểm (Table 2). Tác giả ghi nhận việc dùng tool yếu là giới hạn của Llama-3.3-70B và GPT-4o.
3. **Ý nghĩa:** lợi ích của exploration phụ thuộc năng lực dùng tool của model. Quan trọng nếu nhóm chỉ dùng được model nhỏ hoặc mở.
4. **Tái hiện:** trung bình (cần sandbox của SWE-QA-Pro).
5. **Chưa xử lý:** chưa rõ ngưỡng năng lực nào thì agent bắt đầu có lợi.

### FM12. Trả lời từ trí nhớ thay vì phân tích repository
- **Phương pháp:** Claude 3.5 Sonnet, GPT-4o, với và không có RAG (P09).
- **Sai ở đâu:** điểm giảm với câu hỏi sau knowledge cutoff (Claude 6.59→5.44, GPT-4o 6.97→5.97); khi bị yêu cầu bỏ qua kiến thức sẵn có, hệ thống thấp hơn baseline không retrieval; một số câu trả lời gần như chép accepted answer trên Stack Overflow.
- **Tác giả ghi nhận:** có; thừa nhận yếu tố gây nhiễu là ngày đặt câu hỏi.
- **Đã có hướng xử lý:** SWE-QA-Pro (P07) lọc câu trả lời được mà không cần repo; RepoProbe (P06) chỉ dùng repo tạo từ 2024.
- **Chưa xử lý:** không có số đếm hệ thống của các trường hợp chép nguyên văn.

### FM13. Hiểu sai câu hỏi, giải thích hời hợt, sửa code thay vì trả lời
1. **Phương pháp:** 20 model dưới scaffold Claude Code (P06).
2. **Đầu vào:** câu hỏi từ GitHub Discussions về kiến trúc, nghiệp vụ, chi tiết hiện thực.
3. **Sai ở đâu:** với câu dưới 60%: Misinterpretation 32.7%, Shallow Explanation 28.2%, Context Miss 18.9%, Edit Bias 15.8% (sửa code thay vì trả lời), Hallucination 3.7% (Table 7, trung bình 3 model).
4. **Tác giả ghi nhận:** có; tự kiểm tra thủ công các ca Edit Bias.
5. **Hạn chế của bằng chứng:** phân loại bằng Gemini 3 Flash, danh mục do tác giả định nghĩa; không có đồng thuận người.
6. **Tái hiện:** trung bình (Docker + API cho agent và judge).
7. **Chưa xử lý:** chưa có phương pháp nhắm vào Misinterpretation hay Shallow Explanation.

### FM14. QA định vị sai vì nhầm khớp ngữ nghĩa với khớp chính xác
1. **Phương pháp:** DeepRepoQA (P20).
2. **Sai ở đâu:** phụ lục E liệt kê F1 vị trí sai (khớp ngữ nghĩa bị xem như khớp chính xác, "no verification step"), F2 mọi nhánh MCTS dùng chung một retrieval ban đầu sai, F3 chỉ tìm theo keyword không có fallback cấu trúc, F4 câu hỏi thiết kế mở bị phạt vì chỉ có một đáp án tham chiếu.
3. **Tác giả ghi nhận:** có; nhưng không nêu cỡ mẫu.
4. **Tái hiện:** trung bình (code Apache-2.0 + Zenodo).
5. **Chưa xử lý:** bước kiểm chứng evidence. Đây là điểm nối trực tiếp sang G3.

### FM15 & FM16. Bỏ sót tài liệu đi kèm, file mới; bịa đường dẫn
- **Phương pháp:** Agentless, CoSIL, LocAgent, RRL, agent REPL, Codex CLI (P17).
- **Sai ở đâu:** Ansible, recall tài liệu: Agentless/CoSIL/RRL/LocAgent 0%, coordinator 29% (so với code 71%), Codex 23%. File nguồn mới: tốt nhất 30% đúng đường dẫn; các localizer dựa trên ranking không thể đề xuất file mới. LLM không truy cập repo bịa 36% đường dẫn (Haiku).
- **Tác giả ghi nhận:** có, gọi documentation co-evolution là "latent dependency".
- **Chưa xử lý:** chỉ 3 repo Python, 105 issue. Chưa có phương pháp đề xuất cho phần tài liệu hay file mới.

### FM17. Chỉ dặn quy trình mà không cho thông tin test làm tăng regression
- **Phương pháp:** prompt TDD trên Qwen3-Coder 30B (P22).
- **Sai ở đâu:** test regression rate 6.08% → 9.94%; ví dụ django-13089 từ 4/352 lên 352/352 test hỏng (Table 5). Khi có bản đồ code–test: 1.82%.
- **Chưa xử lý:** 100 instance, không kiểm định thống kê, một model; phase 2 không thấy khác biệt.

### FM18. Context stale gây lời gọi lỗi thời
- **Phương pháp:** Qwen2.5-Coder-7B, gpt-4.1-mini với retrieval oracle (P13).
- **Đầu vào:** prompt hoàn thành lời gọi wrapper + snippet helper ở commit cha (stale) hoặc con (current).
- **Sai ở đâu:** stale-only: 15/17 và 13/17 output khớp chữ ký cũ; 22/28 lần là bỏ tham số mới.
- **Tác giả ghi nhận:** có; tự nêu giới hạn n = 17 và chỉ có thay đổi chữ ký.
- **Tái hiện:** cao về chi phí; artifact chưa công khai nhưng quy trình được mô tả đủ để tự xây lại.
- **Chưa xử lý:** rename, move, xóa, thay đổi ngữ nghĩa; task khác completion; retriever thật (không phải oracle).

### FM19. Context trộn revision trong công cụ
- **Phương pháp:** CodeGraph 1.5.0, codebase-memory-mcp 0.9.0 (P24).
- **Sai ở đâu:** sau một lần rename, cả hai trả context trộn ở 30/30 lần thử trong cửa sổ refresh (một tool đang tự refresh, một tool trước khi reindex thủ công).
- **Giới hạn:** chỉ cho thấy lỗi **có thể xảy ra**, chưa đo tần suất trong thực tế hay ảnh hưởng tới câu trả lời của agent. Tác giả tự thiết kế harness.

### FM20. Kiến trúc tài liệu hóa khác kiến trúc thực tế
- **Đối tượng:** AGENTS.md, CLAUDE.md, Copilot instructions trong 3,346 project (P25).
- **Sai ở đâu:** 29% dependency rule có import vi phạm; phần lớn vi phạm ngay từ lúc viết vì mô tả kiến trúc mục tiêu. 2.6% path claim bị stale, 39% trong số đó chưa được sửa.
- **Chưa xử lý:** agent có bị dẫn sai bởi các claim này không: chưa đo.

### FM21. Index nén mất identifier nguyên văn
- **Phương pháp:** AOCI (P14), index mức file do LLM tóm tắt.
- **Sai ở đâu:** với câu hỏi What ở project P3, đưa raw code hơn AOCI 10.52 điểm F1, vì bản tóm tắt mất danh sách identifier nguyên văn (Finding B).
- **Tác giả ghi nhận:** có. **Hạn chế của bằng chứng:** tác giả có quan hệ thương mại với AOCI.
- **Liên hệ:** cùng hiện tượng với FM22: nén hoặc tóm tắt làm mất chi tiết nguyên văn mà task cần.

### FM22. Compressor sửa văn bản làm patch không apply được
- **Phương pháp:** LLMLingua-2, LongLLMLingua, LongCodeZip (đo trong P19).
- **Sai ở đâu:** tỉ lệ dòng nguyên văn giảm còn 17.5% với LLMLingua-2; tỉ lệ patch apply được 70.7% so với 98.0% của cách giữ nguyên file. Patch không apply được chiếm 28/48 issue mà phương pháp của tác giả giải được còn LLMLingua-2 thì không. Xóa 20% token mỗi dòng trong context của chính tác giả làm giảm 9.7 điểm (p < 0.001).
- **Tác giả ghi nhận:** có. **Tái hiện:** trung bình (baseline có implementation chính thức; chi phí API cao).

---

## Giả thuyết (Hypothesized), cần thí nghiệm

### HF01. Cập nhật index theo từng file để lại quan hệ stale
- **Suy từ:** AOCI (P14) sinh lại entry của file thay đổi, với chi phí "O(1) mỗi file"; trường R lưu quan hệ mức file. Nếu file B đổi tên một hàm mà file A gọi, entry của A không được sinh lại.
- **Cách kiểm tra:** tạo chuỗi commit có rename/move/xóa; so index cập nhật tăng dần với index dựng lại từ đầu; đếm quan hệ sai.
- **Lưu ý:** Aider (P03) cache tag theo mtime nhưng dựng lại graph và PageRank mỗi lần, nên giả thuyết này có thể không áp dụng cho Aider.

### HF02. Stale context làm hại cả QA và localization
- **Suy từ:** P13 chỉ đo completion. P15 nhận xét snapshot cố định có lợi cho indexing, nhưng không đo trường hợp index cũ.
- **Cách kiểm tra:** chạy semantic search trên SWE-QA với index dựng ở commit cũ hơn N commit, so với index hiện tại.

### HF03. Evidence được trích không hỗ trợ khẳng định
- **Suy từ:** DeepRepoQA (P20) bắt buộc có code span nhưng không kiểm tra span có hỗ trợ khẳng định không; RepoEviQA (P21) chỉ chấm bằng rubric; P15 cho thấy câu trả lời sai vẫn tự tin.
- **Cách kiểm tra:** lấy output của baseline có trích dẫn, tách khẳng định, kiểm tra (người + công cụ) xem span có tồn tại và có hỗ trợ không.
- **Literature check:** tìm "code QA citation verification" ngày 2026-12-11 không ra công trình riêng cho code; chỉ có công trình citation faithfulness tổng quát (ví dụ [2607.20527](https://arxiv.org/abs/2607.20527), chưa đọc). **Chưa đủ để kết luận là chưa ai làm.**

### HF04. Chọn retriever theo task vượt mọi retriever đơn lẻ
- **Suy từ:** P01 Table 6 (mỗi task một method thắng), P18 (BM25 cho completion, dense cho localization).
- **Ước lượng sơ bộ đã làm (2026-12-11, chỉ từ số liệu công bố, `[Suy luận]`):** lấy MRR của method tốt nhất ở từng task (P01 Table 6; edit2ripple dùng nomic-embed-code 0.2860, là method tốt nhất không provisional ở Table 25, thay cho pplx 0.2877 vì kết quả pplx là provisional), cộng có trọng số theo số mẫu (106/80/101/58):
  `(106×0.3225 + 80×0.3043 + 101×0.2742 + 58×0.2860) / 345 ≈ 0.298`, so với **0.2379** của Qwen3-4B (tốt nhất chung, Table 4). Tức là trần lý thuyết cao hơn khoảng 0.06 MRR (~25% tương đối). Các số MRR dùng ở đây đã được đối chiếu với văn bản HTML gốc của paper.
  Chênh lệch lớn nhất ở `trace2code`: RepoMap 0.2742 so với Qwen3-4B 0.0827 (Table 20).
- **Vì sao đây chỉ là cận trên lạc quan:** chọn method tốt nhất **trên chính tập test**; bộ chọn thật phải dự đoán task hoặc chiến lược từ input và sẽ sai một phần. Mỗi task cũng tập trung vào ít repo (ví dụ `trace2code` có 56/101 mẫu từ Gin), nên "khác biệt theo task" có thể thực ra là "khác biệt theo repo".
- **Bằng chứng phụ:** agent Codex trong P01 (Table 27) có any-gold 91% ở `trace2code` nhưng chỉ 26% ở `comment2context`. Độ khó cũng phụ thuộc task. Section 10 của P01: lọc ứng viên chỉ còn test "sharply improves code2test" nhưng "collapses trace2code to zero" (không có số), tức lọc theo task là con dao hai lưỡi.
- **Rủi ro:** P01 tự cảnh báo kết quả theo loại relevance bị trộn với thành phần task và repo.

### HF05. Judge LLM chấm cao câu trả lời trôi chảy nhưng sai
- **Suy từ:** 91% lỗi handoff vẫn trôi chảy (P15); P06 và P07 không báo cáo đồng thuận người–judge; P20 thấy Clarity kém tin cậy nhất.
- **Phản chứng đã có:** P15 (κ 0.74), P20 (r 0.972), P09 (κ 0.77–0.87) cho thấy judge **có thể** đồng thuận tốt với người. Giả thuyết này có thể sai.
