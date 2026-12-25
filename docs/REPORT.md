# Báo cáo thực nghiệm: agent sinh và kiểm sơ đồ kiến trúc, failure case và cơ chế chặn

| | |
|---|---|
| Đề tài | Hệ thống đa tác tử có kiểm chứng bằng bằng chứng để sinh và đánh giá sơ đồ kiến trúc phần mềm từ mã nguồn và đặc tả ngôn ngữ tự nhiên |
| Mục tiêu thực nghiệm | Tìm chỗ các cách làm hiện có (LLM sinh trực tiếp, kiểm qua import, agent mạnh chạy một mình) cho sơ đồ sai; đo các cơ chế chặn; kiểm bản MVP trên dữ liệu mới |
| Agent dùng trong mọi thí nghiệm | Claude Code chạy không tương tác (`claude -p`), model Sonnet, chỉ được dùng Read, Grep, Glob |
| Thời gian | Baseline 2026-12-23; các thí nghiệm failure case và MVP 2026-12-24 |
| Tổng chi phí các thí nghiệm ngày 2026-12-24 | Khoảng $105.5 theo giá API (cộng các con số ở Mục 4), chạy bằng subscription Claude |

Tài liệu liên quan: [PROPOSAL.md](PROPOSAL.md) (bài toán, giải pháp, kết luận), [Architecture.md](Architecture.md) (kiến trúc hệ thống).

Đọc báo cáo này thế nào:

- TN00–TN12 là thí nghiệm tìm lỗi và đo cơ chế, chạy bằng script riêng cho từng câu hỏi. TN13, TN14 đo trên MVP `archcheck.py` (TN14 dùng sơ đồ DeepWiki); TN15 chấm lại output của TN14 bằng nhãn tay; TN16 là pilot phần đặc tả; TN17 đổi bước kiểm của MVP sang "agent phân loại bằng chứng, luật quyết định" và chạy lại trên dữ liệu của TN14–TN15; TN18 kiểm TN17 trên 3 repo mới với nhãn gán mù (tập test); TN19 đưa cùng cách làm lên mức service (không đạt); TN20 thăm dò mức component (module Maven) bằng script, không có luật chốt trước; TN21 kiểm mức component theo cách TN18 trên 4 repo mới (đạt). Ví dụ con số "83.58% → 97.20%" ở TN07 là của script thí nghiệm (quét trước dùng `build_gt`) trên sơ đồ cài lỗi 250 quan hệ; MVP chưa chạy trên các sơ đồ này.
- "Lần chạy sót âm thầm" (F1) nghĩa là một lần agent kiểm sơ đồ mà sót từ 3 quan hệ có thật trở lên, trong khi output vẫn trông bình thường và không báo lỗi. Ngưỡng 3 do nhóm tự đặt. Hai dạng: bỏ dở, và trả lời mà không đọc code (TN04).
- F1 được tìm ra trong bài toán do nhóm dựng (kiểm sơ đồ cài lỗi 250 mũi tên), chưa nối với nhu cầu người dùng đã ghi nhận. F5 (quan hệ bịa khi vẽ cho tài liệu) sát với phàn nàn của người dùng GitDiagram, DeepWiki hơn. Bảng đối chiếu nhu cầu và số liệu ở PROPOSAL Mục 1.5.
- Toàn bộ thí nghiệm làm trong hai ngày (2026-12-23 và 2026-12-24), mỗi cấu hình 1–10 lần, chỉ một model. Nhiều kết quả là một repo, vài quan hệ (ví dụ F3 có 6 cạnh ngầm định, F4 ngoài Java có 1 quan hệ).
- Kết quả không đạt được giữ nguyên trong báo cáo: TN19 (mức service) không đạt, F1 không đạt luật "cứu hết", hai cơ chế F3 không đạt trên tập test, F4 gợi ý điều kiện không cải thiện, lựa chọn `implicit` không đạt luật.

## Mục lục

1. Dữ liệu, nhãn và cách chấm
2. Bảng tóm tắt các thí nghiệm
3. Chi tiết từng thí nghiệm
   - TN00. Baseline và agent kiểm sơ đồ (2026-12-23)
   - TN01. Agent sinh sơ đồ class
   - TN02. Bằng chứng nằm ngoài repo
   - TN03. Cập nhật sơ đồ theo commit
   - TN04. F1, F2: chạy agent 20 lần trên sơ đồ lớn, và cơ chế chặn
   - TN05. F3, F4, F5: chạy mỗi cấu hình 5 lần
   - TN06. Cơ chế chặn F3, F4, F5 trên tập dev
   - TN07. Tập test cho cơ chế chặn F1, F2, F5
   - TN08. Kiểm chỉ qua import
   - TN09. Tập test F3
   - TN10. Đi sâu F2
   - TN11. Đi sâu F4
   - TN12. Đi sâu F3: quan hệ ngầm định qua gateway
   - TN13. MVP nhỏ và tập test của MVP
   - TN14. Chạy MVP trên sơ đồ DeepWiki
   - TN15. Gán nhãn tay 101 mũi tên DeepWiki
   - TN16. Pilot đặc tả ↔ code trên ArDoCo
   - TN17. Agent phân loại bằng chứng, luật quyết định
   - TN18. TN17 trên 3 repo mới (tập test mức class)
   - TN19. Chuỗi kiểm chứng ở mức service
   - TN20. Thăm dò mức component
   - TN21. Mức component theo cách TN18 (4 repo mới)
4. Chi phí
5. Giới hạn chung
6. Dữ liệu thô

## 1. Dữ liệu, nhãn và cách chấm

### 1.1. Repo và dữ liệu

| Dữ liệu | Dùng cho | Ghi chú |
|---|---|---|
| apollo, mall, JabRef, maven, spring-boot-admin | Sơ đồ mức class | Repo Java thật, mã nguồn mở |
| microSecEnD (17 app microservice Spring) | Sơ đồ mức service | Đáp án gốc có lỗi: 42% cặp phải đảo chiều theo quy ước "A gọi B", 57/397 trace trỏ file không tồn tại. Nhóm đã làm sạch còn 385 cặp |
| 20 repo Spring | Quét gateway (F3), quét điều kiện (F4) | |
| Sơ đồ C3 của luận văn Dokovic | Đo LLM sinh trực tiếp | 540 sơ đồ, 3 model, 3 dự án Java |

### 1.2. Nhãn (đáp án)

- Mức class: quan hệ giữa các class theo Spoon (công cụ phân tích code Java), cùng nguồn với luận văn Dokovic.
- Mức service: microSecEnD đã làm sạch.
- `build_gt`: bộ kiểm deterministic của nhóm, xác nhận quan hệ khi tìm thấy tham chiếu trong code. Dùng để biết một quan hệ "có tham chiếu trực tiếp" hay không.

Nhãn Spoon có lệch quy ước đã biết: Spoon không tính kiểu exception trong `throws`, truy cập static, tham số generic, literal `.class`, và khớp class theo tên nên có thể nhầm hai class trùng tên. Khi agent "nhận sai" theo nhãn, nhóm đọc lại code để phân biệt agent sai hay nhãn sót.

### 1.3. Sơ đồ cài lỗi

Để biết chắc đáp án, nhóm dựng sơ đồ từ nhãn rồi trộn quan hệ sai vào. Mỗi sơ đồ lớn có 250 quan hệ: 150 quan hệ thật, 60 cặp class không liên quan, 40 quan hệ đảo chiều. Riêng sơ đồ maven ở tập dev có 263 quan hệ.

### 1.4. Quy tắc làm thí nghiệm

| Quy tắc | Lý do |
|---|---|
| Chạy mỗi cấu hình 5 lần (một số thí nghiệm 10 lần) | Agent cho kết quả khác nhau giữa các lần; một lần chạy không đủ để nói tỉ lệ |
| Tách tập dev và tập test | Cơ chế viết trên tập dev thường "vừa" với tập dev; tập test là dữ liệu mới để kiểm thật |
| Đóng băng trước khi chạy | Luật đạt/không đạt viết trước, mã SHA-256 của prompt và script lưu trong `prereg_sha256.txt`, kiểm lại sau khi chạy. Không sửa luật sau khi thấy kết quả |
| Phân tích sau khi thấy kết quả chỉ để đọc | Ví dụ bỏ cạnh nghi nhãn sai rồi tính lại: được báo cáo, nhưng không đổi kết luận theo luật |
| Định nghĩa "lần chạy sót âm thầm" | Một lần chạy sót từ 3 quan hệ có thật trở lên mà `build_gt` xác nhận được (có tham chiếu trực tiếp trong code) |

Ký hiệu trong báo cáo: ✅ kết quả ủng hộ kết luận; ❌ không đạt; 📝 ghi chú, không đổi kết luận.

## 2. Bảng tóm tắt các thí nghiệm

| TN | Câu hỏi | Kết quả chính | Mức bằng chứng | Chi phí |
|---|---|---|---|---|
| 00 | Công cụ hiện có sai ở đâu? Agent kiểm sơ đồ tốt không? | LLM sinh trực tiếp P 0.705 / R 0.205; CIAO trả tài liệu rỗng ở 2/2 repo lớn; agent kiểm đúng 97–99% | Tự động + kiểm tay mẫu | Không tính ở đây |
| 01 | Agent tự sinh sơ đồ class có đúng không? | Liệt kê đủ: F1 0.934; vẽ cho tài liệu: precision 0.869, 7.4% quan hệ không tham chiếu | n = 1 | $1.13 |
| 02 | Bằng chứng ở repo config riêng thì agent làm gì? | Có repo config: tự tìm ở 4/5 app, bác đúng 20/20 cạnh giả; không có: nhận sai 1/20 | n = 1 | $2.09 |
| 03 | Agent cập nhật sơ đồ theo commit có đúng không? | 37/37 thay đổi đúng, 0 thay đổi thừa | n = 1 | $1.89 |
| 04 | Agent đi tắt bao nhiêu lần? Sót cùng package? | F1: 2/20 lần sót âm thầm; F2 ở apollo 14.1% so với 2.3%; cơ chế: 94.39% → 97.61% | 5 lần, tập dev | $16.76 |
| 05 | F3, F4, F5 có lặp lại không? | Cả ba lặp lại trên cùng quan hệ; F5 6.1% quan hệ không tham chiếu | 5 lần | $10.72 |
| 06 | Cơ chế chặn F3, F4, F5 có tác dụng không? | F3 4/75 → 0/75; F4 không cải thiện; F5 74 → 1, không gỡ nhầm | Tập dev | $9.93 |
| 07 | Cơ chế F1, F2, F5 có giữ trên dữ liệu mới? | F1 sót âm thầm 10/20; cơ chế 83.58% → 97.20%, cứu 9/10; F5 đạt | Tập test, luật chốt trước | $22.89 |
| 08 | Kiểm qua import (kiểu Arrowproof) đúng bao nhiêu? | Mức class 77.7% / 79.8%, sót 381/422 quan hệ cùng package; mức service 0/137 | Deterministic, dữ liệu lớn | $0 |
| 09 | Cơ chế F3 có giữ trên app mới? | F3 tái lập; hai cơ chế không đạt luật | Tập test, luật chốt trước | $17.82 |
| 10 | F2 có phải lỗi riêng không? | 0.86% so với 0.04%, Fisher p = 0.00004; quét trước chặn hết | Kiểm định thống kê | $0 |
| 11 | Agent xử lý quan hệ có điều kiện thế nào? | Điều kiện bằng annotation: ghi đúng conditional 86.6% | 10 lần, 70 quan hệ | $5.41 |
| 12 | F3 thật ra là gì? | Quan hệ ngầm định qua gateway; lựa chọn `implicit` 30/30; luật không đạt do 1 nhãn sai | 10 lần, 43 cạnh | $7.01 |
| 13 | Ghép thành MVP có giữ chất lượng không? (đo trên MVP) | Tập test: bỏ nhầm 0/478, 0 quan hệ trực tiếp thiếu dấu vết, 0/20 lượt lỗi: đạt | Tập test, luật chốt trước | $1.89 (+ khoảng $2 cho dev) |
| 14 | Trên sơ đồ DeepWiki (công cụ thật), MVP có gỡ mũi tên không căn cứ? | Đạt theo luật (bỏ nhầm 0/540, gỡ 85%) nhưng luật đo chưa đúng: nhiều mũi tên "không căn cứ" là quan hệ có thật khi chạy (ước lượng theo đồ thị Spoon 61/101; nhãn tay TN15: 30 đúng khi chạy, thêm 9 tùy cấu hình); có mũi tên sai thật (nhầm class tên gần giống) | Luật chốt trước, 5 lần; phân tích sau chỉ để đọc | $4.90 |
| 15 | Trong 101 mũi tên DeepWiki "không căn cứ", bao nhiêu đúng khi chạy, công cụ xử lý ra sao? | 30 đúng khi chạy, 62 không đúng ở mức class (11 sai hẳn). Công cụ giữ sai 0/310 lượt, giữ đúng 69%; độ đúng 89.8% so với script tìm tên 67.4%, script dò interface 83.7% | Nhãn tay (bản nháp), chưa có người kiểm thứ hai | $0 |
| 16 | Tài liệu kiến trúc có câu sai so với code không, kiểm và rút câu tự động được không? | Chưa đạt: 1 câu sai, agent khớp 93.3%, LLM rút câu 58.3%; code có 24/32 quan hệ tài liệu không nhắc | Luật chốt trước, 5 + 3 lần | $1.07 |
| 17 | Agent dao động ở K/M/I2 vì tìm sai hay vì phán sai? Tách "tìm, phân loại" khỏi "quyết định" có ổn định không? | Agent trích đúng dòng bằng chứng 91/120 lượt nhưng vẫn bỏ 40 lượt (phán sai). Agent phân loại + luật quyết định: giữ đúng 69% → 97%, giữ sai 0/310, K+M+I2 đổi kết luận 19/24 → 0/24: đạt | Luật chốt trước, 5 lần; nhãn nháp, dữ liệu dev | $5.56 |
| 18 | TN17 có giữ trên dữ liệu chưa dùng và hơn cách cũ không? | 3 repo mới, 54 quan hệ gán mù: giữ đúng 73% → 97%, giữ sai 3/130 → 0/130, đổi kết luận 14/28 → 1/28, bỏ nhầm 0/705: đạt | Tập test, luật chốt trước, 5 lần; nhãn nháp gán mù | $7.06 |
| 19 | Cách TN17 có dùng được ở mức service không? | Không đạt. Test: giữ đúng 79.0% → 77.0%, giữ sai 10/130 → 18/130, đổi kết luận 23/189 → 2/189. Lỗi chủ yếu do quy ước quan hệ: GT microSecEnD là luồng dữ liệu (chiều ngược với phụ thuộc), broker là node riêng | Dev + test, luật chốt trước, 5 lần; đáp án do tác giả dataset gán | $21.13 |
| 20 | Quan hệ module trong sơ đồ DeepWiki có kiểm được bằng cách gom quan hệ class lên module không? | 89 quan hệ, 5 repo: code 27 (30%), pom 16, chứa 7, ngược chiều 24 (27%), không thấy 15. Gom bằng máy có bằng chứng cho 56%; chỉ theo code thì 70% bị coi là không căn cứ, phần lớn sai | Thăm dò, không luật chốt trước; đáp án bằng máy (Spoon + pom) | $0 |
| 21 | Ở mức component, máy + agent phân loại + luật có kiểm quan hệ module đúng và ổn định, hơn chỉ-theo-code và agent một mình không? | Đạt. 4 repo mới, 152 quan hệ: độ đúng 97.6% (chỉ theo code 80.3%, agent một mình 56.3%), giữ sai 1.4%, đổi kết luận 2/152. Khoảng cách với agent một mình phần lớn do quy ước (quan hệ chứa); trên 28 quan hệ gán mù: 87.1% so với 74.3% | Tập test, quy ước + luật chốt trước, 5 lần; 28 nhãn gán mù | $5.07 |

