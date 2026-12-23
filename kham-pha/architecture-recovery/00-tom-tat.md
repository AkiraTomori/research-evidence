# Architecture Recovery & sinh sơ đồ kiến trúc: mục lục và tóm tắt WP01

[← Trang chính](../../RESEARCH_CONTEXT.md)

| | |
|---|---|
| Work package | **WP01: Literature Review** (theo research brief của nhóm, 2026-12-23) |
| Ngày khảo sát | 2026-12-23 |
| Người thực hiện | Agent (Claude) |
| Phạm vi bằng chứng | Phần "Năm phát hiện" dựa trên paper, README, trang dự án (WP01). Kết quả chạy thật nằm ở WP02, WP03, pilot (xem bảng tiến độ). Hiện trạng chung của đề tài: [TOM-TAT-NHANH](../../TOM-TAT-NHANH.md) |
| Đề tài | Đã đăng ký 2026-11-05. Trọng tâm bên trong chưa chốt ([06](../../06-huong-nghien-cuu.md)). Phạm vi baseline theo đề tài: [05](wp01/05-pham-vi-baseline-theo-de-tai.md) |
| Quan hệ với khảo sát trước | Là bước đào sâu nhánh **F. Architecture & Evolution** của [khảo sát Repository Understanding](../../luu-tru/repository-understanding/00-tom-tat.md) (2026-12-11). Các paper P25, P26, P27 ở đó được dùng lại. |

## Đọc theo thứ tự nào?

