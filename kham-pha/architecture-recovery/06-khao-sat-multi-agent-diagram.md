# Khảo sát: multi-agent × sinh sơ đồ kiến trúc. Người khác đã làm gì, còn thiếu gì?

[← Tóm tắt domain](00-tom-tat.md) · Ngày khảo sát: 2026-12-23 · Trạng thái: `Exploring`, do agent tổng hợp

Viết theo khung trong trang training của giảng viên ("Training lúc bắt đầu đồ án / khóa luận"): với mỗi công trình nêu Problem, Approach và Limitation, so sánh các công trình để rút ra gap, rồi chỉ rõ đề tài kế thừa gì và khắc phục gì.

**Câu hỏi khảo sát:**
- Ai đã dùng **nhiều tác tử** (multi-agent) hoặc tác tử để sinh sơ đồ kiến trúc hay UML?
- Họ kiểm chứng tính đúng của **quan hệ (mũi tên)** bằng cách nào?
- Họ có chứng minh multi-agent tốt hơn single-agent hoặc gọi LLM trực tiếp không?

**Cách tìm:**
- 6 lượt tìm web (2026-12-23).
- Tra citation graph từ đợt C2 ([01](01-ma-tran-tai-lieu.md#bổ-sung-từ-tìm-kiếm-citation-graph-c2-2026-12-23)).
- Đọc full text hoặc HTML các bài chính. Mức đọc ghi ở cột cuối của bảng 1.

## 1. Bảng tổng: các công trình đã làm gì

Mức đọc: **F** = full text/HTML, **A** = abstract hoặc trang tóm tắt, **S** = chỉ snippet tìm kiếm.

### 1a. Input là code

| Công trình | Multi-agent? Vai trò | Kiểm chứng mũi tên | Ground truth / đánh giá | Multi vs single | Code | Đọc |
|---|---|---|---|---|---|---|
| **ArchView** (A01, ICSA 2026, arXiv [2603.21178](https://arxiv.org/abs/2603.21178)) | Có: Prompt Builder → View Generator → Image Renderer (vòng sửa lỗi compile) | **Chỉ kiểm cú pháp** (compile) | 340 repo, GT là **ảnh**. LLM-judge + độ tương đồng ảnh + 2 tác giả chấm 22 repo | ArchView hơn few-shot về Clarity (r = 0.37). Agent Claude Code kém nhất | [Zenodo](https://zenodo.org/records/18772573), đã tải, RQ1 **tái hiện được** ([pilot/01](pilot/01-archview.md)) | F |
| **Code2UML** (A02, arXiv 2605.24453) | Có: Planner, Analyzer, Diagram, Corrector, DependencyAnalyzer + IR tất định (Tree-sitter) | **Chỉ kiểm hai đầu mút có tồn tại**, không kiểm có phụ thuộc thật | Không có GT do người làm. 5 metric tự động | **Không so** với single-agent | [GitHub](https://github.com/alingabriel743/uml-study-data) | F |
| **ArchAgent** (A04, arXiv 2601.13007) | "Agent-based" nhưng mô tả như pipeline có static analysis | 30 kỹ sư chấm từng node/edge | 8 repo có sơ đồ công khai. F1 0.966 vs DeepWiki 0.860 | Không so | [GitHub](https://github.com/panrusheng/arch-eval-benchmark) | F |
| **Wirtén & Dahl** (luận văn Lund 2026) | Có: sinh + review, output draw.io | Không | Tác giả tự chấm bố cục | Không so. Tác giả kết luận chưa đủ tin cậy | — | A |
| **Qvarlander** (luận văn BTH, 02/2026, [PDF](https://bth.diva-portal.org/smash/get/diva2:2040623/FULLTEXT02.pdf)) | **Không**: 3 agent đơn (Codex CLI, Claude Code, Amazon Q) + self-reflection | Người phân loại thủ công: Missing / Mistake / Hallucination | GT C4 container **dựng thủ công** cho 2 hệ (Cassandra, ZooKeeper), n = 3 lượt | Giữa các agent không khác biệt có ý nghĩa. Self-reflection giảm hallucination. Lỗi chính là **sai mức trừu tượng** | Prompt + GT trong phụ lục | F |
| **AgenticAKM** (arXiv 2602.04445) | Có: Extraction / Retrieval / Generation / Validation | Validation bằng LLM | User study 29 repo. Output là ADR, không phải sơ đồ | — | — | A |

### 1b. Input là yêu cầu hoặc văn bản

| Công trình | Multi-agent? Vai trò | Kiểm chứng mũi tên | Ground truth / đánh giá | Multi vs single | Code | Đọc |
|---|---|---|---|---|---|---|
| **R2ABench** (A20, arXiv 2604.06683) | Benchmark. So MetaGPT (SRSAnalyst→Architect→Reviewer→Refiner), OpenHands, Mini-SWE với gọi trực tiếp | So với sơ đồ tham chiếu; **ghép node bằng LLM** (GPT-5.4-mini) | 68 dự án. SRS của 51 dự án GitHub **do GPT-5.4 sinh**. Edge F1 ≤ 0.176 | **Lợi ích không đều**: OpenHands giúp Sonnet đúng cú pháp nhưng làm model mở tụt. Direct GPT-5 dẫn đầu L2 | figshare (**bị chặn**, mục 3) | F (một phần) |
| **C4 collaborative agents** (HICSS-59 2026, arXiv [2510.22787](https://arxiv.org/abs/2510.22787)) | Có: nhiều persona (PO, BA, Architect, DevOps, Security...) + Writer, YAML, PlantUML | Kiểm tất định cú pháp, nhất quán giữa các tầng C4, đặt tên | **Không có GT.** 5 bài toán; LLM-judge chưa hiệu chỉnh với người | **Single-agent hơn multi-agent** về semantic consistency ở cả 4 model; multi tốn ~500K token so với ~40K | Không | F |
| **MAAD** (arXiv [2606.01385](https://arxiv.org/abs/2606.01385), ghi TOSEM) | Có: Analyst, Modeler, Designer, Evaluator + RAG + bộ nhớ phân tầng | Evaluator là LLM với checklist | **Không có GT.** 10 SRS; so với MetaGPT | So với MetaGPT, không so với single-agent | Không thấy URL | F (một phần) |
| **NOMAD** (A23, arXiv [2511.22409](https://arxiv.org/abs/2511.22409)) | Có: 4 agent sinh + 1 agent kiểm (tùy chọn) | Agent kiểm là LLM, đối chiếu với yêu cầu | Taxonomy lỗi UML: cấu trúc / quan hệ / ngữ nghĩa | Có đo tác dụng của Validator | — | S |
| **Grabowski** (e-Informatica 20(1) 2026, [trang bài](https://www.e-informatyka.pl/einformatica/volumes/volume-2026/issue-1/article-9/)) | Có: meta-selector, structural generator, **deterministic validator**, refinement | Có validator tất định; chưa rõ có kiểm mũi tên không | Chưa đọc được phần đánh giá | Abstract nói hơn LLM đơn khối | Zenodo (chưa kiểm) | A |
| **RADIANT** (arXiv 2607.16708) | Có, kèm kiểm chứng hình thức | Trace mức phần tử | Hệ safety-critical | — | — | A |

### 1c. Lân cận: đánh giá và kiểm chứng

| Công trình | Nội dung liên quan | Đọc |
|---|---|---|
| **Architecture as Capability Equalizer** (arXiv [2608.21747](https://arxiv.org/abs/2608.21747)) | Ngược chiều (spec → code). Kiểm import tĩnh và LLM-judge **bổ sung cho nhau**: có trường hợp bộ kiểm tĩnh thấy 0 vi phạm nhưng judge chấm ≤ 5. n = 3 mỗi ô. [Code](https://github.com/arquicanedo/architecture-as-equalizer) | F |
| **ArchBench** (ICSA 2026 showcase, arXiv [2603.17833](https://arxiv.org/abs/2603.17833)) | Nền tảng leaderboard cho 5 task kiến trúc. Traceability dùng 5 dự án ArDoCo. **Chưa có số liệu.** Không có task "code → sơ đồ" | F |
| **MAS-ProVe** (arXiv [2602.03053](https://arxiv.org/abs/2602.03053)) | Kiểm chứng theo quá trình trong hệ multi-agent chỉ giúp ổn định khi bài toán vốn đã giải được | S |
| **Agent's Map** (A25), **ADR violations** (A26) | Conformance: đối chiếu tài liệu với code. Không sinh sơ đồ | xem [01](01-ma-tran-tai-lieu.md) |

### 1d. Ngoài domain: single-agent hay multi-agent? (thêm 2026-12-23)

Bối cảnh: người dùng chỉ ra bài [The Decoder (25/10/2026)](https://the-decoder.com/anthropic-says-one-ai-agent-beats-many-subagents-now-that-models-can-handle-complexity-alone/), đưa tin Anthropic khuyên gộp subagent vào một vòng agent.

| Nguồn | Kết luận chính | Khi nào multi-agent vẫn có ích | Đọc |
|---|---|---|---|
| **Anthropic, "When to fold subagents into your main agent loop"** ([bài gốc](https://claude.com/resources/articles/building-agents-when-to-fold-subagents-into-your-main-agent-loop), 22/10/2026; [kit](https://github.com/anthropics/single-agent-loop-kit)) | Model mới tự xử lý kế hoạch phức tạp trong một vòng lặp; một khách hàng chạy nhanh hơn ~2 lần. **Không có bảng benchmark**, chủ yếu là kinh nghiệm triển khai | *"effective at verification, parallel work, and modular permissioning"*; *"black-box verification"*; khi context bị phình làm giảm chất lượng; khi cần chạy song song với context mới | F |
| **Anthropic, multi-agent research system** ([bài](https://www.anthropic.com/engineering/built-multi-agent-research-system), 06/2025) | Multi-agent hơn single-agent 90.2% trên eval nghiên cứu nội bộ, nhưng tốn ~15× token so với chat. Riêng số token đã giải thích 80% phương sai | Việc dàn rộng, song song, giá trị cao đủ bù chi phí | F |
| **What Do Additional Agents Buy?** (arXiv [2612.28759](https://arxiv.org/abs/2612.28759), 12/2026) | Cùng test-time compute: *"SAS match or beat every MAS"*, rẻ hơn tới 3 lần | Chỉ với model cũ hoặc yếu (Sonnet 4.6, Qwen3-235B) | A |
| **Towards a Science of Scaling Agent Systems** (arXiv [2512.08296](https://arxiv.org/abs/2512.08296)) | 260 cấu hình, chuẩn hóa tool/prompt/compute. Lợi ích của việc phối hợp giảm dần khi baseline đơn đã mạnh; dao động từ +80.8% (tài chính, chia nhỏ được) đến −70.0% (lập kế hoạch tuần tự). Task dùng nhiều tool chịu thêm overhead | Task chia nhỏ được. Kiến trúc **có verification tập trung** ít lan truyền lỗi hơn | A |
| **Single-agent vs MAS, multi-hop, cùng ngân sách token** (arXiv [2604.02460](https://arxiv.org/abs/2604.02460)) | Cùng ngân sách token suy luận, SAS ngang hoặc hơn MAS. Cảnh báo: cách kiểm soát ngân sách qua API có thể thổi phồng lợi ích của MAS | Khi context của agent đơn bị suy giảm, hoặc tốn nhiều compute hơn | A |
| **MAST: Why Do Multi-Agent LLM Systems Fail?** (arXiv [2503.13657](https://arxiv.org/abs/2503.13657)) | 1642 trace từ 7 framework; 14 kiểu lỗi. Lợi ích của MAS thường nhỏ so với single-agent hoặc best-of-N. Nhóm lỗi "task verification": không kiểm hoặc kiểm thiếu 8.2%, kiểm sai 9.1% | Có verifier không phải là thuốc tiên | F (một phần) |
| **Cognition, "Don't Build Multi-Agents"** ([blog](https://cognition.com/blog/dont-build-multi-agents), 06/2025) | Ý kiến, không có thí nghiệm: nhiều agent cộng tác dễ tạo hệ thống mong manh; mặc định nên dùng agent đơn tuyến tính | — | F |

**Ý nghĩa cho đề tài:**
1. Trên model mạnh và với cùng compute, giả thuyết "multi-agent tốt hơn single-agent" **dễ sai**. Điều này khớp với pilot của nhóm (B1/B2 đã gần trần trên dự án nhỏ) và với gap G-a.
2. Lý do được nhiều nguồn công nhận để tách agent là **kiểm chứng độc lập (black-box verification)**, cô lập context khi repo lớn, và chạy song song. Nhưng MAST cho thấy verifier bằng LLM vẫn kiểm thiếu hoặc kiểm sai.
3. So sánh multi với single **bắt buộc phải cân cùng ngân sách token**, và mỗi cấu hình phải chạy nhiều lần.

## 2. Còn thiếu gì (gap)

Mỗi gap nêu bằng chứng từ tài liệu và từ pilot của nhóm. Loại gap đặt theo danh sách trong trang training.

| # | Còn thiếu | Bằng chứng từ tài liệu | Bằng chứng từ pilot của nhóm | Loại gap |
|---|---|---|---|---|
| G-a | **Chưa có so sánh có kiểm soát multi-agent / single-agent / gọi trực tiếp trên cùng GT khách quan, có tính chi phí.** Kết quả hiện có trái chiều | R2ABench: lợi ích không đều. C4 agents: single hơn multi, multi tốn gấp ~12 lần token. Code2UML, MAAD, ArchView: không so với single. BTH: các agent không khác nhau | B1 (gọi trực tiếp) đã gần trần trên dự án nhỏ ([03](pilot/03-phat-hien-lech.md), [04](pilot/04-gt-kiem-chung.md)) | "chưa so sánh các phương pháp" |
| G-b | **Bước kiểm trong các hệ multi-agent chỉ là LLM hoặc chỉ kiểm cú pháp.** Không ai kiểm tất định *nội dung* evidence của từng mũi tên trên code | ArchView: compile. NOMAD, MAAD, AgenticAKM: LLM. C4: regex, tên. Code2UML: chỉ kiểm đầu mút | 328 trích dẫn đều đúng vị trí nhưng 6.7% sai chủ thể ([04](pilot/04-gt-kiem-chung.md)) | "cách tiếp cận hiện tại chưa tốt" |
| G-c | **Thiếu GT mũi tên khách quan, có bằng chứng trong code** | ArchView: ảnh. BTH: tự dựng 2 hệ. C4, MAAD: không có. R2ABench: ghép bằng LLM. ArchAgent: người chấm | PCM lệch code ở cả 5 dự án ArDoCo; so với GT có kiểm chứng, PCM đạt R 0.14–0.62 ([04](pilot/04-gt-kiem-chung.md)) | "limitation tác giả đã chỉ ra" |
| G-d | **Chưa ai kết hợp đặc tả NL với code để kiểm quy tắc ở mức quan hệ khi sinh sơ đồ.** Các công trình chọn một trong hai: hoặc từ code, hoặc từ yêu cầu | Bảng 1a và 1b tách rời. A25/A26 có kiểm conformance nhưng không sinh sơ đồ | JabRef: code vi phạm 6/9 quy tắc của SAD; LLM bắt 5/6 ([05](pilot/05-jabref-kiem-mu.md)) | "dữ liệu chưa được khai thác" |
| G-e | **Độ dao động giữa các lượt chạy hầu như không được báo cáo** | BTH có đo hệ số biến thiên với n = 3; các bài khác không đo | Recall B2 dao động 0.57↔0.71 (TeaStore), 0.70↔0.90 (TEAMMATES) | "limitation tác giả đã chỉ ra" |
| G-f | **Mức trừu tượng** là nguồn lỗi chính | BTH, ArchView | — | Không khuyến nghị: không đánh giá khách quan được nếu thiếu chuyên gia (D9, G4 đã loại) |

Các gap này **không** chứng minh rằng làm multi-agent sẽ tốt hơn. Chúng chỉ cho thấy câu hỏi "multi-agent có kiểm chứng thì có hơn không" chưa được trả lời bằng thước đo khách quan.

## 3. Audit artifact: R2ABench và ArchView (2026-12-23)

**R2ABench: không tải được.** Cả hai link figshare (`01f0a5fb...` ở v3, `3ef18895...` ở v1) đều trả về 403 hoặc trang chống bot. Paper nói script nằm trong "project repository" nhưng không ghi URL. Từ việc đọc paper, có hai điểm cần lưu ý khi tham chiếu số liệu của họ:
1. Edge F1 ở L1 phụ thuộc vào bước ghép node bằng LLM, nên L1 không hoàn toàn tất định.
2. SRS của 51/68 dự án do LLM sinh rồi người duyệt (Fleiss κ = 0.76).

Muốn audit tiếp thì cần tải figshare bằng trình duyệt tay, hoặc email tác giả.

**ArchView: thống kê RQ1 tái hiện được.** Trước đây mình ghi "không khớp" vì đem so với một file CSV đi kèm gói. Đối chiếu với paper (HTML v1) thì script chạy lại cho đúng các số trong paper: Friedman Q = 196.44 / 49.37 / 17.98, r = 0.829 / 0.370 / 0.596 / 0.571 / −0.421. File CSV đi kèm là một phân tích khác (dùng Cliff's δ, so với đối thủ khác), không thấy trong paper. Chi tiết ở [pilot/01-archview](pilot/01-archview.md).

## 4. Kế thừa gì, khắc phục gì (đối chiếu với đề tài đã đăng ký)

| Kế thừa | Từ đâu |
|---|---|
| Kiến trúc agent nhiều vai trò; dùng IR tất định để vượt giới hạn context | Code2UML, ArchView, ArchAgent |
| Taxonomy lỗi Missing / Mistake / Hallucination | BTH, NOMAD |
| Đánh giá nhiều tầng (cú pháp → cấu trúc → ngữ nghĩa) | R2ABench |
| Benchmark có sơ đồ tham chiếu và đặc tả NL | ArDoCo (5 dự án), microSecEnD |

| Khắc phục (ứng viên) | Ứng với gap |
|---|---|
| Kiểm chứng tất định *nội dung* evidence của từng mũi tên, thay cho LLM tự kiểm | G-b |
| GT mũi tên có bằng chứng trong code (verified-merge) | G-c |
| So sánh có kiểm soát gọi trực tiếp / single / multi, có tính token và độ dao động | G-a, G-e |
| Kiểm quy tắc từ đặc tả NL trên code ở mức quan hệ | G-d |

Chọn khắc phục gì là quyết định của nhóm.

## Giới hạn của khảo sát

- 6 lượt tìm web và một vòng citation graph.
- Bài từ tháng 11–12/2026 có thể chưa được index.
- Một số bài chỉ đọc abstract hoặc snippet (cột "Đọc").
- Nhiều nguồn là preprint hoặc luận văn, chưa qua bình duyệt.