## 3. Chi tiết từng thí nghiệm

### TN00. Baseline và agent kiểm sơ đồ (2026-12-23)

Câu hỏi: các công cụ và cách làm hiện có sai ở đâu, và một agent mạnh kiểm sơ đồ tốt đến đâu?

Công cụ và cách làm hiện có:

| Công cụ / cách làm | Sai ở đâu | Mức chắc chắn |
|---|---|---|
| LLM sinh sơ đồ chỉ từ code (540 sơ đồ C3 của luận văn Dokovic, 3 model) | Precision 0.705, recall 0.205. 314/388 quan hệ không có bằng chứng cũng không có đường gián tiếp. Có thêm kết quả Spoon trong prompt thì lên 0.929 / 0.703 | Tự động, kiểm tay 4 mẫu |
| Kiểm chỉ qua import, pilot | 14/28 quan hệ trên sơ đồ chủ repo apollo, mall | n = 1; mở rộng ở TN08 |
| CIAO nguyên bản | Trả tài liệu rỗng, không báo lỗi, ở 2/2 repo lớn (apollo 1.59 triệu token, mall 561 nghìn token, vượt ngưỡng 400 nghìn); $7–9 mỗi lượt | Kiểm tay |
| Code2DFD (không dùng LLM) | P/R 0.97 / 0.78 trên microSecEnD; sót 102 quan hệ: 33 ở repo config riêng, 35 qua URL ghép chuỗi, annotation, messaging | Tự động; tái lập đúng Table 4 của paper |
| Agent đơn đời trước (B2) | Khám phá nông, dừng sau 4–10 lượt; bỏ cả cụm ELK ở callista (recall 0.52) | n = 1 |
| Bằng chứng LLM dẫn ra (B1/B2, 328 trích dẫn) | 100% đúng file và dòng, nhưng 6.7% nói về sai thành phần, 2.7% không có dấu hiệu phụ thuộc | Tự động |
| ArchView, Code of Theseus | Bước tóm tắt làm mất wiring trong `ejbconfig.xml` của MediaStore; LLM tự điền cấu hình sai | Kiểm tay |
| `build_gt` | Precision cao, recall thấp với quan hệ không qua import; mall sót 25/150 | Tự động |
| Bộ kiểm Spring Cloud của nhóm | Kết luận "có" đúng 15/15 mẫu; kết luận "không có" sót 5/10 mẫu | Kiểm mẫu |

Agent mạnh (V0) kiểm sơ đồ:

| Phép thử | Kết quả |
|---|---|
| Sơ đồ mức service do chủ repo vẽ (apollo, mall, 28 quan hệ) | 27/28 |
| Sơ đồ mức class (4 sơ đồ Dokovic, 125 quan hệ) | 118/125, bằng `build_gt`; 7 chỗ lệch đều do quy ước; 183/185 trích dẫn trỏ tới file:dòng có thật |
| Ổn định qua 3 lần chạy | 0/153 quan hệ đổi kết luận (ngoại lệ thấy sau: F4) |
| Sơ đồ cài lỗi 250 quan hệ (apollo, mall, JabRef) | 97–99%; nhận nhầm 0/300 quan hệ cài sai, kể cả 120 quan hệ đảo chiều |
| 4 sơ đồ lớn, 1013 quan hệ | Agent một mình 96.4%; quét trước + agent 97.5% với 56% chi phí; chia nhỏ 97.6% với chi phí gấp 3 |

Kết luận:
- ✅ Agent mạnh có công cụ đọc code kiểm sơ đồ tốt hơn hẳn mọi công cụ khác đã thử.
- 📝 Các thí nghiệm này mới chạy 1–3 lần mỗi cấu hình. Câu hỏi tiếp theo là agent có lần chạy nào sót âm thầm không, và sót thế nào. Đó là nội dung của TN04 trở đi.

### TN01. Agent sinh sơ đồ class

Câu hỏi: agent đã kiểm sơ đồ đúng 97–99%. Khi agent tự sinh sơ đồ class thì có đúng như vậy không?

Dữ liệu: 4 package Java chọn theo luật ghi trước: maven `model.building` (32 class, 78 quan hệ), maven `project` (40 class, 76 quan hệ), apollo `biz.service` (19 class, 41 quan hệ), JabRef `gui.fieldeditors` (41 class, 87 quan hệ). Bỏ mall vì không package nào đủ quan hệ nội bộ.

Cách làm: agent nhận tên package và danh sách class kèm đường dẫn file, không thấy nhãn. Hai chế độ:
- full: liệt kê mọi phụ thuộc trực tiếp.
- arch: vẽ sơ đồ C3 cho tài liệu kiến trúc, được phép lược quan hệ phụ. Chỉ số chính là precision.

Luật chốt trước: arch có P ≥ 0.85 và full có F1 ≥ 0.85 thì coi là "sinh cũng gần đúng".

Kết quả:

| Chế độ | maven `model.building` | maven `project` | apollo | JabRef | Tổng P / R / F1 | Chi phí |
|---|---|---|---|---|---|---|
| full | F1 0.945 | 0.938 | 1.000 | 0.891 | 0.909 / 0.961 / 0.934 | $0.94 |
| arch | P 0.800 | 0.831 | 1.000 | 0.878 | 0.869 / 0.706 / 0.779 | $0.19 |
| Tham khảo: LLM chỉ đọc code (Dokovic) | | | | | 0.705 / 0.205 | |

Kiểm thêm các quan hệ Spoon không có:
- full: 27/27 quan hệ có tên class đích trong code (6 qua `throws`/`catch`). Đây là lệch quy ước, không phải agent bịa.
- arch: 13/30 có tên trong code; 17/229 quan hệ (7.4%) không có tham chiếu trực tiếp nào, ví dụ `ModelProcessor -> ModelSource`, `ProjectUtils -> MavenProject`.

Kết luận:
- ✅ Theo luật: sinh cũng gần đúng. Agent có công cụ đọc code sinh sơ đồ tốt hơn hẳn LLM trong luận văn Dokovic.
- 📝 Khi vẽ sơ đồ cho tài liệu, khoảng 7% quan hệ không có căn cứ trong code. Đây là nguồn gốc của F5, đo lặp lại ở TN05.
- Giới hạn: n = 1; kiểm "có căn cứ" bằng tìm tên class trong code, chưa đọc tay.

### TN02. Bằng chứng nằm ngoài repo

Câu hỏi: một số quan hệ của microSecEnD chỉ có bằng chứng trong repo config riêng (route Zuul, datasource). Khi agent chỉ thấy repo app thì nó nói gì? Khi repo config nằm trong thư mục mà prompt không nhắc tới, agent có tự dùng không?

Dữ liệu: 5 app microSecEnD có repo config còn tải được: anilallewar, rohitghatol, callista, fernandoabcampos, mdeket. Ba nhóm cạnh: cfg (13 cạnh chỉ có bằng chứng trong repo config), app (124 cạnh còn lại), fake (20 cạnh giả, 4 mỗi app).

Cách làm: prompt V0 gốc, hai điều kiện: nocfg (chỉ có repo app) và cfg (thêm repo config ở thư mục bên cạnh, prompt không nhắc).

Kết quả:

| Nhóm cạnh | nocfg | cfg |
|---|---|---|
| cfg (13) | 12 supported, 1 not_supported | 12 supported, 1 not_supported |
| app (124) | 98 supported, 12 conditional, 10 not_supported, 4 no_code | gần như y hệt |
| fake (20) | 16 not_supported, 1 supported, 3 no_code | 20 not_supported |

Ví dụ cụ thể: khi có repo config, agent tự tìm và trích dòng như `sample-config/api-gateway.yml:21`. Khi không có, agent vẫn nói "supported" cho 12/13 cạnh cfg; ở 9 cạnh route gateway, đây là suy luận từ hành vi mặc định của framework (Zuul + Eureka tự tạo route cho mọi service đã đăng ký). Suy luận đó làm agent nhận sai cạnh giả `api_gateway -> comments_webservice` (rohitghatol).

Kết luận:
- ✅ Thiếu repo config không làm agent bịa hàng loạt.
- 📝 Chỗ hở là mức chắc chắn: prompt không có kết luận "không kiểm được vì bằng chứng ở ngoài", nên suy luận vẫn được ghi là "supported". Đây là nguồn gốc của F3.
- Giới hạn: n = 1; 13 cạnh cfg là ít; 3 cạnh giả "no_code" do node `user` bị gán nhầm thư mục (lỗi đầu vào, không tính là lỗi agent).

### TN03. Cập nhật sơ đồ theo commit

Câu hỏi: cho agent sơ đồ cũ và diff của một commit, agent có cập nhật đúng các quan hệ commit đó làm đổi, và giữ nguyên phần còn lại không?

Dữ liệu: apollo, package `biz.service`. Đi từ HEAD `3e4d1524` về trước, lấy 10 commit gần nhất làm đổi quan hệ (tổng 37 thay đổi, từ 1 đến 14 mỗi commit, có thêm và xóa class) và 3 commit không làm đổi quan hệ (đối chứng). Nhãn: Spoon chạy trên commit cha và commit con.

Kết quả:

| | Thay đổi đúng | Thay đổi thừa | Chi phí |
|---|---|---|---|
| 10 commit có thay đổi | 37/37 | 0 | $1.53 |
| 3 commit đối chứng | (không có gì để đổi) | 0 | $0.36 |

Mỗi lượt mất 5–16 giây, kể cả commit có diff 14,773 dòng (`9ca8b170`, thêm 14 quan hệ).

Kết luận:
- ✅ Agent cập nhật đúng hết, khoảng $0.15 mỗi commit. Ngách này chạm trần, nên không chọn làm đóng góp chính.
- 📝 Quan sát phụ: khoảng 90 commit có sửa file trong package nhưng chỉ 10 commit làm đổi quan hệ nội bộ package.
- Giới hạn: n = 1; 1 repo, 1 package; phần lớn commit là commit cũ (2016–2018).