| File | Nội dung | Đọc khi |
|---|---|---|
| 00-tom-tat.md | File này: mục lục, tiến độ, tóm tắt WP01 | Đọc đầu tiên |
| [01-ma-tran-tai-lieu.md](wp01/01-ma-tran-tai-lieu.md) | Ma trận 34 công trình (A27–A34 thêm đợt C2b): bài toán, input/output, cách đánh giá, artifact, mức độ đã xác minh | Cần tra cứu một paper cụ thể |
| [02-so-sanh-phuong-phap.md](wp01/02-so-sanh-phuong-phap.md) | So sánh các phương pháp theo 8 tiêu chí (evidence, verification, ground truth, multi-agent...) | Muốn biết "ai đã làm gì" |
| [03-phan-tich-gap-so-bo.md](wp01/03-phan-tich-gap-so-bo.md) | Quan sát có bằng chứng, các gap **ứng viên** và rủi ro trùng lặp | Thảo luận hướng đi |
| [04-cau-hoi-mo-va-ke-hoach-wp02.md](wp01/04-cau-hoi-mo-va-ke-hoach-wp02.md) | Câu hỏi chưa giải quyết, kế hoạch WP02, việc cần người dùng xác nhận | Lên kế hoạch tuần tới |
| [wp02/00-bao-cao-wp02.md](wp02/00-bao-cao-wp02.md) | **WP02 (2026-12-23):** audit 12 artifact, tái lập Code2DFD, kiểm tra ground truth microSecEnD, phát hiện trùng lặp với Code2UML | Sau khi đọc file này |
| [05-pham-vi-baseline-theo-de-tai.md](wp01/05-pham-vi-baseline-theo-de-tai.md) | Đề tài đã đăng ký, chọn dataset/baseline thu hẹp, các loại điểm gãy BP1–BP7 | Trước khi chạy baseline |
| [pilot/00-ket-qua-pilot.md](pilot/00-ket-qua-pilot.md) | Chạy thử B1 (LLM trực tiếp) và B2 (tác tử đơn) trên 3 app microSecEnD | Xem điểm gãy đầu tiên |
| [pilot/01-archview.md](pilot/01-archview.md) | Tải ArchView, chạy lại thống kê RQ1 | Khi cân nhắc dùng ArchView |
| [pilot/02-ardoco.md](pilot/02-ardoco.md) | B1/B2 trên MediaStore, TeaStore (code ± SAD): **PCM lệch code ở mức quan hệ** (cả 4 dự án ArDoCo) | Đọc trước khi bàn gap G3 |
| [pilot/03-phat-hien-lech.md](pilot/03-phat-hien-lech.md) | Cho LLM phát hiện lệch PCM↔code: **làm tốt**; điểm yếu nằm ở đáp án và kiểm chứng evidence | Đọc trước khi chốt gap |
| [pilot/04-gt-kiem-chung.md](pilot/04-gt-kiem-chung.md) | GT quan hệ deterministic (MediaStore, TeaStore, TEAMMATES) + kiểm nội dung evidence: PCM R 0.14–0.73; ~7% trích dẫn LLM sai chủ thể | Khi bàn cách đánh giá |
| [pilot/05-jabref-kiem-mu.md](pilot/05-jabref-kiem-mu.md) | Kiểm mù trên JabRef (chốt cấu hình trước): code vi phạm 6/9 quy tắc của SAD; LLM bắt 5/6, sót 1; bộ kiểm không cần chỉnh | Khi bàn phần "đặc tả NL" |
| [pilot/06-artifact-subscription.md](pilot/06-artifact-subscription.md) | CIAO, ArchView, Code2UML chạy bằng subscription; kiểm lại audit Code2UML (63% "not_found" có dùng trong code); R2ABench: đổi judge làm Edge F1 đổi tới 3 lần; SARIF không trùng kết quả công bố; Code of Theseus (Arcan + LLM) sai wiring MediaStore | Khi bàn baseline và novelty của G-b, G-c |
| [wp03/01-sua-bo-kiem-va-bbb.md](wp03/01-sua-bo-kiem-va-bbb.md) | Sửa lỗi bộ kiểm (2 cạnh sai, không phải 1), mở rộng Scala/Groovy, GT BigBlueButton (10 verified; gold standard ArDoCo thiếu) | Khi dùng GT BBB |
| [wp03/02-js-bbb-va-lam-sach-microsecend.md](wp03/02-js-bbb-va-lam-sach-microsecend.md) | Kiểm JS của BBB (12 verified); làm sạch microSecEnD và đổi chiều theo quy ước: 42% cặp đảo chiều, phần lớn "lỗi hướng" của pilot là do lệch quy ước; tập dev/test người dùng chốt | Khi dùng microSecEnD hoặc chọn tập đánh giá |
| [wp03/03-code2dfd-fn-va-tai-lap.md](wp03/03-code2dfd-fn-va-tai-lap.md) | Phân loại 102 cạnh Code2DFD bỏ sót (1/3 có bằng chứng ở repo config riêng); tái lập đúng Table 4 của paper (314/27/61 so với 314/27/62) sau khi tìm ra 3 nguồn trôi | Khi dùng Code2DFD làm baseline hoặc bàn về bằng chứng ngoài repo |
| [wp03/00-data-cards.md](wp03/00-data-cards.md) | Data card 14 dự án (commit, license, kích thước, đặc tả, GT) và kích thước so với context: TEAMMATES, JabRef, BBB vượt 1M token (ước lượng) | Khi chọn dataset |
| [proto-huong3/README.md](proto-huong3/README.md) | Prototype hướng 3 trên tập dev (tự chấm, n=1): bộ kiểm làm trọng tài sửa được bằng chứng sai, không bù được cạnh thiếu; hướng dẫn gán nhãn mù | Khi bàn trọng tâm đề tài |
| [spring-verifier/README.md](spring-verifier/README.md) | Bộ kiểm Spring Cloud cho microSecEnD, đóng băng trước khi chạy 14 app: verified đáng tin (mẫu 15/15), no_evidence chưa đáng tin (5/10 bỏ sót); thấy 25/33 cạnh C1 Code2DFD bỏ sót | Khi dùng microSecEnD làm tập đánh giá |
| [pilot/07-g-r2a-kiem-mu.md](pilot/07-g-r2a-kiem-mu.md) | Kiểm mù bộ kiểm trên 6 repo G-R2A + đo sơ đồ tham chiếu với code: chỉ 13/33 cạnh kiểm được khớp chiều (sau sửa lỗi); bộ kiểm lộ 1 lỗi (gây 2 cạnh sai, đã sửa) | Khi chọn dataset (WP03) |
| [06-khao-sat-multi-agent-diagram.md](wp01/06-khao-sat-multi-agent-diagram.md) | Khảo sát multi-agent × sinh sơ đồ theo khung training: ai làm gì, kiểm chứng ra sao, gap G-a…G-f; audit R2ABench, ArchView | Viết chương khảo sát / chọn hướng |
| [pilot/ngoai-dokovic-c3/README.md](pilot/ngoai-dokovic-c3/README.md) | Chấm độ đúng 540 sơ đồ C3 công khai của luận văn Dokovic: chỉ code P 0.705 / R 0.205; chỉ Spoon 0.929 / 0.703 | Khi bàn LLM sai ở mức class |
| [pilot/runs-dev-large/apollo/README.md](pilot/runs-dev-large/apollo/README.md) | Repo lớn apollo: đáp án từ sơ đồ chủ repo (đã cũ so với code); CIAO nguyên bản trả tài liệu rỗng; CIAO đã chỉnh 6/6; B2 3/6 chấm chặt; CIAO mức class P 0.91 R 0.60 | Khi bàn repo lớn |
| [pilot/runs-dev-large/mall/README.md](pilot/runs-dev-large/mall/README.md) | Repo lớn mall: B2 12/12; CIAO nguyên bản rỗng; CIAO đã chỉnh 9/9, thiếu quan hệ chỉ khai báo trong cấu hình | Khi bàn repo lớn |