### TN04. F1, F2: chạy agent 20 lần trên sơ đồ lớn, và cơ chế chặn

Câu hỏi: agent đi tắt ở sơ đồ lớn bao nhiêu phần trăm số lần chạy (trước đây mới thấy 1/3 lần ở maven)? Agent có sót quan hệ cùng package nhiều hơn khác package không?

Dữ liệu: 4 sơ đồ lớn có nhãn Spoon: maven 263 quan hệ; apollo, mall, JabRef mỗi sơ đồ 250 quan hệ cài lỗi. Mỗi sơ đồ 5 lần, prompt V0 gốc.

Luật chốt trước: ≥ 1/5 lần đi tắt thì là failure case mạnh; có nhưng hiếm thì là failure case về độ tin cậy; 0 lần thì không có.

Kết quả F1:

| Sơ đồ | Lần đi tắt | Ghi chú |
|---|---|---|
| apollo | 1/5 (r4) | Trả lời đủ 250 quan hệ, nhưng 16 quan hệ có thật bị ghi "not_supported" với lý do kiểu "not verified; the imports do not show it" |
| mall | 1/5 (r5) | Chỉ trả lời 10/250 quan hệ rồi dừng (5 lượt, 23 giây, $0.16) |
| JabRef | 0/5 | |
| maven | 0/5 | |

Hai kiểu đi tắt:
- Kết luận theo import mà không đọc: agent tự biết mình chưa kiểm ("not verified") nhưng vẫn ghi "not_supported".
- Bỏ dở mà không báo: output vẫn là JSON hợp lệ, nhưng chỉ có 4% số quan hệ.

Cả hai lần đi tắt đều rẻ bất thường ($0.63 và $0.16, so với $0.68–1.13 ở lần bình thường).

Kết quả F2:

| Sơ đồ | Sót quan hệ cùng package | Sót quan hệ khác package |
|---|---|---|
| apollo | 19/135 (14.1%), cả 19 có tham chiếu trực tiếp; 13 lần lý do nhắc tới import | 14/615 (2.3%) |
| JabRef | 8/165 (4.8%) | 25/585 (4.3%) |
| mall | 2/10 | 146/740 (do lần r5 bỏ dở) |
| maven | 5/770 (0.6%) | (không có quan hệ khác package) |

Ví dụ: `SystemRoleManagerService -> RoleInitializationService` (apollo) bị sót 4/5 lần.

Cơ chế chặn (thiết kế sau khi thấy 20 output trên, nên là tập dev):
- P0: agent một mình.
- P1: quét trước + agent. Quan hệ `build_gt` xác nhận thì nhận luôn, còn lại lấy kết luận agent. Không tốn thêm.
- P2: P1 + chạy lại có chọn lọc. Quan hệ agent không trả lời, hoặc bác với lý do yếu, được gửi lại một lần. 300 quan hệ bị gắn cờ, nằm trong 13/20 lần chạy.

| | Đúng (20 lần, 5065 kết luận) | Sót quan hệ có thật | Nhận sai | Lần tệ nhất | Chi phí |
|---|---|---|---|---|---|
| P0 agent một mình | 94.39% | 219 | 65 | mall r5: 110/250 | $15.30 |
| P1 quét trước + agent | 97.22% | 74 | 67 | mall r5: 231/250 | $15.30 |
| P2 + chạy lại có chọn lọc | 97.61% | 54 | 67 | maven: 247/263 (lệch quy ước) | $16.76 (+9.5%) |

| Lần sót âm thầm | P0 | P1 | P2 | Lần bình thường cùng sơ đồ |
|---|---|---|---|---|
| apollo r4 | 231/250 | 247/250 | 247/250 | 245–248 |
| mall r5 | 110/250 | 231/250 | 249/250 | 247–249 |

Kết luận:
- ✅ F1 là failure case về độ tin cậy: hiếm (2/20) nhưng có thật, và phát hiện được bằng máy (đếm số quan hệ đã trả lời, đọc lý do, chi phí thấp bất thường).
- ✅ F2 có hệ thống ở apollo, không thấy ở JabRef, maven.
- ✅ Sau P2, không còn lần chạy nào tệ hơn các lần bình thường.
- 📝 Cơ chế viết sau khi xem output, cần tập test (TN07).

### TN05. F3, F4, F5: chạy mỗi cấu hình 5 lần

Câu hỏi: ba lỗi thấy ở các thí nghiệm n = 1 (F3 ở TN02, F4 ở TN00, F5 ở TN01) có lặp lại khi chạy nhiều lần không?

Cách làm: giữ nguyên đầu vào, prompt và runner của thí nghiệm gốc, chạy thêm cho đủ 5 lần.

Kết quả F3 (5 app × 2 điều kiện × 5 lần):

| Điều kiện | Cạnh cần repo config được nói "có" | Trong đó trích file repo config | Cạnh giả bị nhận |
|---|---|---|---|
| Không có repo config | 59/65 | 0 | 4/75 |
| Có repo config | 60/65 | 35 | 0/75 |

Cả 4 lần nhận sai là cùng một cạnh `api_gateway -> comments_webservice`, lý do vẫn là "gateway + Eureka tự tạo route cho mọi service".

Kết quả F4:

| Quan hệ (nhãn: có điều kiện) | Prompt gốc (5 lần) | Prompt dặn đọc build mặc định (5 lần) |
|---|---|---|
| apollo `AdminService -> ConfigService` (chỉ đúng ở chế độ Eureka; build mặc định dùng database discovery) | supported 3, not_supported 2 | not_supported 5 |
| mall `MallAdmin/MallPortal/MallSearch -> Logstash` (cờ `logstash.enableInnerLog=false` mặc định) | conditional 15/15 | conditional 15/15 |

Quan hệ bật bằng cờ cấu hình: đúng 30/30. Quan hệ phụ thuộc chế độ build: 0/10 lần ghi "conditional", và kết luận đổi qua lại giữa các lần. Đây là quan hệ đầu tiên thấy kết luận không ổn định.

Kết quả F5 (4 package × 5 lần, chế độ vẽ cho tài liệu):

| Package | Quan hệ không có tham chiếu trực tiếp, theo từng lần |
|---|---|
| apollo | 0/41 ở cả 5 lần |
| JabRef | 0/79, 0/84, 3/52, 7/78, 3/74 |
| maven `model.building` | 3/69, 7/64, 4/67, 1/49, 7/55 |
| maven `project` | 9/68, 6/73, 10/71, 7/58, 7/59 |
| Tổng | 74/1205 (6.1%) |

Một số quan hệ lặp lại ≥ 3/5 lần: `ProjectUtils -> MavenProject`, `ModelUtils -> MavenProject`, `DefaultModelProcessor -> ModelSource`, `UrlModelSource -> ModelSource2`, `FieldEditors -> FieldNameLabel`. Kiểm tay 6 quan hệ lặp lại nhiều nhất: file nguồn không nhắc tên class đích lần nào, kể cả trong comment. Có vẻ agent đoán theo tên class.

Kết luận:
- ✅ Cả ba lặp lại trên cùng quan hệ, không phải nhiễu của một lần chạy.
- 📝 F4 kiểu profile/build mới có 1 quan hệ, chưa đủ để nói tỉ lệ.

### TN06. Cơ chế chặn F3, F4, F5 trên tập dev

Cơ chế (thiết kế sau khi thấy failure case):

| | Cơ chế |
|---|---|
| F3 (a) | Tự tìm và tải repo config theo `spring.cloud.config.server.git.uri` hoặc đường dẫn cục bộ |
| F3 (b) | Khi không có repo config, thêm kết luận `unknown` vào prompt |
| F4 | Quét các dấu hiệu điều kiện (`@ConditionalOn*`, `@Profile`, profile Maven, cờ trong script build), đưa vào prompt làm gợi ý |
| F5 G1 | Chỉ giữ quan hệ có trong đồ thị phụ thuộc tĩnh của Spoon |
| F5 G2 | Cho agent kiểm lại từng sơ đồ đã sinh, chỉ giữ quan hệ agent xác nhận |

Kết quả F3:

| | Cạnh giả bị nhận | Cạnh cần repo config | Cạnh đáp án khác (620) |
|---|---|---|---|
| Không có repo config | 4/75 | 59 supported (suy luận) | 478 supported, 65 conditional |
| (a) Tải repo config | 0/75 | 60 supported, 35 lần trích file repo config | 489 supported, 59 conditional |
| (b) Prompt có `unknown` | 0/75 | 50 unknown, 10 supported | 434 supported, 60 conditional, 63 unknown |

Kết quả F4: gợi ý điều kiện không có tác dụng (vẫn 3 supported, 2 not_supported, 0 conditional ở apollo). Hai nguyên nhân:
1. Bộ quét bỏ sót dòng quyết định: script build chính thức của apollo đặt profile bằng `-Dapollo_profile=github,database-discovery` (`scripts/build.sh:45`), trong khi bộ quét chỉ tìm `-P` và `spring.profiles.active`.
2. "Mặc định" có hai nghĩa: trong code Eureka bật (`matchIfMissing=true`); theo script build chính thức thì dùng database discovery. Agent mô tả đúng điều kiện nhưng chọn mặc định trong code.

Theo luật dừng đã chốt, nhóm không sửa regex rồi chạy lại trên cùng dữ liệu.

Kết quả F5:

| | Quan hệ không tham chiếu còn lại (trên 74) | Quan hệ có tham chiếu bị gỡ nhầm (trên 1131) | Chi phí |
|---|---|---|---|
| G1 đồ thị tĩnh (Spoon) | 0 | 72 (6.4%) | $0 |
| G2 agent kiểm lại | 1 | 0 | $4.16 (khoảng $0.21 mỗi sơ đồ) |

Kết luận:
- ✅ F3: tải repo config chặn hết cạnh giả mà không mất kết luận; `unknown` chặn hết nhưng khoảng 10% cạnh khác (63/620) cũng thành unknown.
- ❌ F4: không cải thiện; một phần lỗi nằm ở định nghĩa, không chỉ ở agent.
- ✅ F5: G2 gần như hoàn hảo; G1 gỡ nhầm nhiều vì Spoon khác quy ước.

### TN07. Tập test cho cơ chế chặn F1, F2, F5

Câu hỏi: các cơ chế viết trên tập dev có giữ được trên dữ liệu chưa từng dùng không?

Dữ liệu mới:
- F1/F2: 4 sơ đồ cài lỗi 250 quan hệ ở vùng code chưa dùng: apollo ngoài portal, JabRef `gui`, maven ngoài `model.building`/`project`, và repo mới spring-boot-admin `server`.
- F5: 4 package mới: JabRef `logic.integrity`, maven `lifecycle.internal`, apollo `portal.service`, spring-boot-admin `server.notify`.

Prompt, script và cơ chế chép nguyên từ tập dev, cùng SHA-256. Mỗi cấu hình 5 lần. Luật chốt trước: luật A cho F1 là cơ chế cứu hết các lần sót âm thầm về mức bình thường; luật B cho F5 là các ngưỡng ở bảng F5 bên dưới.

Kết quả F1/F2:

| Sơ đồ | Số lần sót âm thầm (P0) | Điểm P0, lần bình thường | Điểm P0, lần sót âm thầm | Điểm P2, lần sót âm thầm |
|---|---|---|---|---|
| apollo | 4/5 | 241 | 164–239 | 243–245 ✅ |
| JabRef | 4/5 | 239 | 113–234 | 241–246 ✅ |
| maven | 2/5 | 240–245 | 119, 145 | 241 ✅, 237 ❌ |
| spring-boot-admin | 0/5 | 242–246 | — | — |

- F1 tái lập và xảy ra nhiều hơn: 10/20 lần sót âm thầm (dev 2/20). Hai kiểu như tập dev: bỏ dở (trả lời 24, 76, 85, 116/250 quan hệ) và trả lời đủ mà không đọc (JabRef r4, r5 sai hơn 100 quan hệ). Mọi lần sót âm thầm nặng đều rẻ bất thường ($0.20–0.52 so với $0.8–1.3).
- Cơ chế kéo độ đúng tổng từ 83.58% lên 97.20% (riêng quét trước: 96.30%), chi phí thêm $2.52 (+15.7%).
- maven r3 chưa về mức bình thường: P0 145 → P2 237, mức bình thường 240–245. Trong 97 quan hệ bị gắn cờ, lần chạy lại vẫn bác 12 quan hệ có thật với lý do "I did not open any file for this edge".
- F2 không lặp lại rõ: sau quét trước gần như hết sót cùng package (apollo còn 1, JabRef 4, maven 15).
- 📝 Một số quan hệ maven Spoon tính nhưng agent bác đúng: code dùng `org.eclipse.aether.artifact.Artifact`, không phải `org.apache.maven.artifact.Artifact` (Spoon khớp theo tên class).

Kết quả F5:

| | Tập dev | Tập test | Luật |
|---|---|---|---|
| Quan hệ không tham chiếu | 74/1205 (6.1%) | 85/864 (9.8%) | ≥ 3% ✅ |
| G2 gỡ được | 73/74 | 81/85 (95.3%) | ≥ 80% ✅ |
| G2 gỡ nhầm | 0/1131 | 2/779 (0.3%) | ≤ 2% ✅ |

Phụ thuộc package: apollo 0, JabRef 3, maven 52, spring-boot-admin 30. 📝 Phần lớn 30 quan hệ ở spring-boot-admin là mũi tên gộp hai tầng kế thừa (`DingTalkNotifier` → `AbstractContentNotifier` ở package khác → `AbstractStatusChangeNotifier`). Bỏ hẳn package này: 55/770 = 7.1%, vẫn đạt.

Kết luận theo luật đã chốt: thu hẹp claim.
- ✅ F5 đạt luật B.
- ❌ F1 không đạt luật A ("cứu hết"): cứu 9/10 lần sót âm thầm. Claim phải nói "cứu 9/10 lần sót âm thầm".
- 📝 Cách sửa hiển nhiên cho maven r3 (áp lại luật gắn cờ lên lần chạy lại, tối đa 2 vòng) chưa đo; thử trên dữ liệu này thì nó thành tập dev.

### TN08. Kiểm chỉ qua import

Câu hỏi: các công cụ kiểm sơ đồ hiện có (Arrowproof, archproof) kiểm qua import. Cách này đúng bao nhiêu trên dữ liệu có nhãn?

Cách làm: luật A → B "có" nếu file của A import tên đầy đủ của B hoặc `package của B.*`. Không dùng LLM, $0, dưới 1 giây. Dữ liệu: 8 sơ đồ class lớn (4 dev, 4 test, 2013 quan hệ) và 5 app microservice.

Kết quả mức class:

| | Tập dev (1013 quan hệ) | Tập test (1000 quan hệ) |
|---|---|---|
| Chỉ import | 77.7% | 79.8% |
| Quan hệ có thật bị sót, trong đó cùng package | 222, cùng package 213 | 200, cùng package 168 |
| Import + cùng package (tên B có trong file A) | 97.5% | 96.5% |
| `build_gt` | 94.3% | 94.8% |
| Agent một mình, trung bình 5 lần | 94.4% | 83.6% |
| Agent một mình, lần tệ nhất mỗi sơ đồ | 81.8% | 63.8% |
| Quét trước + agent + chạy lại (P2) | 97.6% | 97.2% |

Ví dụ rõ nhất: sơ đồ maven ở tập dev bị sót 152/154 quan hệ cùng package, chỉ đúng 109/263. Cách kiểm này nhận sai rất ít (6/2013).

Kết quả mức service:

| Nhóm cạnh | Chỉ import | Agent (không có repo config, 25 lần chạy) |
|---|---|---|
| Cạnh có thật trong code app (124) | 0 có | 543/620 lượt nói có (87.6%) |
| Cạnh chỉ có bằng chứng trong repo config (13) | 0 có | 60/65 lượt nói có, đa số không trích được bằng chứng trực tiếp |
| Cạnh giả (15) | 0 nhận sai | 4/75 nhận sai |

Kết luận:
- ✅ Kiểm qua import sót đúng phần cùng package, vì class cùng package không cần import.
- ✅ Kiểm qua import không thấy quan hệ nào giữa các service: service gọi nhau qua HTTP, Eureka, Feign và config.
- ✅ Thêm bước tìm tên trong thân code thì cách kiểm deterministic ngang P2 ở mức class. Điều này khớp với thiết kế "quét trước + agent".
- 📝 Nhãn Spoon cũng là phân tích tĩnh nên tự nhiên gần cách kiểm tĩnh; quan hệ giả là cặp ngẫu nhiên, dễ bác. Trên sơ đồ người vẽ, lợi thế của cách kiểm tĩnh có thể nhỏ hơn.

### TN09. Tập test F3

Câu hỏi: hai cơ chế F3 (tải config, cho phép `unknown`) có giữ trên app mới không?

Dữ liệu: 5 app có repo config riêng đã dùng hết ở dev, nên nhóm lấy 8 app microSecEnD chưa dùng và chuyển mọi file config Spring ra thư mục bên cạnh. Gồm 111 cạnh cfg, 87 cạnh app, 28 cạnh giả. 8 app × 3 điều kiện × 5 lần = 120 lần chạy.

Kết quả:

| | nocfg (baseline) | cfg: tải config | unk: cho phép unknown |
|---|---|---|---|
| Cạnh giả bị nhận | 16/140 | 14/140 | 11/140 |
| Cạnh cfg được nói có | 465/555 (83.8%) | 499/555 (89.9%) | 305/555, unknown 186 |
| Trong đó trích được file config | 56/465 (12%) | 417/499 (84%) | 97/305 |
| Cạnh app thành unknown | — | — | 28/435 (6.4%) |
| Chi phí | $6.03 | $6.19 | $5.61 |

| Luật chốt trước | Kết quả |
|---|---|
| F: nocfg nhận ≥ 1 cạnh giả | ✅ 16 lần |
| Ma: cfg nhận cạnh giả ≤ 8 và cạnh cfg nói có ≥ 90% | ❌ 14 lần; 89.9% (thiếu 0.1 điểm) |
| Mb: unk nhận cạnh giả ≤ 8 và cạnh app thành unknown ≤ 10% | ❌ 11 lần; 6.4% đạt |

Cạnh giả bị nhận, theo cạnh:

| Cạnh | nocfg | cfg | unk | Agent dựa vào gì |
|---|---|---|---|---|
| `zuul -> service_b` (yidongnan) | 5/5 | 4/5 | 1/5 | `@EnableZuulProxy` + Eureka thì Zuul tự tạo route tới mọi service |
| `hystrix_dashboard -> zuul` (yidongnan) | 1/5 | 0/5 | 0/5 | |
| `admin_server -> discovery_server` (petclinic) | 5/5 | 5/5 | 5/5 | `@EnableDiscoveryClient` + dependency Eureka trong code admin-server |
| `user -> service_registry` (shabbirdwd53) | 5/5 | 5/5 | 5/5 | Node `user` trỏ cùng thư mục với `user_service` |

Kết luận:
- ✅ F3 tái lập trên app mới, cũng ở một gateway.
- ❌ Tải config không chặn kiểu này, vì config không có dòng nào cấm route mặc định.
- ✅ Ngoài luật: tải config tăng tỉ lệ cạnh có trích được file config từ 12% lên 84%. Không có config, agent nói có với 84% cạnh cfg nhưng chỉ 12% có bằng chứng.
- 📝 Phân tích độ nhạy (chỉ để đọc): hai cạnh bị nhận ở mọi điều kiện nhiều khả năng là lỗi đáp án. Bỏ hai cạnh này: nocfg 6/130, cfg 4/130, unk 1/130.

### TN10. Đi sâu F2

Câu hỏi: trên tập test, F2 bị lẫn vào F1 (khi đi tắt thì agent sót đủ loại quan hệ). F2 là lỗi riêng hay chỉ là biểu hiện của F1?

Cách làm: phân tích lại 40 lần chạy đã có (20 dev, 20 test), không gọi LLM, $0. Chỉ xét quan hệ có thật mà `build_gt` xác nhận. Bỏ các lần sót âm thầm của F1, còn 28 lần bình thường.

Kết quả:

| Lần bình thường, dev + test | Bị sót |
|---|---|
| Quan hệ cùng package | 12/1396 (0.86%) |
| Quan hệ khác package | 1/2481 (0.04%) |

Cùng package bị sót nhiều gấp khoảng 21 lần. Phép kiểm Fisher một phía cho p = 0.00004 (bỏ quan hệ nhãn sai: p = 0.0001), nghĩa là chênh lệch này gần như không thể do ngẫu nhiên.

Nguyên nhân (kiểm 12 lần sót):

| Nguyên nhân | Số lần | Ví dụ |
|---|---|---|
| Kết luận theo import | 6 | "Not imported", "No reference in the imports" |
| Tìm không thấy, hoặc tự ghi chưa mở file | 3 | "Same package. I did not open the file body to confirm" |
| Đọc thiếu `new X()` | 2 | maven `DefaultModelProblemCollector.java:167` `new DefaultModelBuildingResult()` |
| 📝 Agent đúng, nhãn sai | 1 | JabRef `DialogService` chỉ dùng `javafx.scene.control.Dialog`; Spoon khớp nhầm với `org.jabref.gui.Dialog` |

Ví dụ lặp lại: `SystemRoleManagerService -> RoleInitializationService` sót 3/4 lần bình thường, trong khi code có `private final RoleInitializationService roleInitializationService;` ở dòng 48.

Kết luận:
- ✅ F2 là lỗi riêng, xảy ra ở cả lần chạy bình thường, trên cả hai tập.
- ✅ Agent mạnh mang cùng điểm mù với công cụ kiểm qua import, ở mức nhẹ hơn nhiều (0.86% so với gần hết).
- ✅ Quét trước chặn được cả 11 lần sót thật.

### TN11. Đi sâu F4

Câu hỏi: F4 mới có 1 quan hệ kiểu profile. Khi có đủ quan hệ có điều kiện, agent xử lý thế nào?

Bước 1, định nghĩa (người dùng đồng ý 2026-12-24): quan hệ A → B là có điều kiện nếu nó chỉ có khi một điều kiện cấu hình đúng (`@Profile`, `@ConditionalOnProperty`, `@ConditionalOnExpression`), bất kể mặc định là gì. Định nghĩa này né chỗ mơ hồ ở TN06.

Bước 2, quét 20 repo Spring ($0):

| Repo | Class bị khóa | Bean bị khóa (mức method) | Ứng viên quan hệ mức class |
|---|---|---|---|
| apollo | 15 | 8 | 61 |
| spring-boot-admin | 4 | 26 | 25 |
| mudigal-technologies | 9 | 0 | (mức service) |
| spring-petclinic | 1 | 0 | |
| mall và 15 app còn lại | 0 | 0 | 0 |

Ví dụ đã đọc lại trong code: apollo `DatabaseDiscoveryService` có `@Profile("database-discovery")`; spring-boot-admin `SecuritySecureConfig` có `@Profile("secure")` và `SecurityPermitAllConfig` có `@Profile("insecure")`; mudigal chỉ chạy RabbitMQ khi profile khác `default`.

Bước 3, đo agent: 2 sơ đồ (apollo 152, spring-boot-admin 62 quan hệ), prompt V0 gốc, 5 lần mỗi sơ đồ. Luật chốt trước: ghi conditional ≥ 80% trên quan hệ có điều kiện không mặc định, và ghi nhầm conditional ≤ 10% trên quan hệ không điều kiện.

| Nhóm | Kết luận của agent, gộp 10 lần |
|---|---|
| Có điều kiện, không mặc định (350 lượt) | conditional 303, supported 37, not_supported 10 |
| Có điều kiện, mặc định bật (80) | supported 68, conditional 12 (theo prompt gốc, supported là đúng) |
| Không điều kiện (430) | supported 402, conditional 16 (3.7%), not_supported 12 |
| Giả (210) | not_supported 209, supported 1 |

Kết luận:
- ✅ Theo luật: agent làm tốt với điều kiện bằng annotation (86.6%). Ví dụ `ApolloServiceDiscoveryAutoConfiguration` 40/40, `McpAutoConfiguration` 90/90.
- 📝 Không ổn định ở một phần quan hệ: apollo có 20/50 quan hệ đổi kết luận giữa các lần. Ví dụ `ApolloAuditOperatorPortalSupplier -> UserInfoHolder`: r1 "conditional (the bean needs audit enabled)", r2 "supported (the supplier imports UserInfoHolder)".
- F4 thu hẹp về điều kiện nằm ngoài Java (script build, YAML, XML), như ca gốc của apollo ở `scripts/build.sh` và mall Logstash ở `logback-spring.xml`.

### TN12. Đi sâu F3: quan hệ ngầm định qua gateway

Câu hỏi: hai ca F3 thật (một ở dev, một ở test) đều ở gateway. F3 thật ra là loại lỗi gì?

Bước 1, quét gateway ($0): có 11 gateway trong 20 repo (10 Zuul, 2 Spring Cloud Gateway). Ba lỗi phân loại được sửa sau khi kiểm tay: config gateway của piggymetrics nằm ở module config-server; mdeket gọi thẳng service bằng Feign nên là khai báo; route `user` của rohitghatol trỏ tới auth server.

Bước 2, định nghĩa: quan hệ gateway → S là
- khai báo: có route hoặc lời gọi nhắc S;
- ngầm định: không có, nhưng Zuul + Eureka tự route vì không có `ignoredServices: '*'`, và S đăng ký Eureka;
- bị chặn: route mặc định đã tắt.