## Tiến độ theo research brief (Master Prompt), cập nhật 2026-12-23

| WP / Gate | Trạng thái | Đã làm | Còn thiếu |
|---|---|---|---|
| WP01 Literature Review → **Gate 1** | ✅ **GO** (người dùng xác nhận 2026-12-23) | Ma trận 34 công trình, so sánh 8 tiêu chí, gap G1–G4 (G4 `On Hold`) | Toàn văn A27 (El Outmani, closed access) |
| WP02 Existing System Audit → **Gate 2** | ✅ **GO** (người dùng xác nhận 2026-12-23) | Audit 12 artifact; tái lập một phần Code2DFD (Docker, 2 phiên bản); xác nhận Code2UML đã có kiểm chứng quan hệ class diagram nên G1 thu hẹp thành G1a/G1b | Đã gỡ chặn 2026-12-23: R2ABench (người dùng tải tay, thống kê tái lập được), CIAO, Code2UML, pipeline sinh ArchView (chạy bằng subscription), SARIF (Docker), ArchView RQ1 tái hiện được ([pilot/06](pilot/06-artifact-subscription.md)). Code of Theseus chạy được. Còn hoãn: TransArC (~50 GB). Ghi vào giới hạn: chưa có người thứ hai kiểm; số liệu CIAO/ArchView chạy bằng model khác paper; SARIF lệch kết quả công bố |
| WP03 Dataset Discovery & Audit | 🟡 **Conditional** (người dùng, 2026-12-23): xong, trừ việc người thứ hai duyệt GT/ánh xạ | Audit GT microSecEnD; PCM ArDoCo (5 dự án); ArchView: GT chỉ là ảnh. **2026-12-23:** chốt quy ước chiều quan hệ (A→B = A gọi/phụ thuộc B; DB chỉ X→DB); kiểm mù bộ kiểm + đo sơ đồ tham chiếu trên 6 repo G-R2A ([pilot/07](pilot/07-g-r2a-kiem-mu.md)) | *Đã làm:* đo token, data card ([wp03](wp03/00-data-cards.md)): TEAMMATES và JabRef có GT và vượt 1M token (ước lượng). *Đã làm:* sửa lỗi default package, mở rộng Scala/Groovy, GT BigBlueButton ([wp03/01](wp03/01-sua-bo-kiem-va-bbb.md)). *Đã làm:* kiểm JS của BBB (12 verified, B2 P 1.00); làm sạch microSecEnD, đổi chiều theo quy ước (162/385 cặp đảo; P có hướng của pilot B2 callista 0.48 → 0.88); người dùng chốt tập dev/test ([wp03/02](wp03/02-js-bbb-va-lam-sach-microsecend.md)). *Đã làm:* phiếu gán nhãn mù 48 cạnh MediaStore và hướng dẫn gán nhãn; bộ kiểm Spring Cloud cho microSecEnD, ghi commit repo config ([spring-verifier](spring-verifier/README.md)). Còn: người thứ hai kiểm GT và ánh xạ (hoãn) |
| WP04 Baseline Reproduction | 🟡 Một phần | Code2DFD tái lập một phần (Table 4 khớp 314/27/61 so với 314/27/62). B1, B2, CIAO, ArchView, Code of Theseus, Code2UML chạy bằng subscription trên MediaStore, TeaStore ([pilot/02](pilot/02-ardoco.md), [pilot/06](pilot/06-artifact-subscription.md)), 3 app microSecEnD ([pilot](pilot/00-ket-qua-pilot.md)), apollo và mall | Chưa chạy tập test; chưa đóng băng giao thức; gần như mọi lượt n = 1 |
| WP05 Failure Case Collection → **Gate 3** | 🟡 Đủ bằng chứng, chờ người dùng xác nhận Gate 3 | Chỗ gãy có số liệu: LLM mức class vẽ thiếu và vẽ thêm (Dokovic); CIAO nguyên bản rỗng ở 2/2 repo lớn; bằng chứng LLM sai thành phần 6.7%; agent đơn khám phá nông; quan hệ chỉ đúng khi bật cấu hình; đáp án công bố và sơ đồ chủ repo lệch code; vòng sửa của bộ kiểm không tìm được quan hệ thiếu; bộ kiểm recall thấp. Tổng hợp: [TOM-TAT-NHANH, mục 4](../../TOM-TAT-NHANH.md) | Người thứ hai kiểm các phát hiện |
| WP06–WP10 (root cause, giải pháp, giả thuyết, thiết kế đánh giá, đề cương) → Gate 4–7 | ⬜ Chưa làm | | Chờ chốt trọng tâm ([08](../../08-cau-hoi-mo-va-buoc-tiep.md)) |