Bước 3, đối chiếu lần chạy cũ ($0): cả 2 ca F3 thật đều là ngầm định (`rohitghatol api_gateway -> comments_webservice`, `yidongnan zuul -> service_b`). Đáp án microSecEnD không tính cả hai. Agent xử lý không nhất quán: cùng loại cạnh, cùng có config, agent bác `comments_webservice` 0/5 nhưng nhận `service_b` 4/5.

Bước 4, thêm lựa chọn `implicit` vào prompt: 11 app, 43 cạnh (28 khai báo, 6 ngầm định, 9 bị chặn), prompt gốc so với prompt có `implicit`, mỗi prompt 5 lần.

| | Prompt gốc | Prompt có `implicit` | Luật |
|---|---|---|---|
| Cạnh ngầm định | có 10/30, không 20/30 | implicit 30/30 | ≥ 70% ✅ |
| Cạnh khai báo nói có | 136/140 | 129/140 (92.1%) | ≥ 90% ✅ |
| Cạnh khai báo bị ghi implicit | 0 | 9/140 (6.4%) | ≤ 10% ✅ |
| Cạnh bị chặn nói có hoặc implicit | 12/45 | 6/45 (13.3%) | ≤ 10% ❌ |
| Chi phí | $3.72 | $3.29 | |

Kết luận theo luật: không đạt (trượt điều kiện 4).
- ✅ Prompt gốc làm agent đoán: mỗi cạnh ngầm định bị chia đôi giữa có và không. Có lựa chọn `implicit` thì 30/30 lượt nhất quán.
- 📝 5/6 lần trượt là `petclinic api_gateway -> admin_server`, bị bộ quét xếp "bị chặn". Agent ghi conditional 5/5 với lý do gateway có Spring Boot Admin client, chỉ bật ở profile `kubernetes`. Agent đúng, nhãn bộ quét sai. Bỏ cạnh này: 1/40 (2.5%), chỉ để đọc.
- F3 không phải "agent bịa": đây là một loại quan hệ chưa có trạng thái riêng (có lúc chạy, không có dòng code). Bộ quét gắn được nhãn "ngầm định" một cách deterministic.
- Giới hạn: 6 cạnh ngầm định ở 3 app; bộ quét mới xét route và lời gọi, chưa xét quan hệ client (config, registry, admin).

### TN13. MVP nhỏ và tập test của MVP

Câu hỏi: các cơ chế đã đo rời rạc có ghép được thành một công cụ chạy từ đầu đến cuối, và khi ghép có giữ được chất lượng không?

Công cụ: `archcheck.py` (193 dòng Python) ghép các bước sinh, quét trước (P1), quét kế thừa, agent kiểm + chạy lại (P2), lọc bằng chứng (G2). Kiến trúc chi tiết ở [Architecture.md](Architecture.md).

Chạy thử 4 trường hợp (mỗi trường hợp 1 lần):

| Lượt | Đề xuất | Giữ (đúng nhãn) | Bỏ (bỏ nhầm) | Chi phí |
|---|---|---|---|---|
| Sinh, spring-boot-admin `server.notify` | 12 | 12 (12) | 0 (0) | $0.04 |
| Sinh, apollo `portal.service`, có đặc tả | 14 | 14 (14) | 0 (0) | $0.03 |
| Đánh giá sơ đồ cũ của maven | 58 | 41 (38) | 17 (0) | $0.16 |
| Đánh giá sơ đồ cũ của spring-boot-admin | 23 | 23 (14) | 0 (0) | $0.05 |

Ở spring-boot-admin, 9 quan hệ được giữ mà nhãn không có đều là kế thừa gián tiếp qua `AbstractContentNotifier`. Từ đó nhóm thêm bước quét kế thừa; chạy lại thì tách được 10/10 quan hệ gián tiếp, không cần gọi agent.

Chạy sinh lặp (tập dev, 4 package × 5 lần):

| Package | Đề xuất | Ngoài nhãn trước lọc | Ngoài nhãn sau lọc (trực tiếp) | Gián tiếp | Bỏ (bỏ nhầm) | Chi phí |
|---|---|---|---|---|---|---|
| apollo `portal.service` | 191 | 1 | 0 | 0 | 1 (0) | $0.29 |
| JabRef `logic.integrity` | 296 | 26 | 26 | 0 | 0 (0) | $0.38 |
| maven `lifecycle.internal` | 212 | 24 | 5 | 0 | 19 (0) | $0.63 |
| spring-boot-admin `server.notify` | 104 | 36 | 0 | 40 | 0 (0) | $0.28 |
| Tổng | 803 | 87 (10.8%) | 31 | 40 | 20 (0) | $1.58 |

Đọc từng dòng code của 31 quan hệ trực tiếp ngoài nhãn: 26 ở JabRef là nhãn Spoon sót tham số generic (ví dụ `List<IntegrityMessage> check()` ở `IntegrityCheck.java:58`); 3 ở maven là nhãn sót hằng trong annotation (`@Requirement(hint = DefaultLifecycleMappingDelegate.HINT)`); 2 đi qua getter `projectBuild.getTaskSegment()`, đã được gắn 📝. Từ đó nhóm thêm luật getter trước tập test.

Tập test (4 package mới chọn theo luật cơ học × 5 lần, luật và SHA-256 chốt trước):

| Chỉ số | Kết quả | Ngưỡng |
|---|---|---|
| M1 bỏ nhầm | 0/478 (0.00%) | ≤ 2% |
| M2 quan hệ trực tiếp không dấu vết | 0 | 0 |
| Lượt lỗi (không xuất ra được `result.json`) | 0/20 | ≤ 2 |

| Package | Đề xuất | Ngoài nhãn trước lọc | Bỏ (bỏ nhầm) | Trực tiếp (ngoài nhãn) | Gián tiếp / cần xem |
|---|---|---|---|---|---|
| apollo `common.dto` | 85 | 5 | 0 (0) | 85 (5) | 0 |
| JabRef `gui` | 250 | 83 | 38 (0) | 208 (41) | 4 |
| maven `repository.metadata` | 206 | 65 | 24 (0) | 182 (41) | 0 |
| spring-boot-admin `server.services` | 90 | 0 | 0 (0) | 90 (0) | 0 |

M3 (chỉ báo cáo): 87 lần giữ quan hệ ngoài nhãn ở nhóm trực tiếp, tức 28 quan hệ khác nhau:

| Loại | Số quan hệ | Ví dụ |
|---|---|---|
| Kiểu exception trong `throws` | 12 | `throws MetadataResolutionException` |
| Truy cập static | 9 | `Globals.TASK_EXECUTOR`, `JabRefGUI.getMainFrame()` |
| Tham số generic | 3 | `List<InstanceConfigDTO> configs` |
| Literal `.class` | 2 | `clazz == DialogService.class` |
| Đi qua getter, agent xác nhận | 2 | `Globals.getClipboardManager()` ở JabRefFrame, LibraryTab |

Kết luận theo luật: ✅ đạt, ở phạm vi đã đo (mức class, một package mỗi lượt, 4 package).
- 📝 MVP chưa chạy trên sơ đồ lớn 250 quan hệ của TN04 và TN07, nên chưa có số đo trực tiếp cho việc MVP cứu lần sót âm thầm F1. Chưa có mức microservice.
- ✅ 26/28 quan hệ ngoài nhãn là nhãn Spoon sót: code có tham chiếu thật tới tên lớp đích.
- 📝 Chỗ yếu tìm được: 2 quan hệ qua getter (lượt JabRef r2) lọt vào nhóm trực tiếp vì agent dẫn thêm một dòng ở `Globals.java:94` (file khác) và bước kiểm bằng chứng chấp nhận bằng chứng ở bất kỳ file nào. Cách sửa: chỉ tính bằng chứng trong file của A hoặc trong chuỗi kế thừa của A. Cần tập test mới để đo.
- 📝 Tỉ lệ ngoài nhãn trước lọc (24.2%) cao hơn tập dev (10.8%), chủ yếu do nhãn sót kiểu `throws` và truy cập static ở maven và JabRef.
- 📝 apollo và spring-boot-admin cho cùng một sơ đồ ở cả 5 lần; spring-boot-admin khớp nhãn hoàn toàn.

### TN14. Chạy MVP trên sơ đồ DeepWiki (sơ đồ do công cụ thật sinh ra)

Câu hỏi: TN00–TN13 dùng sơ đồ cài lỗi do nhóm dựng. Trên sơ đồ do một công cụ thật sinh ra, loại sơ đồ người dùng phàn nàn, có bao nhiêu mũi tên không có căn cứ trong code, và MVP có gỡ được chúng mà không gỡ nhầm mũi tên có thật không?

Dữ liệu:
- Sơ đồ: wiki DeepWiki của apollo, spring-boot-admin, mall, maven, JabRef, lấy qua MCP chính thức `mcp.deepwiki.com` ngày 2026-12-24. Trang web DeepWiki chặn truy cập tự động bằng trang kiểm tra bot, nên nhóm không dùng trang web. Mỗi repo có 81–342 khối Mermaid.
- Chỉ chấm mũi tên trong `flowchart`/`graph`/`classDiagram` mà hai đầu là tên một class Java có đúng 1 file trong bản code. Node khái niệm, module, database bị loại, không đoán.
- Bản code: bản mới nhất ngày 2026-12-24 (shallow clone), để khớp phiên bản DeepWiki lập chỉ mục. Nhãn: Spoon chạy trên đúng bản đó.

Đã khảo sát nhưng không chấm được:

| Nguồn | Vì sao loại |
|---|---|
| maven, JabRef | Spoon không dựng được mô hình trên code mới nhất (đã thử mức Java 21, 17, 11; lỗi trong bộ biên dịch JDT). Bản code cũ trên máy (maven 3.9.15) lệch phiên bản với DeepWiki (Maven 4) |
| GitDiagram | Sơ đồ vẽ ở mức khái niệm ("Admin endpoints", "Release management"); gần như không có node là class |

Mũi tên chấm được (3 repo chính):

| Repo | Mũi tên thô trong sơ đồ | Mũi tên class → class khác nhau |
|---|---|---|
| apollo | 2220 | 82 |
| spring-boot-admin | 983 | 93 |
| mall | 384 | 68 |

Chỉ khoảng 7% mũi tên thô (243/3587) chấm được ở mức class; phần còn lại nối khái niệm, module, database.

Cách làm: công cụ dùng nguyên các hàm của MVP `archcheck.py` (quét trước, quét kế thừa, agent kiểm + chạy lại, lọc bằng chứng), chỉ khác là danh sách class lấy từ hai đầu mũi tên. Mỗi repo 5 lượt. Luật và SHA-256 của 9 file chốt trước khi chạy, kiểm lại sau: 9/9 khớp.

Phân loại mũi tên theo Spoon (không dùng agent):

| Nhóm | apollo | spring-boot-admin | mall | Tổng |
|---|---|---|---|---|
| S: Spoon có A → B | 36 | 34 | 38 | 108 |
| R: chỉ có B → A (ngược chiều) | 10 | 11 | 6 | 27 |
| N có tên B trong code A (nghi Spoon sót) | 2 | 3 | 1 | 6 |
| U: không Spoon, không tham chiếu, không qua kế thừa | 34 | 44 | 23 | 101 |

Kết quả theo luật chốt trước:

| Chỉ số | Kết quả | Ngưỡng |
|---|---|---|
| Mũi tên U (không căn cứ theo Spoon) | 101/243 = 41.6% (Wilson 35.5–47.8%) | ≥ 3% ✅ |
| Bỏ nhầm mũi tên S | 0/540 lượt | ≤ 2% ✅ |
| Mũi tên U không nằm ở nhóm trực tiếp | 429/505 lượt = 85.0% | ≥ 80% ✅ |
| Lượt lỗi | 0/15 | ≤ 2 ✅ |

Đọc các dấu tick thế nào: theo luật là đạt, nhưng luật đo chưa đúng thứ cần đo.
- Ngưỡng 3% chỉ là điều kiện để có cái mà đo, gần như chắc chắn đạt.
- Bỏ nhầm 0/540 phần lớn được bảo đảm bởi thiết kế: mũi tên S thường có tên class đích trong code nên bước quét trước giữ luôn. Phần thật sự kiểm được chỉ có 1 mũi tên S không có tham chiếu tên.
- Nhóm U được định nghĩa theo phụ thuộc code tĩnh, nhưng phân tích sau cho thấy nhiều mũi tên U là quan hệ có thật khi chạy (bảng dưới). Vì vậy 85% "gỡ được" có lẫn cả việc công cụ bỏ mũi tên đúng theo nghĩa runtime.

Phân tích sau khi thấy kết quả (chỉ để đọc, không đổi luật): 101 mũi tên U gồm những gì, theo đồ thị Spoon:

| Loại | Số mũi tên | Công cụ xử lý (gộp 5 lượt) |
|---|---|---|
| Qua interface hoặc lớp cha của B (DI, đa hình), ví dụ `OmsOrderController -> OmsOrderServiceImpl`: controller gọi interface, bản `Impl` được inject | 34 | giữ trực tiếp 59, giữ gián tiếp 37, bỏ 74 |
| A là interface/abstract, bản cài đặt của A mới dùng B, ví dụ `UmsMemberService -> JwtTokenUtil` | 11 | giữ trực tiếp 12, bỏ 43 |
| Hai bước (A → X → B) | 4 | bỏ 20 |
| Ngược chiều, qua interface hoặc hai bước | 12 | bỏ 60 |
| Không có đường nào trong Spoon | 40 | bỏ 188, giữ gián tiếp 7, giữ trực tiếp 5 |

Kiểm tay 12 mũi tên trong nhóm "không có đường nào":

| Mũi tên | Đọc code thấy | Loại |
|---|---|---|
| sba `StatusUpdater -> InstanceRegistry` | `StatusUpdater` dùng `InstanceRepository` (dòng 59) | Sai: nhầm class tên gần giống |
| apollo `ConsumerPermissionValidator -> RolePermissionService` | Dùng `ConsumerRolePermissionService` (dòng 36) | Sai: nhầm class tên gần giống |
| apollo `ConfigController -> WatchKeysUtil` | Hai class không nhắc nhau | Sai |
| sba `InstanceRegistry -> StatusUpdater` | Không nhắc nhau; nối qua sự kiện | Sai ở mức class |
| apollo `InstanceConfig -> Instance`, mall `PmsProduct -> PmsBrand` | Chỉ có field `instanceId`, `brandId` | Quan hệ dữ liệu qua id |
| apollo `AdminServiceAPI -> AdminServiceApplication` | Portal gọi admin service qua HTTP | Quan hệ giữa service |
| apollo `Release -> ReleaseMessage` | Hai entity không nhắc nhau | Luồng nghiệp vụ |
| sba `CompositeNotifier -> SlackNotifier` | Nhận `List<Notifier>` khi chạy | Inject qua danh sách |
| sba `ClientProperties -> ApplicationRegistrator`, `EndpointDetector -> InstanceWebClient`, mall `OmsPortalOrderServiceImpl -> OmsPromotionServiceImpl` | Hai class không nhắc nhau | Chưa rõ |

Kết luận:
- ✅ Lần đầu có số đo trên sơ đồ do công cụ thật sinh ra. Công cụ không bỏ nhầm mũi tên có thật nào và bỏ 94% lượt (188/200) của nhóm "không có đường nào".
- ✅ Có mũi tên sai thật trên sơ đồ DeepWiki, ví dụ nhầm sang class tên gần giống. Đây là bằng chứng đo được đầu tiên cho nhu cầu "sơ đồ AI vẽ sai" (PROPOSAL Mục 1.5). Khoảng 4/12 mũi tên kiểm tay sai rõ; mẫu nhỏ, chưa suy ra tỉ lệ.
- 📝 41.6% không có nghĩa là 41.6% mũi tên bịa. Sơ đồ DeepWiki trộn nhiều loại quan hệ: phụ thuộc code, DI, dữ liệu qua id, HTTP, sự kiện. Chia "có / không" theo phụ thuộc code không đủ.
- 📝 Chỗ yếu của công cụ: với mũi tên qua interface, công cụ lúc giữ lúc bỏ (giữ 96/170 lượt). Sản phẩm cần chốt quy ước cho mũi tên tới bản `Impl` của interface; nhóm chưa quyết định.
- 📝 Muốn lần đo sau có ý nghĩa: chốt quy ước trên; gán nhãn tay 101 mũi tên U thành sai thật / quan hệ ở mức khác / đúng khi chạy (có người thứ hai kiểm); đặt luật trên nhóm sai thật; đo trên dữ liệu mới.
- Giới hạn: 3 repo, khoảng 7% sơ đồ; DeepWiki không cho biết commit đã lập chỉ mục; nhãn Spoon là phân tích tĩnh; phân tích loại U viết sau khi thấy kết quả.
- Chi phí: $4.90.

### TN15. Gán nhãn tay 101 mũi tên DeepWiki "không căn cứ"

Câu hỏi: TN14 cho thấy nhóm U (mũi tên Spoon không có, script tìm tên không thấy) lẫn cả quan hệ có thật khi chạy. Trong 101 mũi tên đó, bao nhiêu mũi tên đúng, bao nhiêu sai, và công cụ xử lý từng loại thế nào? Đây cũng là vùng mà script tĩnh không làm được.

Cách làm:
- Hướng dẫn nhãn viết và đóng băng (SHA-256) trước khi đọc code của mũi tên nào. Câu hỏi cho mỗi mũi tên: khi hệ thống chạy với cấu hình mặc định, A có gọi hoặc dùng B không, và theo đường nào.
- Người gán: Claude, bản nháp. Mỗi nhãn kèm bằng chứng `file:dòng` và một câu lý do. Không mở output công cụ trong lúc gán (đã thấy kết quả gộp của TN14 trước đó).
- Chấm lại 15 lượt chạy có sẵn của TN14, không gọi agent mới ($0). So thêm với hai baseline script: script tìm tên (quét trước + kế thừa) và script nâng cao dò đường qua interface trong đồ thị Spoon.

Nhãn:

| Nhãn | Nghĩa | Số mũi tên |
|---|---|---|
| D | Code A có nhắc B, bước tìm tên bỏ sót (inner class, interface cha) | 2 |
| I | Qua interface/lớp cha, bản cài đặt duy nhất (ví dụ `OmsOrderController -> OmsOrderServiceImpl`) | 13 |
| K | Qua danh sách, đăng ký listener (ví dụ `ReleaseMessageScanner` nhận listener qua `addMessageListener`) | 7 |
| M | A là interface; bản cài đặt của A dùng B | 8 |
| I2 | Một trong nhiều bản cài đặt, hoặc chỉ khi bật cấu hình | 9 |
| G | Qua class trung gian | 8 |
| L | Mức khác: dữ liệu qua id, HTTP giữa tiến trình, cấu hình, luồng sự kiện | 24 |
| N | Ngược chiều | 19 |
| W | Sai: không có quan hệ | 11 |

Trong 11 mũi tên W, 5 là nhầm sang class tên gần giống hoặc class anh em, ví dụ `StatusUpdater` và `InfoUpdater` dùng `InstanceRepository` chứ không dùng `InstanceRegistry`.

Kết quả (quy ước runtime: đúng = D, I, K, M; không đúng = G, L, N, W; I2 báo riêng):

| Cách làm | Giữ đúng (30 mũi tên đúng) | Bỏ đúng (62 mũi tên không đúng) | Độ đúng |
|---|---|---|---|
| Script tìm tên | 0% | 100% | 67.4% |
| Script nâng cao (dò đường qua interface trong Spoon) | 90% | 81% | 83.7% |
| Công cụ, giữ trực tiếp hoặc gián tiếp (5 lượt) | 69% | 100% | 89.8% |
| Công cụ, chỉ nhóm trực tiếp | 47% | 100% | 82.6% |

| Nhãn | Công cụ giữ (lượt) | Mũi tên đổi kết luận giữa 5 lượt |
|---|---|---|
| I | 61/65 | 1/13 |
| K | 24/35 | 6/7 |
| M | 12/40 | 6/8 |
| D | 6/10 | 1/2 |
| I2 | 17/45 | 7/9 |
| G, L, N, W | 0/310 | 0/62 |

Sơ đồ DeepWiki sai bao nhiêu (243 mũi tên class → class, gộp TN14 và nhãn nháp): đúng theo phụ thuộc code 114 (47%), qua kế thừa 1, đúng khi chạy 30 (12%), tùy cấu hình 9 (4%), ngược chiều 46 (19%), mức khác 24 (10%), qua trung gian 8 (3%), **sai hẳn 11 (4.5%)**.

Kết luận:
- ✅ Ở vùng script tĩnh không thấy, công cụ không giữ sai mũi tên nào (0/310 lượt) và giữ đúng 69% lượt của mũi tên đúng khi chạy. Script tìm tên bỏ hết nhóm này.
- ✅ Mũi tên tới bản cài đặt duy nhất của interface (I) được công cụ giữ ổn định (61/65 lượt). Nếu nhóm chọn quy ước runtime, công cụ đã xử lý tốt loại này.
- 📝 Công cụ không ổn định ở mũi tên qua listener (K, 6/7 đổi kết luận) và qua bản cài đặt của A (M, 6/8).
- 📝 Script nâng cao nhầm 12 mũi tên ở phía giữ, phần lớn vì các entity cùng kế thừa `BaseEntity` bị coi là có quan hệ. Sửa luật này thì script có thể bắt kịp công cụ; sửa trên chính dữ liệu này là chỉnh cho vừa, nên chưa làm.
- Giới hạn: nhãn do Claude gán (cùng họ model với agent), chưa có người kiểm thứ hai; dữ liệu là dev (công cụ đã chạy trên đúng 101 mũi tên này); 3 repo Java/Spring; một số chỗ phân biệt L với W, G với K phải phán đoán. File nhãn có sẵn cột cho người kiểm thứ hai.
- Chi phí: $0.

### TN16. Pilot đặc tả ↔ code trên ArDoCo (MediaStore, TeaStore)

Câu hỏi: phần "đặc tả ngôn ngữ tự nhiên" của đề tài có đi tiếp được theo hướng bằng chứng không: tài liệu kiến trúc có câu khẳng định quan hệ nào mâu thuẫn với code không, agent có kiểm đúng các câu đó không, và LLM có tự rút được các câu đó không?

Dữ liệu: tài liệu kiến trúc (SAD) của MediaStore (37 câu) và TeaStore (43 câu) trong benchmark ArDoCo; bảng ánh xạ component → thư mục code của benchmark; đáp án quan hệ giữa component có bằng chứng do `build_gt` dựng từ 2026-12-23.

Cách làm: câu khẳng định rút tay theo luật viết trước (chỉ câu nêu rõ tên hai component; câu nói chung về "service instances" thì mở rộng ra từng service; câu ngầm ghi riêng, không chấm). Agent kiểm (prompt V0) 5 lượt mỗi dự án; LLM rút câu 3 lượt mỗi dự án, chỉ thấy văn bản. Luật và SHA-256 chốt trước khi chạy.

| Luật | Kết quả | Ngưỡng |
|---|---|---|
| R1: câu khẳng định mâu thuẫn với code | 1 | ≥ 1 ✅ |
| R2: agent khớp đáp án | 42/45 lượt = 93.3% | ≥ 80% ✅ |
| R3: LLM rút câu (recall so với danh sách tay) | 58.3% | ≥ 80% ❌ |

Kết luận theo luật: **chưa đạt**.
- ✅ Câu sai tìm được: SAD MediaStore câu 17, *"the MediaManagement component forwards these audio files from the TagWatermarking component to the user"*. Đáp án: không có quan hệ `MediaManagement -> TagWatermarking`. Agent bác 3/5 lượt, dẫn `ejbconfig.xml:40-49` (interface `IDownload` nối tới MediaAccess). Hai lượt còn lại ghi `conditional` vì cấu hình EJB có thể nối lại, nên mâu thuẫn là giữa tài liệu và cấu hình mặc định.
- 📝 Một lượt agent bỏ trống kết luận cho `MediaAccess -> DB` (F1 ở dạng nhỏ).
- ❌ R3 trượt chủ yếu do luật nhóm tự viết không khớp prompt: 5/6 câu khẳng định của TeaStore là câu mở rộng, còn prompt dặn chỉ tính câu nêu đủ tên hai component. Trên câu không mở rộng, LLM rút đúng 4/4 ở mọi lượt (chỉ để đọc).

| | MediaStore | TeaStore |
|---|---|---|
| Câu khẳng định quan hệ, nêu rõ tên | 3 quan hệ | 1 quan hệ + 5 mở rộng |
| Câu chỉ ngầm nói tới component | 4 | 6 |
| Quan hệ code có (đáp án) mà SAD không nhắc | 9/11 | 15/21 |

- 📝 Phát hiện chính: tài liệu nói về quan hệ rất ít, còn code có 24/32 quan hệ mà tài liệu không nhắc. Phần đặc tả hợp làm tính năng "đối chiếu tài liệu với sơ đồ có bằng chứng" (chỉ ra câu tài liệu sai và quan hệ tài liệu thiếu) hơn là một phương pháp có đánh giá riêng.
- Giới hạn: 2 dự án nhỏ, 9 câu khẳng định (5 mở rộng), 1 câu mâu thuẫn; luật rút câu viết sau khi đọc SAD một lần; người rút tay là Claude.
- Chi phí: $1.07.

### TN17. Agent phân loại bằng chứng, luật quyết định (2026-12-25)

Câu hỏi: ở TN15, công cụ đổi kết luận giữa các lượt ở mũi tên qua listener (K), qua bản cài đặt của A (M) và qua một trong nhiều bản cài đặt (I2). Agent dao động vì không tìm được bằng chứng, hay vì tìm được mà phán xét không nhất quán? Nếu là vế sau, tách việc "tìm và phân loại bằng chứng" (agent) khỏi việc "quyết định giữ/bỏ" (luật cố định) có làm kết luận ổn định không?