Các quyết định của người dùng trong quá trình làm: không có chuyên gia đánh giá ([D9](../../01-boi-canh-va-uu-tien.md)); G4 `On Hold`; đề tài đã đăng ký; thu hẹp phạm vi, tìm điểm gãy thay vì tái lập 17 app; cho tải ArchView. Chi tiết theo thời gian ở [nhật ký quyết định](../../07-nhat-ky-quyet-dinh.md).

## Bài toán, nói ngắn gọn

Ý tưởng ban đầu của nhóm: một công cụ đọc **source code** và **tài liệu đặc tả bằng ngôn ngữ tự nhiên**, rút ra các thành phần kiến trúc và quan hệ giữa chúng, đối chiếu hai nguồn, **kiểm chứng từng phần tử bằng bằng chứng trong code**, rồi sinh sơ đồ kiến trúc và chỉ ra quan hệ không có căn cứ.

Khảo sát cho thấy ý tưởng này **chạm vào bốn dòng nghiên cứu đã có**:

| Dòng nghiên cứu | Đại diện | Mức độ trưởng thành |
|---|---|---|
| 1. Architecture recovery cổ điển (clustering file thành module) | SARIF (FSE 2023), SemRef (ICSE 2026), ARCADE, Lutellier et al. (TSE 2017) | Trưởng thành, có ground truth và metric chuẩn (MoJoFM, a2a) |
| 2. LLM sinh tài liệu/sơ đồ kiến trúc từ code | ArchView, CIAO, Code2UML, ArchAgent, Hatahet et al., Code of Theseus, CodeWiki | **Rất mới (2025–2026)**, phần lớn là preprint, đánh giá yếu |
| 3. Truy vết và phát hiện mâu thuẫn giữa tài liệu kiến trúc và code | ArDoCo, TransArC (ICSE 2024), ExArch (ICSA 2025), LiSSA (ICSE 2025) | Trưởng thành, có benchmark 5 dự án và gold standard |
| 4. Trích xuất kiến trúc bằng static analysis có truy vết dòng code | Code2DFD (JSS), dataset microSecEnD | Có dataset với **truy vết file/dòng cho từng phần tử**, nhưng chỉ Java/Spring |

Ngoài ra có hai nhánh lân cận: sinh sơ đồ từ **yêu cầu** (R2ABench, NOMAD, Text2UML) và **conformance checking** (Agent's Map vs Territory, LLM phát hiện vi phạm ADR).

## Năm phát hiện chính

Mỗi phát hiện có nguồn trong [01](wp01/01-ma-tran-tai-lieu.md) và phân tích trong [03](wp01/03-phan-tich-gap-so-bo.md).

1. **Chưa công trình LLM nào kiểm chứng từng quan hệ trong sơ đồ kiến trúc bằng bằng chứng code ngay trong vòng sinh.** Metric "Relationship Precision" của Code2UML chỉ kiểm hai đầu mút có tồn tại (Code2UML §3.7); gói replication của Code2UML có thêm bước kiểm quan hệ deterministic nhưng chạy sau và chỉ ở mức class (WP02). Bài gần nhất, El Outmani et al. (ICSA-C 2026, A27), đăng ký nghiên cứu tài liệu kiểu C4 có trace link về bằng chứng, nhưng mới là kế hoạch, chưa có kết quả. *Độ tin cậy: trung bình.*
2. **Quan hệ (edge) khó hơn thành phần (node) rất nhiều**, ở cả ba bối cảnh độc lập: R2ABench có Edge F1 không quá 0.1758 trong khi NodeCov đạt 0.67–0.85; trong ToCS, recall của cạnh `calls_api` tối đa 0.15; Code2DFD có recall 1.00 cho service nhưng 0.84 cho information flow.
3. **Cách đánh giá là điểm yếu chung** của dòng 2: CIAO chỉ hỏi cảm nhận của developer; ArchView, Code of Theseus, CodeWiki dùng LLM-as-judge; ArchAgent dùng kỹ sư chấm F1 so với tài liệu công khai. Không ai báo cáo tỉ lệ cạnh sai theo cách kiểm chứng được.
4. **"Đối chiếu tài liệu với code" không phải ý tưởng mới.** Nhóm KIT (ArDoCo → TransArC → ExArch → ArTEMiS) đã làm truy vết SAD↔model↔code với F1 khoảng 0.82–0.87 và phát hiện mâu thuẫn (thành phần có trong model mà tài liệu không nhắc, và ngược lại). Mọi đóng góp về "reconcile" phải so trực tiếp với dòng này.
5. **Multi-agent chưa cho thấy tốt hơn single-agent.** Gói replication của Code2UML: multi-agent precision quan hệ 0.35 so với 0.671 của single-agent, đắt hơn khoảng 18 lần. Bài C4 agents (arXiv 2510.22787): single tốt hơn multi, multi tốn khoảng 12 lần token. ArchView thắng Claude Code nhưng khác nhau ở nhiều yếu tố cùng lúc. Chi tiết: [06-khao-sat-multi-agent-diagram](wp01/06-khao-sat-multi-agent-diagram.md).

## Gate 1: **GO**

> Gate 1: *Existing research is understood and compared.*

**Lý do GO:** đã xác định bốn dòng nghiên cứu chính, đọc trực tiếp các paper trọng tâm (ArchView, CIAO, Code2UML, ArchAgent, TransArC/ExArch, Code2DFD, R2ABench, ToCS, Code of Theseus), có bảng so sánh theo tiêu chí và một số quan sát lặp lại qua nhiều nguồn độc lập.

**Điều kiện, phải xong trước hoặc trong WP02:**

| # | Điều kiện | Vì sao | Kết quả (2026-12-23) |
|---|---|---|---|
| C1 | Đối chiếu bảng gốc (PDF) cho các số liệu đang đánh dấu `[tóm tắt]` trong [01](wp01/01-ma-tran-tai-lieu.md) | Một phần số liệu được trích qua công cụ tóm tắt, chưa so với văn bản gốc | ✅ Đối chiếu 7 PDF. **2 chỗ sai đã sửa:** ArchView *có* kiểm định thống kê (chỉ phần người chấm thì không); TransArC + ArTEMiS không phải 0.88 (đúng: average F1 0.85; bộ ba với ExArch weighted 0.87). 1 chỗ chính xác hóa: Code2DFD flow 0.96/0.84 (validation) và 0.92/0.84 (17 app) |
| C2 | Chạy thêm một vòng tìm kiếm theo citation graph (ai trích ArchView, CIAO, Code2UML, TransArC) | Phát hiện 1 dựa trên một vòng tìm kiếm: "chưa thấy" không có nghĩa là "không có" | ✅ Chưa thấy công trình trùng. Gần nhất là một luận văn thạc sĩ Lund 2026 (multi-agent sinh + review sơ đồ từ code), nhưng không có evidence, không kiểm chứng cạnh, không baseline. Xem [01](wp01/01-ma-tran-tai-lieu.md#bổ-sung-từ-tìm-kiếm-citation-graph-c2-2026-12-23) |
| C3 | Xác nhận UMLBot và text2uml là gì | Hiện chỉ tìm được trang tài liệu dự án và một bản ghi Zenodo, không có paper | ✅ Cả hai là tool/dataset NL→UML, chưa có paper xuất bản, **ngoài phạm vi** |
| C4 | Đọc full text ArDoCo inconsistency detection (ICSA 2023) | Đây là đối thủ trực tiếp nhất của phần "phát hiện mâu thuẫn", nhưng mới biết qua tóm tắt | ✅ Chỉ mức phần tử (UME/MME), SAD↔SAM chứ không phải code; mức quan hệ là việc tương lai của tác giả. Rủi ro trùng lặp của G3 hạ từ Cao xuống Trung bình |

**Trạng thái Gate 1:** **GO**. Người dùng xác nhận 2026-12-23, sau khi C1–C4 xong.

Sau Gate 1, WP02 (audit artifact) và WP03 (dữ liệu) đã xong; xem bảng tiến độ.

## Giới hạn của đợt khảo sát này

- **Số liệu trích qua công cụ:** các paper dài được đọc qua công cụ fetch. Phần đầu (khoảng 40k ký tự) là văn bản gốc; phần sau là tóm tắt do model tạo. Số liệu từ phần sau được đánh dấu `[tóm tắt]`.
- Code2UML được đọc full text bằng cách trích văn bản từ PDF.
- Nhiều paper trọng tâm là **preprint 2026 chưa qua bình duyệt** (CIAO, Code2UML, ArchAgent, ToCS, R2ABench, Code of Theseus).
- **Khảo sát chưa đầy đủ đến 2026-12-23:** công cụ tìm kiếm có thể chưa index các bài mới nhất (tháng 11–12/2026).
- LLM chạy bằng subscription (`claude -p`, Sonnet); phần cứng chưa ghi nhận.