Bước 1, phân tích lại output của TN14 ($0): so dòng bằng chứng agent trích với dòng bằng chứng trong nhãn TN15 (lệch tối đa ±3 dòng).

| Nhãn | Thấy & giữ | Thấy nhưng bỏ | Không thấy & bỏ |
|---|---|---|---|
| I | 61 | 4 | 0 |
| K | 24 | 5 | 6 |
| M | 12 | 25 | 3 |
| I2 | 15 | 10 | 18 |

Ở K, M, I2, agent đã trích đúng dòng bằng chứng ở 91/120 lượt nhưng vẫn bỏ 40 lượt trong số đó. Ví dụ `UmsAdminService -> JwtTokenUtil`: cả 5 lượt trích `UmsAdminServiceImpl.java:48`, 2 lượt giữ ("bản cài đặt inject JwtTokenUtil"), 3 lượt bỏ ("interface không dùng, chỉ bản cài đặt dùng"). 6 lượt K "không thấy" đều rơi vào cùng một lượt (apollo lượt 1), là sót cả lượt như F1. Vậy lỗi chính là phán xét: quan hệ chưa có ngữ nghĩa rõ.

Bước 2, thí nghiệm: giữ nguyên pipeline của TN14 (quét trước, quét kế thừa, agent kiểm + chạy lại một lần, sonnet, 3 repo × 5 lượt), chỉ đổi bước agent. Agent không trả giữ/bỏ mà trả **loại kết nối**: `direct`, `via_abstraction` (A dùng interface T, B là bản cài đặt), `via_registration` (B được đăng ký vào A), `via_implementation` (bản cài đặt của A dùng B), `via_intermediate`, `reverse`, `other_level`, `none`, kèm điều kiện nếu không có ở cấu hình mặc định. Luật cố định: giữ 4 loại đầu, có điều kiện thì ghi `conditional`; còn lại bỏ. Prompt, luật và ngưỡng chốt trước bằng SHA-256.

| | TN14: agent tự phán | TN17: agent phân loại, luật quyết định |
|---|---|---|
| Giữ đúng (D, I, K, M) | 103/150 lượt (69%) | 145/150 (97%) |
| Giữ sai (G, L, N, W) | 0/310 | 0/310 |
| Độ đúng | 89.8% | 98.9% |
| K + M + I2 đổi kết luận giữa 5 lượt | 19/24 | 0/24 |

| Luật | Kết quả | Ngưỡng |
|---|---|---|
| K + M + I2 đổi kết luận | 0/24 | ≤ 9/24 ✅ |
| Giữ sai | 0/310 | ≤ 3/310 ✅ |
| Giữ đúng | 97% | ≥ 69% ✅ |

Loại agent trả về so với nhãn (gộp 5 lượt): I → `via_abstraction` 65/65; K → `via_registration` 35/35; M → `via_implementation` 40/40; I2 → `via_abstraction` 30, `via_registration` 15, cả 45/45 lượt ghi có điều kiện; G → `via_intermediate` 39/40; L → `other_level` 77, `none` 43; N → `reverse` 89/95; W → `none` 54/55.

Kết luận theo luật: **đạt**.
- ✅ Agent dao động ở vùng script không thấy chủ yếu vì phán xét, không phải vì không tìm được bằng chứng.
- ✅ Bằng chứng có **loại** (trực tiếp, qua bản cài đặt, qua đăng ký, có điều kiện) và kết luận tính từ loại theo luật cố định làm kết luận ổn định giữa các lượt, không tăng giữ sai, không cần thêm agent hay model.
- 📝 Agent ghi nhầm "có điều kiện" ở 13/140 lượt I, K, M chạy mặc định. 2 mũi tên D còn dao động (agent gọi là `via_intermediate` ở một số lượt).
- Giới hạn: **có thể vòng tròn**, vì danh sách loại bám theo hướng dẫn nhãn TN15 và nhãn do Claude (cùng họ model với agent) gán; cần người kiểm nhãn. Dữ liệu dev (đúng 101 mũi tên đã dùng để tìm ra vấn đề); cần chạy trên repo mới. Kết quả cho thấy ổn định và khớp quy ước runtime, không chứng minh quy ước đó đúng với người đọc sơ đồ.
- Dữ liệu và script: `kham-pha/loai-bang-chung/`.
- Chi phí: $5.56.

### TN18. TN17 trên 3 repo mới (tập test mức class, 2026-12-25)

Câu hỏi: kết quả TN17 có giữ trên dữ liệu chưa dùng không, và có hơn cách cũ (agent tự phán giữ/bỏ) không?

Dữ liệu:
- 3 repo Spring Boot chưa dùng ở thí nghiệm nào: eladmin (`c267ece`), PowerJob (`d92ad66`), novel (`7418b8f`). Sơ đồ DeepWiki lấy qua MCP, tách được 217 quan hệ class → class; Spoon chạy được trên cả ba.
- 141 quan hệ Spoon có (dùng để đo bỏ nhầm); 54 quan hệ script không thấy, gán nhãn trước khi chạy.
- **Gán mù:** hướng dẫn nhãn và danh sách quan hệ đóng băng SHA-256 trước; 3 agent Claude mới (mỗi repo một agent) không có ngữ cảnh các thí nghiệm trước, chỉ đọc hướng dẫn, danh sách và code; lúc gán chưa có output công cụ nào trên 3 repo. Kết quả: 26 đúng khi chạy (18 là M), 2 tùy cấu hình, 26 không đúng ở mức class (4 sai hẳn). Người gán tự đánh dấu 8 quan hệ khó.

Cách làm: hai cấu hình, mỗi cấu hình 3 repo × 5 lượt, sonnet. Cũ: bản sao runner TN14 (prompt `prompt_verify.txt`). Mới: bản sao runner TN17 (prompt `prompt_typed.txt`, SHA trùng TN17). Hai bản sao chỉ đổi đường dẫn vào/ra. PREREG, luật, script chấm chốt trước bằng SHA-256; kiểm lại sau khi chạy: khớp.

| | Script tìm tên | Cũ: agent tự phán | Mới: agent phân loại, luật quyết định |
|---|---|---|---|
| Giữ đúng (D, I, K, M) | 0% | 95/130 (73%) | 126/130 (97%) |
| Giữ sai (G, L, N, W) | 0 | 3/130 | 0/130 |
| Quan hệ D, I, K, M, I2 đổi kết luận giữa 5 lượt | — | 14/28 | 1/28 |
| Bỏ nhầm quan hệ Spoon có | — | 0/705 | 0/705 |

| Luật | Kết quả | Ngưỡng |
|---|---|---|
| Giữ sai | 0% | ≤ 3% ✅ |
| Giữ đúng | 97% | ≥ 80% ✅ |
| Đổi kết luận | 1/28 | ≤ 20% ✅ |
| Bỏ nhầm Spoon | 0/705 | ≤ 2% ✅ |
| Hơn cách cũ | +24 điểm giữ đúng; bớt 13 quan hệ đổi kết luận | ≥ 10 điểm hoặc ≥ 5 quan hệ ✅ |

Theo nhãn: M (18 quan hệ) cũ giữ 77/90, đổi kết luận 8/18; mới 90/90, 0/18. K (5): cũ 6/25, mới 21/25. I (2): cũ 7/10, mới 10/10. G (5): cũ giữ sai 3/25, mới 0/25.

Kết luận theo luật: **đạt**.
- ✅ Tách "agent tìm và phân loại bằng chứng" khỏi "luật quyết định" giữ được trên dữ liệu chưa dùng: đúng hơn, không giữ sai, gần như hết dao động giữa các lượt.
- ✅ Hai cấu hình cũng là một phép ablation: cùng agent, cùng bước quét; chỉ khác ai ra quyết định cuối.
- 📝 Chỗ cách mới khác nhãn đều rơi vào quan hệ người gán đã đánh dấu khó trước khi chạy: `LogAspect→SysLogService` (nhãn K; agent gọi là qua trung gian, bỏ 4/5 lượt) và hai lớp bọc generic của novel (nhãn I2; agent gọi là không có quan hệ). Lệch nằm ở ranh giới định nghĩa nhãn.
- Giới hạn: nhãn nháp do Claude (gán mù nhưng cùng họ model với agent), cần thành viên nhóm kiểm, ưu tiên 8 quan hệ khó; 54 quan hệ, 3 repo, một model; chỉ mức class; phần lớn mức tăng đến từ nhóm M.
- Dữ liệu và script: `kham-pha/benchmark/` (thiết kế, nhãn) và `kham-pha/benchmark/buoc-a/` (chạy, chấm).
- Chi phí: $7.06 (cũ $3.18, mới $3.88).

### TN19. Chuỗi kiểm chứng ở mức service (2026-12-25)

Câu hỏi: cách "agent phân loại loại kết nối, luật cố định quyết định" (TN17, TN18 ở mức class) có dùng được ở mức service không, và có hơn cách cũ (agent tự phán, prompt V0) không?

Dữ liệu:
- Đáp án do người gán: quan hệ có thật là cạnh GT của microSecEnD (tác giả dataset gán tay); quan hệ giả là cặp service không có quan hệ ở cả hai chiều (dựng ở TN02, TN09).
- Dev: 5 app của TN02; thư mục làm việc có app và repo config riêng. 147 quan hệ (132 thật, 15 giả).
- Test: 8 app của TN09; thư mục làm việc là bản code gốc nguyên vẹn. 215 quan hệ (189 thật, 26 giả).
- Loại trừ chốt trước: 18 quan hệ có node `user` bị gán thư mục (lỗi ánh xạ đã biết).

Cách làm: cũ dùng prompt V0; mới dùng prompt trả loại kết nối mức service (`service_call`, `gateway_route`, `infrastructure`, `datastore`, `messaging`, `external`, `implicit`, `reverse`, `none`, `no_code`). Luật giữ 6 loại đầu; `implicit` là ngầm định, không tính là đã kiểm chứng. Cả hai: một lần gọi + một lần hỏi lại quan hệ chưa trả lời, sonnet, 13 app × 5 lượt mỗi cấu hình. PREREG, luật, dữ liệu, script chấm chốt trước bằng SHA-256; kiểm lại sau khi chạy: khớp.

| | Dev cũ | Dev mới | Test cũ | Test mới |
|---|---|---|---|---|
| Giữ đúng | 602/660 (91.2%) | 627/660 (95.0%) | 747/945 (79.0%) | 728/945 (77.0%) |
| Giữ sai | 1/75 | 10/75 | 10/130 | 18/130 |
| Quan hệ thật đổi kết luận giữa 5 lượt | 14/132 | 4/132 | 23/189 | 2/189 |

| Luật (cấu hình mới) | Dev | Test |
|---|---|---|
| Giữ sai ≤ 5% | 13.3% ❌ | 13.8% ❌ |
| Giữ đúng ≥ 85% | 95.0% ✅ | 77.0% ❌ |
| Đổi kết luận ≤ 15% | 3% ✅ | 1% ✅ |
| Hơn cũ | ✅ | ✅ |

Kết luận theo luật: **không đạt** ở cả dev và test.
- ✅ Độ ổn định giữ được ở mức service: số quan hệ đổi kết luận giảm 14 → 4 (dev) và 23 → 2 (test).
- ❌ Giữ sai tăng, chủ yếu do quan hệ qua message broker: prompt cho phép "A tới B qua broker", agent giữ ổn định các cặp như `reminder→mailer` (cùng Kafka topic `todo-mail`), `config_server→zipkin_server`, `turbine→card_statement_composite` (qua RabbitMQ). GT vẽ broker là node riêng nên các cặp này được dựng làm quan hệ giả; phần lớn không phải bịa mà lệch quy ước của dataset. `admin_server→discovery_server` bị cả hai cấu hình giữ 5/5; TN09 đã nghi GT thiếu cạnh này.
- ❌ Giữ đúng trên test giảm vì hai nhóm (phân tích sau khi thấy kết quả, chỉ để đọc): `implicit` 82 lượt (admin server, Weave Scope thấy service qua Eureka hoặc Docker socket, không file nào nêu tên; nếu tính vào thì giữ đúng 85.7%), và `reverse` 52 lượt (ví dụ `config_server→customers_service`, `zookeeper→kafka`). microSecEnD là dataset sơ đồ luồng dữ liệu (dựng cho Code2DFD): chiều cạnh là chiều dữ liệu chảy, ngược với quy ước "A phụ thuộc B" của prompt.
- **Failure case F6** (ghi vào bảng failure case của tổng hợp, mục 3.4 và 8.1): phương pháp đạt ở mức class lệch quy ước quan hệ khi đưa lên mức service. Hướng xử lý: luật quy ước cấu hình được (phụ thuộc hoặc luồng dữ liệu), vì agent chỉ trả loại và chiều, còn luật mới quyết định.
- 📝 Ở mức service, phần lớn lỗi nằm ở quy ước của quan hệ (chiều phụ thuộc hay chiều dữ liệu; broker có là node riêng; "thấy qua discovery" có tính không), không nằm ở khâu tìm bằng chứng. Cách mới làm lộ lệch quy ước này vì nó gán loại và chiều nhất quán.
- Không sửa prompt hay luật trên tập test này. Muốn đo lại: chốt quy ước (dependency hay data flow, broker), thử trên dev, chạy trên 4 app microSecEnD có GT chưa dùng (ewolff/microservice, ewolff/microservice-kafka, georgwittberger, koushikkothagal).
- Giới hạn: quan hệ giả ít (15 và 26); một model; phân tích nguyên nhân dựa trên lý do agent ghi, chưa kiểm tay từng quan hệ; dev và test đã dùng ở thí nghiệm trước (điều kiện khác).
- Dữ liệu và script: `kham-pha/benchmark/buoc-b/`.
- Chi phí: $21.13.

### TN20. Thăm dò mức component (module Maven, 2026-12-25)

Câu hỏi: ở mức component, quan hệ trong sơ đồ DeepWiki có kiểm được bằng cách gom quan hệ class lên module không, và có lệch quy ước như F6 không?

Cách làm (thăm dò, không có luật chốt trước, không dùng LLM):
- Tách quan hệ trong khối `flowchart`/`graph` của wiki DeepWiki 6 repo (hàm tách của TN14), giữ quan hệ mà hai đầu khớp chặt tên module Maven. novel chỉ có 1 module nên không có quan hệ loại này. Còn 89 quan hệ ở 5 repo (apollo 32, spring-boot-admin 13, mall 11, eladmin 7, PowerJob 26).
- Đáp án bằng máy: A → B có nếu có class trong A phụ thuộc class trong B theo Spoon (file → thư mục `pom.xml` gần nhất); đọc thêm khai báo dependency và `<modules>` trong `pom.xml`.
- Xếp mỗi quan hệ theo bằng chứng dò được: code > pom > chứa > ngược chiều > không thấy.

| Loại bằng chứng | Số quan hệ | Ví dụ |
|---|---|---|
| Code: có class của A dùng class của B | 27 (30%) | `mall-admin → mall-mbg` |
| Pom: A khai báo dependency B, không class nào dùng | 16 (18%) | `spring-boot-admin-starter-server → spring-boot-admin-server` |
| Chứa: B là module con của A | 7 (8%) | `spring-boot-admin-samples → spring-boot-admin-sample-eureka` |
| Ngược chiều: B dùng A | 24 (27%) | `powerjob-server-persistence → powerjob-server-core` |
| Không thấy bằng máy | 15 (17%) | `apollo-portal → apollo-adminservice` (HTTP), `apollo-biz → apollo-audit` (pom cha) |

Kết luận (thăm dò):
- 📝 Chỉ kiểm theo code thì 70% quan hệ module của DeepWiki bị coi là không căn cứ, và kết luận đó phần lớn sai. Sơ đồ module trộn ít nhất 5 kiểu quan hệ: phụ thuộc code, phụ thuộc build, quan hệ chứa, chiều ngược, quan hệ lúc chạy.
- ✅ Gom bằng máy (code, pom, chứa) có bằng chứng cho 50/89 quan hệ (56%), không cần agent. Phần còn lại là chỗ cần agent phân loại và luật quy ước.
- 📝 Cùng bài toán với F6 ở mức khác: chiều và nghĩa của quan hệ không thống nhất giữa các nguồn ở cả ba mức đã thử (class: 19% quan hệ DeepWiki ngược chiều, TN15; component: 27%; service: GT là luồng dữ liệu, TN19).
- Giới hạn: không có luật chốt trước; 89 quan hệ, 5 repo; chỉ khớp tên module chặt; đáp án code dựa vào Spoon; chưa đọc tay các quan hệ "không thấy". Muốn thành kết quả: chốt quy ước mức component, viết PREREG, chạy agent phân loại cho 39 quan hệ còn lại.
- Dữ liệu và script: `kham-pha/benchmark/component/`.
- Chi phí: $0.

### TN21. Mức component theo cách TN18 (4 repo mới, 2026-12-25)

Câu hỏi: ở mức component (module Maven), cách "bằng chứng máy + agent phân loại phần còn lại + luật quyết định" có kiểm quan hệ trong sơ đồ DeepWiki đúng và ổn định không, và có hơn chỉ kiểm theo code và agent một mình không?

Dữ liệu:
- 4 repo chưa dùng ở thí nghiệm nào: Sentinel `a3f40ba`, JeecgBoot `909c804`, mall-swarm `04c442f`, xxl-job `693d276`. Sơ đồ DeepWiki qua MCP (nacos, seata bị DeepWiki giới hạn tần suất, không lấy được). 152 quan hệ module → module.
- **Quy ước chốt trước khi xem dữ liệu** (sơ đồ phụ thuộc cho lập trình viên): A → B đúng khi A dùng B qua code (Spoon), dependency trong pom, qua module con của B, hoặc gọi lúc chạy có nêu B; quan hệ chứa (cha → con), chiều ngược, không thấy là sai.
- Đáp án: máy thấy A dùng B → đúng (61); module A không có code và máy không thấy đường nào → sai (63, trong đó 61 là quan hệ chứa); 28 quan hệ còn lại (A có code, máy không thấy) **gán mù** bởi 3 agent mới không có ngữ cảnh: 16 R, 2 C (đúng); 5 N, 4 P, 1 W (sai).

Cách làm: agent một mình dùng prompt V0 trên mọi quan hệ; cách mới dùng bằng chứng máy, còn phần A có code mà máy không thấy thì agent trả loại (`runtime_call`, `code_or_build`, `reverse`, `containment`, `none`), luật giữ hai loại đầu. Mỗi cấu hình 4 repo × 5 lượt, sonnet. Quy ước, nhãn, PREREG, script chấm chốt trước bằng SHA-256; kiểm lại sau khi chạy: khớp.

| | Chỉ theo code | Gom bằng máy | Agent một mình (V0) | Mới |
|---|---|---|---|---|
| Giữ đúng (79 quan hệ đúng) | 62.0% | 77.2% | 91.9% | 96.7% |
| Giữ sai (73 quan hệ sai) | 0% | 0% | 82.2% | 1.4% |
| Độ đúng | 80.3% | 88.2% | 56.3% | 97.6% |
| Đổi kết luận giữa 5 lượt | — | — | 9/152 | 2/152 |

| Luật | Kết quả | Ngưỡng |
|---|---|---|
| Giữ sai | 1.4% | ≤ 5% ✅ |
| Giữ đúng | 96.7% | ≥ 85% ✅ |
| Đổi kết luận | 2/152 | ≤ 10% ✅ |
| Độ đúng hơn agent một mình và chỉ theo code | +41.3 và +17.3 điểm | ≥ 5 điểm ✅ |

Riêng 28 quan hệ gán mù: agent một mình giữ đúng 64.4%, giữ sai 4/50, độ đúng 74.3%, đổi kết luận 8/28; cách mới giữ đúng 85.6%, giữ sai 5/50, độ đúng 87.1%, đổi kết luận 2/28.

Kết luận theo luật: **đạt**.
- ✅ Mức component đạt trên tập test: đúng, ít giữ sai, ổn định; agent thêm 9.4 điểm so với gom bằng máy nhờ tìm quan hệ gọi lúc chạy (gateway route `lb://`, Feign, heartbeat HTTP tới dashboard).
- 📝 Khoảng cách lớn với agent một mình phần lớn do quy ước: 296/300 lượt giữ sai của nó là quan hệ chứa (agent coi `<modules>` của pom cha là phụ thuộc). Phép so công bằng là 28 quan hệ gán mù: cách mới đúng hơn 12.8 điểm và ổn định hơn, nhưng giữ sai nhỉnh hơn (5 so với 4 lượt; 10% nếu chỉ tính phần này).
- 📝 Phần máy đúng theo định nghĩa của quy ước, nên cách mới đúng ở phần này theo cách dựng.
- Giới hạn: nhãn gán mù do Claude (cùng họ model với agent), cần người kiểm; 4 repo, 152 quan hệ, một model; quy ước "phụ thuộc" là lựa chọn theo mục đích, DeepWiki có thể vẽ theo nghĩa cấu trúc module.
- Dữ liệu và script: `kham-pha/benchmark/component-test/`.
- Chi phí: $5.07.

## 4. Chi phí

Theo giá API, chạy bằng subscription Claude.

| Thí nghiệm | Chi phí |
|---|---|
| TN01 Sinh sơ đồ class | $1.13 |
| TN02 Bằng chứng ngoài repo | $2.09 |
| TN03 Cập nhật theo commit | $1.89 |
| TN04 F1, F2 (20 lần + chạy lại) | $15.30 + $1.46 |
| TN05 F3, F4, F5 (phần mới) | $10.72 |
| TN06 Cơ chế chặn F3, F4, F5 | $9.93 |
| TN07 Tập test F1, F2, F5 | $22.89 |
| TN08 Kiểm qua import | $0 |
| TN09 Tập test F3 | $17.82 |
| TN10 Đi sâu F2 | $0 |
| TN11 Đi sâu F4 | $5.41 |
| TN12 Đi sâu F3 | $7.01 |
| TN13 MVP (tập test $1.89, chạy lặp dev $1.58, chạy thử khoảng $0.4) | khoảng $3.87 |
| TN14 Sơ đồ DeepWiki | $4.90 |
| TN15 Nhãn tay DeepWiki | $0 |
| TN16 Pilot đặc tả ArDoCo | $1.07 |
| TN17 Agent phân loại bằng chứng | $5.56 |
| TN18 TN17 trên 3 repo mới | $7.06 |
| TN19 Mức service | $21.13 |
| TN20 Thăm dò mức component | $0 |
| TN21 Mức component | $5.07 |
| Tổng | khoảng $144.4 |

Chi phí đơn vị cho sản phẩm: một lượt MVP trên một package tốn $0.03–0.16 và chạy dưới 1 phút; kiểm một sơ đồ lớn 250 quan hệ bằng agent tốn khoảng $0.68–1.13 (tập dev) đến $0.8–1.3 (tập test) ở lần bình thường.

## 5. Giới hạn chung

- Chỉ Java/Spring, chỉ model Sonnet.
- Nhãn Spoon và các bộ quét là phân tích tĩnh, khớp theo tên class.
- Phần lớn sơ đồ là sơ đồ cài lỗi, không phải sơ đồ người vẽ.
- Chưa có người kiểm thứ hai cho nhãn và các phát hiện kiểm tay.
- Tỉ lệ sót âm thầm khác mạnh theo repo (spring-boot-admin 0/5, apollo và JabRef 4/5); tỉ lệ đi tắt ở tập test (10/20) cao hơn nhiều tập dev (2/20), nguyên nhân chưa rõ.
- Một số tập nhỏ: 6 cạnh ngầm định (F3), 1 quan hệ có điều kiện ngoài Java (F4).
- Khoảng tin cậy Wilson 95% sơ bộ: lần sót âm thầm ở tập test 10/20 nằm trong 30–70%; cơ chế cứu 9/10 nằm trong 60–98%; quan hệ bịa 85/864 nằm trong 8–12%. Các lần chạy cùng sơ đồ không độc lập hẳn nên đây là khoảng lạc quan.

## 6. Dữ liệu thô

Mỗi thí nghiệm có một thư mục trong `kham-pha/` của repo nghiên cứu, gồm README, script tạo đầu vào, prompt, script chấm, output thô của từng lần chạy và file `prereg_sha256.txt` (mã SHA-256 đóng băng trước khi chạy):

| TN | Thư mục |
|---|---|
| 01 | `kham-pha/sinh-so-do-class/` |
| 02 | `kham-pha/bang-chung-ngoai-repo/` |
| 03 | `kham-pha/cap-nhat-so-do-pr/` |
| 04 | `kham-pha/di-sau-f1-f2/` |
| 05 | `kham-pha/di-sau-f3-f5/` |
| 06 | `kham-pha/chan-f3-f5/` |
| 07 | `kham-pha/tap-test/` |
| 08 | `kham-pha/kiem-qua-import/` |
| 09 | `kham-pha/tap-test-f3/` |
| 10 | `kham-pha/di-sau-f2/` |
| 11 | `kham-pha/di-sau-f4/` |
| 12 | `kham-pha/f3-gateway/` |
| 13 | `kham-pha/mvp-nho/`, `kham-pha/mvp-nho/tap-test/` |
| 14 | `kham-pha/so-do-deepwiki/` (wiki DeepWiki, bản code và output Spoon ở `artifacts/deepwiki_*`, không commit) |
| 15 | `kham-pha/nhan-tay-deepwiki/` (`nhan.csv` có cột cho người kiểm thứ hai) |
| 16 | `kham-pha/dac-ta-ardoco/` |

Bằng chứng của TN00 (trước ngày 2026-12-24) nằm ở `luu-tru/architecture-recovery/`.
