# Tổng hợp domain sơ đồ kiến trúc: đã tìm ra gì (cập nhật 2026-12-24, có mục 8 kết luận)

[← Trang chính](../RESEARCH_CONTEXT.md)

Trang này gom mọi kết quả của domain sơ đồ kiến trúc, từ lúc khảo sát tới các thí nghiệm mới nhất. Mỗi phát hiện ghi một lần, kèm link tới kết quả gốc. Bằng chứng gốc trước ngày 2026-12-24 nằm ở [luu-tru/architecture-recovery/](../luu-tru/architecture-recovery/00-tom-tat.md) (không sửa). Các thí nghiệm từ 2026-12-24 nằm trong `kham-pha/`.

Mức chắc chắn: **kiểm tay** = đã mở code xem từng trường hợp; **tự động** = đo bằng script, chưa có người thứ hai kiểm; **n = 1** = mỗi cấu hình chạy một lần.

Thuật ngữ: quan hệ A → B nghĩa là A gọi, dùng hoặc đọc/ghi B. **Kiểm** một quan hệ là tìm dòng code chứng minh nó. **V0** là Claude Code (sonnet, chỉ Read/Grep/Glob) tự đọc code để kiểm sơ đồ. **build_gt** là bộ kiểm deterministic của nhóm, không dùng LLM.

## 1. Đề tài và câu hỏi

- Đề tài đã đăng ký (2026-11-05): *Hệ thống đa tác tử có kiểm chứng bằng bằng chứng để sinh và đánh giá sơ đồ kiến trúc phần mềm từ mã nguồn và đặc tả ngôn ngữ tự nhiên.*
- Câu hỏi xuyên suốt, theo lời giảng viên ngày 30/10 ("tìm ra case nó fail, để từ đó tạo giải pháp"): sơ đồ kiến trúc do LLM sinh sai ở đâu, công cụ hiện có gãy ở đâu, và agent mạnh nhất hiện nay còn hỏng ở đâu.

## 2. Hành trình

| Ngày | Giai đoạn | Kết quả chính |
|---|---|---|
| 2026-12-11 | Khảo sát Repository Understanding | Khép lại; nhánh "Architecture & Evolution" được chọn để đào sâu ([lưu trữ](../luu-tru/repository-understanding/00-tom-tat.md)) |
| 2026-12-23 | WP01–WP03: tài liệu, audit công cụ, dữ liệu | Ma trận 34 công trình; chạy lại 12 artifact; làm sạch microSecEnD; dựng đáp án có bằng chứng; Gate 1, 2 GO; WP03 Conditional |
| 2026-12-23 | Baseline và tìm chỗ gãy | B1, B2, CIAO, Code2DFD trên repo nhỏ và lớn; chấm lại 540 sơ đồ của luận văn Dokovic; bộ kiểm Spring Cloud; prototype agent + bộ kiểm |
| 2026-12-23 → 24 | V0: agent kiểm sơ đồ | Đúng 97–99% ở mức service, class, sơ đồ lớn, 6 repo |
| 2026-12-24 | Quay lại domain: 3 ngách | Sinh sơ đồ class, bằng chứng ngoài repo, cập nhật theo commit: đều gần trần |
| 2026-12-24 | Đi sâu F3, F4, F5 (mỗi cấu hình 5 lần) và đo cơ chế chặn | Cả ba lặp lại có hệ thống; chặn được F3, F5; cơ chế cho F4 không cải thiện ([di-sau-f3-f5](di-sau-f3-f5/README.md), [chan-f3-f5](chan-f3-f5/README.md)) |
| 2026-12-24 | Đi sâu failure case F1, F2 (20 lần chạy) và đo cơ chế chặn | F1: 2/20 lần đi tắt; F2: lặp lại có hệ thống ở apollo; cơ chế chặn: 94.39% → 97.61%, +9.5% chi phí, tập dev ([di-sau-f1-f2](di-sau-f1-f2/README.md)) |
| 2026-12-24 | Tập test cho cơ chế chặn F1, F2, F5 (dữ liệu mới, luật chốt trước) | Baseline hỏng 10/20 lần; cơ chế 83.58% → 97.20%, cứu 9/10; F5 đạt. Theo luật: thu hẹp claim ([tap-test](tap-test/README.md)) |
| 2026-12-24 | Mở rộng phép kiểm chỉ qua import | Mức class 77.7–79.8%, sót 381/422 quan hệ cùng package; giữa service 0/137 ([kiem-qua-import](kiem-qua-import/README.md)) |
| 2026-12-24 | Tập test F3 (8 app mới, config tách ra) | F3 tái lập; cơ chế tải config và unknown đều không đạt luật ([tap-test-f3](tap-test-f3/README.md)) |
| 2026-12-24 | Đi sâu F2 (phân tích lại 40 lần chạy, $0) | F2 là lỗi riêng: cùng package sót gấp 21 lần khác package ở lần bình thường; quét trước chặn hết ([di-sau-f2](di-sau-f2/README.md)) |
| 2026-12-24 | Đi sâu F4 (định nghĩa, quét 20 repo, đo V0 10 lần) | Agent ghi đúng conditional 86.6% với điều kiện bằng annotation; F4 thu hẹp về điều kiện ngoài Java ([di-sau-f4](di-sau-f4/README.md)) |
| 2026-12-24 | Đi sâu F3 (quét gateway, đối chiếu, trạng thái implicit) | F3 dạng 2 là quan hệ ngầm định qua gateway; `implicit` 30/30; luật không đạt do 1 nhãn sai ([f3-gateway](f3-gateway/README.md)) |
| 2026-12-24 | MVP nhỏ: ghép sinh, quét trước, quét kế thừa, agent kiểm, lọc thành một lệnh | Chạy được cả chế độ sinh (có `--spec`) lẫn đánh giá; dev 20 lượt; **tập test** 4 package mới × 5 lần, luật chốt trước: **đạt**, bỏ nhầm 0/478, không quan hệ trực tiếp nào thiếu dấu vết, $1.89 ([mvp-nho](mvp-nho/README.md), [tập test](mvp-nho/tap-test/README.md)) |
| 2026-12-24 | Chạy MVP trên sơ đồ DeepWiki (sơ đồ người dùng phàn nàn) | 3 repo, 243 mũi tên class → class, 5 lượt, luật chốt trước: **đạt** (bỏ nhầm 0/540, gỡ 85% mũi tên không căn cứ). 41.6% mũi tên không có căn cứ theo Spoon, nhưng phần lớn là quan hệ qua interface, dữ liệu, HTTP; sai thật (nhầm class tên gần giống) có nhưng tỉ lệ chưa đo; công cụ không nhất quán với mũi tên qua interface ([so-do-deepwiki](so-do-deepwiki/README.md)) |
| 2026-12-24 | Gán nhãn tay 101 mũi tên DeepWiki "không căn cứ" (bản nháp, Claude gán) | 30 đúng khi chạy (qua interface, listener, bản cài đặt), 9 tùy cấu hình, 62 không đúng ở mức class (11 sai hẳn, 19 ngược chiều, 24 mức khác, 8 qua trung gian). Công cụ giữ sai 0/310 lượt, giữ đúng 69%; script tìm tên 0%, script dò interface 83.7% độ đúng so với công cụ 89.8%; công cụ không ổn định ở mũi tên qua listener (6/7) và bản cài đặt (6/8). Cần người kiểm thứ hai ([nhan-tay-deepwiki](nhan-tay-deepwiki/README.md)) |
| 2026-12-24 | Pilot đặc tả ↔ code (ArDoCo MediaStore, TeaStore) | Theo luật: **chưa đạt** (R3 rút câu 58.3%, do luật mở rộng không khớp prompt). Tìm được 1 câu SAD mâu thuẫn code (`MediaManagement -> TagWatermarking`); agent khớp đáp án 93.3%; SAD chỉ có 3 và 6 câu khẳng định quan hệ, còn code có 24/32 quan hệ mà SAD không nhắc ([dac-ta-ardoco](dac-ta-ardoco/README.md)) |

## 3. Đã tìm ra gì

### 3.1. Công cụ và LLM hiện có sai ở đâu

| Công cụ / cách làm | Sai ở đâu | Mức chắc chắn |
|---|---|---|
| **LLM sinh sơ đồ chỉ từ code** (540 sơ đồ C3 của luận văn Dokovic, 3 model) | Precision 0.705, recall 0.205; 314/388 quan hệ không có bằng chứng cũng không có đường gián tiếp (vẽ thêm). Có kết quả phân tích code (Spoon) thì lên 0.929 / 0.703 | Tự động, kiểm tay 4 mẫu ([nguồn](../luu-tru/architecture-recovery/pilot/ngoai-dokovic-c3/README.md)) |
| **Kiểm chỉ qua import** (kiểu Arrowproof, archproof) | 14/28 quan hệ trên sơ đồ chủ repo apollo, mall. Mở rộng: 8 sơ đồ class (2013 quan hệ) đúng 77.7% (dev) / 79.8% (test), sót gần hết quan hệ cùng package (381/422 quan hệ bị sót); 5 app microservice: 0/137 cạnh có thật được xác nhận | Con số 14/28 là pilot ban đầu, n = 1 ([nguồn](../luu-tru/architecture-recovery/pilot/kiem-so-do/README.md)). Kết luận chính lấy từ phần mở rộng: tự động, deterministic, 8 sơ đồ + 5 app ([kiem-qua-import](kiem-qua-import/README.md)) |
| **CIAO nguyên bản** | Trả tài liệu rỗng, không báo lỗi, ở 2/2 repo lớn (apollo 1.59M token, mall 561K, vượt ngưỡng 400K); $7–9 mỗi lượt | Kiểm tay ([apollo](../luu-tru/architecture-recovery/pilot/runs-dev-large/apollo/README.md), [mall](../luu-tru/architecture-recovery/pilot/runs-dev-large/mall/README.md)) |
| **Code2DFD** (không dùng LLM) | P/R 0.97 / 0.78 trên microSecEnD; sót 102 quan hệ: 33 ở repo config riêng, 35 trong repo qua URL ghép chuỗi, annotation, messaging | Tự động; tái lập đúng Table 4 của paper ([nguồn](../luu-tru/architecture-recovery/wp03/03-code2dfd-fn-va-tai-lap.md)) |
| **Agent đơn đời trước (B2)** | Khám phá nông, dừng sau 4–10 lượt; bỏ cả cụm ELK ở callista (recall 0.52) | B2: n = 1 ([pilot](../luu-tru/architecture-recovery/pilot/00-ket-qua-pilot.md)). Hiện tượng đi tắt, dừng sớm đã đo lặp lại với agent hiện tại (V0): hỏng 2/20 lần (dev), 10/20 lần (tập test, luật chốt trước) ([di-sau-f1-f2](di-sau-f1-f2/README.md), [tap-test](tap-test/README.md)) |
| **Bằng chứng LLM dẫn ra** (B1/B2, 328 trích dẫn) | 100% đúng file và dòng, nhưng 6.7% nói về sai thành phần, 2.7% không có dấu hiệu phụ thuộc | Tự động ([nguồn](../luu-tru/architecture-recovery/pilot/04-gt-kiem-chung.md)) |
| **ArchView, Code of Theseus** | Bước tóm tắt làm mất wiring trong `ejbconfig.xml` của MediaStore; LLM tự điền cấu hình sai | Kiểm tay ([nguồn](../luu-tru/architecture-recovery/pilot/06-artifact-subscription.md)) |
| **build_gt** | Precision cao, recall thấp với quan hệ không qua import; mall sót 25/150 | Tự động ([nguồn](../luu-tru/architecture-recovery/pilot/kiem-so-do/so-do-lon/README.md)) |
| **Bộ kiểm Spring Cloud** | Kết luận "có" đúng 15/15 mẫu; kết luận "không có" sót 5/10 mẫu; đọc `<exclusion>` thành dependency; gán nhầm node `user` | Kiểm mẫu ([nguồn](../luu-tru/architecture-recovery/spring-verifier/README.md)) |

### 3.2. Đáp án công bố và sơ đồ người vẽ cũng lệch code

| Nguồn | Lệch thế nào |
|---|---|
| Mô hình PCM của ArDoCo | Lệch code ở 4/4 dự án; recall 0.14–0.73 so với đáp án có bằng chứng |
| microSecEnD | 42% cặp phải đảo chiều theo quy ước "A gọi B"; 57/397 trace trỏ file không tồn tại |
| Audit của Code2UML | Ít nhất 63% quan hệ gắn "not_found" thật ra có trong code |
| R2ABench | Đổi LLM chấm điểm thì Edge F1 cùng sơ đồ đổi từ 0.12 lên 0.38 |
| Tài liệu kiến trúc JabRef | Code vi phạm 6/9 quy tắc; LLM bắt được 5/6 (kiểm mù, n = 1) |
| Sơ đồ chủ repo apollo, mall | apollo vẽ năm 2018, chỉ có Eureka; mall vẽ Logstash dù tính năng mặc định tắt |

Nguồn: [TOM-TAT-NHANH, mục 4.5](../luu-tru/architecture-recovery/TOM-TAT-NHANH.md).

### 3.3. Agent mạnh (V0) làm được gì

| Phép thử | Kết quả | Nguồn |
|---|---|---|
| Kiểm sơ đồ mức service (apollo, mall, 28 quan hệ) | 27/28 | [kiem-so-do](../luu-tru/architecture-recovery/pilot/kiem-so-do/README.md) |
| Kiểm sơ đồ mức class (4 sơ đồ Dokovic, 125 quan hệ) | 118/125, bằng build_gt; 7 chỗ lệch đều do quy ước; 183/185 trích dẫn là thật | [class](../luu-tru/architecture-recovery/pilot/kiem-so-do/class/README.md) |
| Ổn định qua 3 lần chạy | 0/153 quan hệ đổi kết luận. Ngoại lệ thấy sau đó: quan hệ có điều kiện theo profile ở apollo đổi qua lại 3/2 qua 5 lần (F4) | [bon-cho-ho](../luu-tru/architecture-recovery/pilot/kiem-so-do/bon-cho-ho/README.md) |
| Quy ước ghi vào prompt | Theo đúng 125/125 | như trên |
| Sơ đồ cài lỗi 250 quan hệ (apollo, mall, JabRef) | 97–99%; nhận nhầm 0/300 quan hệ cài sai (kể cả 120 đảo chiều) | [so-do-lon](../luu-tru/architecture-recovery/pilot/kiem-so-do/so-do-lon/README.md) |
| 4 sơ đồ lớn, 1013 quan hệ | V0 96.4% (97.4% với lần maven tốt); quét trước + agent 97.5% với 56% chi phí; chia nhỏ 97.6% với chi phí gấp 3 | như trên |
| **Sinh** sơ đồ class (4 package) | Liệt kê đủ: F1 0.934 (27/27 chỗ lệch nhãn có tên class đích trong code); sơ đồ cho tài liệu: precision 0.869 | [sinh-so-do-class](sinh-so-do-class/README.md) |
| Bằng chứng ở repo config riêng (5 app, 13 quan hệ) | Có repo config: tự tìm và trích dòng ở 4/5 app, bác đúng 20/20 cạnh giả | [bang-chung-ngoai-repo](bang-chung-ngoai-repo/README.md) |
| Cập nhật sơ đồ theo commit (apollo, 13 commit) | 37/37 thay đổi đúng, 0 thay đổi thừa, khoảng $0.15 mỗi commit | [cap-nhat-so-do-pr](cap-nhat-so-do-pr/README.md) |

### 3.4. Failure case của agent mạnh

Đây là những chỗ V0 hỏng thật, có ví dụ cụ thể. F1, F2 đã chạy lại 20 lần ([di-sau-f1-f2](di-sau-f1-f2/README.md)); F3–F5 mỗi cấu hình 5 lần ([di-sau-f3-f5](di-sau-f3-f5/README.md)).

| # | Failure case | Bằng chứng hiện có | Trạng thái |
|---|---|---|---|
| F1 | Đi tắt ở sơ đồ lớn, hai kiểu: (a) kết luận theo import mà không đọc, ghi "not verified" nhưng vẫn kết luận "not_supported"; (b) bỏ dở, chỉ trả lời một phần sơ đồ mà không báo | 2/20 lần chạy trên 4 sơ đồ lớn: apollo r4 sót 16 quan hệ có tham chiếu trực tiếp; mall r5 chỉ trả lời 10/250. Cả hai lần đều rẻ bất thường ($0.63, $0.16). Trước đó: maven 1/3 lần sót 9 | Tái lập được, hiếm (10%). Cơ chế chặn (quét trước + chạy lại có chọn lọc) đưa cả hai lần về mức bình thường, +9.5% chi phí (tập dev). **Tập test** (4 sơ đồ mới × 5 lần): hỏng 10/20 lần; cơ chế đóng băng đưa 83.58% → 97.20% (+15.7% chi phí), cứu 9/10 lần hỏng; lần còn lại thiếu 3 quan hệ vì lần chạy lại cũng đi tắt ([tap-test](tap-test/README.md)) |
| F2 | Sót quan hệ cùng package vì kết luận "No import" | apollo: sót cùng package 19/135 (14.1%) so với khác package 14/615 (2.3%); cùng quan hệ bị sót lặp lại (`SystemRoleManagerService->RoleInitializationService` 4/5 lần); cả 19 đều là quan hệ build_gt xác nhận được. JabRef, maven: không khác biệt | Có hệ thống, phụ thuộc repo. Quét trước chặn hết (tập dev). Tập test: không lặp lại rõ ngoài các lần hỏng của F1; sau quét trước còn 0–15 quan hệ cùng package bị sót ([tap-test](tap-test/README.md)). **Phân tích lại 40 lần chạy** (bỏ lần hỏng F1): cùng package sót 12/1396 (0.86%), khác package 1/2481 (0.04%), Fisher p = 0.00004; lỗi riêng, không phải biểu hiện của F1; nguyên nhân chính là kết luận theo import (6/12) ([di-sau-f2](di-sau-f2/README.md)) |
| F3 | Suy luận từ hành vi mặc định của framework thay cho bằng chứng, khi bằng chứng ở ngoài repo | 5 lần × 5 app: không có repo config thì nhận sai 4/75 cạnh giả, cả 4 là cùng `api_gateway->comments_webservice`; có repo config thì 0/75. 59/65 cạnh cần config được nói "có" mà không trích được bằng chứng trực tiếp ([di-sau-f3-f5](di-sau-f3-f5/README.md)) | Có hệ thống, cùng cạnh 4/5 lần. Cơ chế chặn (tập dev): tải repo config → 0/75 cạnh giả; kết luận `unknown` → 0/75 nhưng 10% cạnh khác thành unknown ([chan-f3-f5](chan-f3-f5/README.md)). **Tập test** (8 app mới, config tách ra, 5 lần): F3 tái lập (`zuul->service_b` 5/5, cũng là gateway); **cả hai cơ chế không đạt luật**: tải config 16 → 14 lần nhận cạnh giả, unknown 16 → 11; bỏ 2 cạnh nghi lỗi đáp án thì 6 → 4 và 6 → 1. Tải config tăng tỉ lệ cạnh cfg có trích file config từ 12% lên 84% ([tap-test-f3](tap-test-f3/README.md)). **Đi sâu** ([f3-gateway](f3-gateway/README.md)): F3 dạng 2 là **quan hệ ngầm định** (gateway tự route, không dòng nào nhắc service); bộ quét nhận ra 2/2 ca F3 thật; thêm lựa chọn `implicit` thì agent ghi đúng 30/30 (prompt gốc: chia đôi có/không), khai báo nói có 92.1%; theo luật **không đạt** (cạnh bị chặn 13.3% > 10%, 5/6 do nhãn bộ quét sai) |
| F4 | Quan hệ có điều kiện theo profile/chế độ build không được ghi "conditional" | apollo `AdminService->ConfigService`: 0/10 lần "conditional"; prompt gốc đổi qua lại (3 "có", 2 "không"). Kiểu bật bằng cờ cấu hình (mall Logstash): đúng 30/30 | Có hệ thống, nhưng mới 1 quan hệ kiểu profile. Cơ chế gợi ý điều kiện **không cải thiện**: bộ quét sót `-Dapollo_profile=` trong script build, và "mặc định" (trong code hay theo script build) chưa được định nghĩa. **Đi sâu** ([di-sau-f4](di-sau-f4/README.md)): định nghĩa mới (có điều kiện bất kể mặc định); quét 20 repo Spring thấy 29 class bị khóa ở 4 repo; trên 70 quan hệ điều kiện bằng annotation, V0 ghi conditional 86.6% (10 lần): **agent làm tốt** với annotation; F4 thu hẹp về điều kiện ngoài Java (script build, YAML, XML) |
| F5 | Thêm quan hệ "theo khái niệm" khi vẽ sơ đồ cho tài liệu | 5 lần × 4 package: 74/1205 (6.1%) quan hệ không có tham chiếu trực tiếp; cùng quan hệ lặp lại ≥ 3/5 lần; kiểm tay 6 quan hệ: file nguồn không nhắc class đích lần nào | Có hệ thống, phụ thuộc repo (apollo 0%, maven `project` khoảng 12%). Cơ chế chặn (tập dev): V0 kiểm lại sau khi sinh → còn 1/74, không gỡ nhầm; đồ thị tĩnh → 0/74 nhưng gỡ nhầm 72. **Tập test** (4 package mới × 5 lần): 85/864 (9.8%) không tham chiếu; G2 còn 4/85, gỡ nhầm 2/779; đạt luật đã chốt ([tap-test](tap-test/README.md)) |
| F6 | Ở mức service, phương pháp "agent phân loại, luật quyết định" (đạt ở mức class, TN18) lệch quy ước quan hệ của đáp án | 2026-12-25, dev 5 app + test 8 app microSecEnD, 5 lượt, đáp án do tác giả dataset gán: test giữ sai 18/130 (cách cũ 10/130), giữ đúng 77.0% (cũ 79.0%); đổi kết luận 23 → 2. Nguyên nhân (đọc sau): GT là luồng dữ liệu nên chiều ngược với phụ thuộc (52 lượt `reverse`); dataset vẽ broker là node riêng, agent nối thẳng A → B qua broker; 82 lượt `implicit` (thấy qua discovery/Docker socket) ([benchmark/buoc-b](benchmark/buoc-b/README.md)) | Không đạt luật chốt trước. Lỗi không nằm ở khâu tìm bằng chứng mà ở định nghĩa quan hệ. Hướng xử lý: luật quy ước cấu hình được (phụ thuộc hoặc luồng dữ liệu), kiểm trên 4 app microSecEnD chưa dùng |

### 3.5. Multi-agent

Không có bằng chứng multi-agent tốt hơn một agent:
- Code2UML: precision quan hệ 0.35 so với 0.671, đắt hơn khoảng 18 lần.
- Bài C4 agents (arXiv 2510.22787): single-agent tốt hơn, multi-agent tốn khoảng 12 lần token.
- Bài Anthropic giảng viên gửi ngày 31/10.
- Chia nhỏ sơ đồ cho nhiều lượt agent: ngang quét trước + agent, đắt gấp 3.

### 3.6. Nhu cầu và đối thủ

- Nhu cầu: người dùng GitDiagram, DeepWiki phàn nàn sơ đồ sai; khảo sát ICSA 2024 (n = 63): 64% coi tài liệu lỗi thời là vấn đề lớn.
- Đối thủ: Arrowproof, archproof, arch-drift (10–11/2026) kiểm sơ đồ qua import graph, chưa đánh giá có hệ thống.
- Bài gần nhất: El Outmani et al. (ICSA-C 2026, A27), registered report, chưa có kết quả, chưa đọc được toàn văn.
- Nguồn: [ma trận tài liệu](../luu-tru/architecture-recovery/wp01/01-ma-tran-tai-lieu.md).

### 3.7. Quan sát phụ

- Chỉ 10/~90 commit có sửa package `biz.service` của apollo làm đổi quan hệ nội bộ package.
- Prototype agent đề xuất + bộ kiểm duyệt (trước V0) sửa được 5/5 quan hệ có bằng chứng sai, nhưng không tìm được quan hệ bị thiếu (TeaStore đứng ở recall 0.76; [proto-huong3](../luu-tru/architecture-recovery/proto-huong3/README.md)).
- Phần lớn chỗ khác nhau giữa các cách kiểm là **quy ước** (exception có tính không, quan hệ gián tiếp qua interface có tính không), không phải đọc sai code.

## 4. Đang có trong tay

| Thứ | Ở đâu |
|---|---|
| Bộ kiểm `build_gt.py` (Java, Scala, Groovy, JS; dưới 1 giây) | [pilot/gt](../luu-tru/architecture-recovery/pilot/gt/build_gt.py) |
| Bộ kiểm Spring Cloud | [spring-verifier](../luu-tru/architecture-recovery/spring-verifier/README.md) |
| Prompt V0, cách quét trước + agent | [kiem-so-do](../luu-tru/architecture-recovery/pilot/kiem-so-do/README.md), [so-do-lon](../luu-tru/architecture-recovery/pilot/kiem-so-do/so-do-lon/README.md) |
| Spoon extractor của nhóm Dokovic (chạy riêng module, dưới 1 giây) | Dùng trong [cap-nhat-so-do-pr](cap-nhat-so-do-pr/find_commits.py) |
| Đáp án: 5 dự án ArDoCo, microSecEnD đã làm sạch (385 cặp), G-R2A, apollo, mall, nhãn Spoon cho maven, apollo, mall, JabRef; sơ đồ cài lỗi có kiểm soát | [WP03](../luu-tru/architecture-recovery/wp03/00-data-cards.md), [so-do-lon](../luu-tru/architecture-recovery/pilot/kiem-so-do/so-do-lon/README.md) |
| Quy ước chấm hai điểm (chặt R1–R2, theo quy ước R1–R8); tập dev/test đã chốt | [pilot/04](../luu-tru/architecture-recovery/pilot/04-gt-kiem-chung.md) |
| Cách đóng băng (SHA-256 trước khi chạy) và script chấm cho từng thí nghiệm | Thư mục của từng thí nghiệm |

## 5. Phạm vi rút ra được (ứng viên, chưa chốt)

Người dùng, nhóm và giảng viên quyết định. Dưới đây là phạm vi mà số liệu ở mục 3 ủng hộ.

**Claim ứng viên:** agent mạnh kiểm sơ đồ đúng 97–99%. Hệ thống của nhóm đưa mức đó vào một công cụ mà mọi quan hệ đều có bằng chứng đã kiểm, rẻ hơn agent đơn, chặn được các failure case F1–F5, và được đánh giá có hệ thống so với LLM trực tiếp, kiểm qua import và agent đơn. Kết quả thí nghiệm chỉ được thêm vào claim này, không xóa nó: agent hỏng ở đâu thì thêm một chương phương pháp; agent tốt ở đâu thì thêm một dòng vào bảng đánh giá.

| Giữ trong phạm vi | Lý do (số liệu) |
|---|---|
| Kiểm từng quan hệ bằng bằng chứng (quét trước + agent) | 97.5% với 56% chi phí; chịu được lần đi tắt |
| Failure case F1–F5 và cơ chế chặn | Có ví dụ thật, tái lập được |
| Trạng thái quan hệ: có / có điều kiện / không / không kiểm được | F3, F4 |
| So với LLM trực tiếp, kiểm qua import, agent đơn | 0.705/0.205; 14/28, mức class 78–80%, giữa các service 0/137 ([kiem-qua-import](kiem-qua-import/README.md)); agent đơn 96.4% (dev), 83.6% (test) |
| Java | Mọi đáp án và công cụ hiện có đều là Java |

| Đưa ra khỏi phạm vi chính | Lý do (số liệu) |
|---|---|
| Sinh sơ đồ tốt hơn làm đóng góp | Baseline mức service gần đúng hết; agent sinh sơ đồ class F1 0.934 |
| Multi-agent làm đóng góp | Mục 3.5; giữ làm ablation, báo trung thực |
| Chất lượng trừu tượng, ý đồ thiết kế | Cần chuyên gia (D9) |
| Đặc tả ↔ code | Chỉ làm thí nghiệm phụ: dữ liệu ít (JabRef 5/6, n = 1) |
| Nhiều ngôn ngữ | Chưa có đáp án ngoài Java |

## 6. Chưa có, chưa chốt

- Cơ chế chặn F1–F5 mới đo trên tập dev (cơ chế viết sau khi thấy failure case); F4 chưa có cơ chế hiệu quả. Chi tiết F1, F2 (cơ chế viết sau khi thấy output): 94.39% → 97.61%, +9.5% chi phí.
- Tập test 2026-12-24 ([tap-test](tap-test/README.md)), theo luật đã chốt: **thu hẹp claim**. F5 đạt; F1/F2 cứu 9/10 lần hỏng (83.58% → 97.20%). Claim phải nói "cứu 9/10 lần hỏng", không nói "mọi lần". Lần chạy lại cũng có thể đi tắt; cách sửa (gắn cờ lại lần chạy lại) chưa đo.
- Tập test F3 ([tap-test-f3](tap-test-f3/README.md)): F3 tái lập, cả hai cơ chế không đạt luật. Claim F3 viết lại: failure case có thật, cơ chế hiện có chỉ giảm một phần (unknown 5/5 → 1/5 trên cạnh gateway), chưa chặn được.
- Người kiểm thứ hai cho đáp án và các phát hiện; chuyên gia (D9).
- Toàn văn bài El Outmani (ICSA-C 2026).
- MVP nối các thành phần thành một hệ thống chưa có.

## 7. Đối chiếu với Training của giảng viên (2026-12-24)

Khung đánh giá lấy từ [tham-khao/05](../tham-khao/05-danh-gia-khoa-luan.md) và [tham-khao/04](../tham-khao/04-tieu-chi-paper-baseline.md). Mục này chỉ đối chiếu số liệu ở các mục trên với khung đó, không thêm kết quả mới.

### 7.1. Sáu câu hỏi khóa luận phải trả lời

| Câu hỏi | Trạng thái | Có gì |
|---|---|---|
| 1. Bài toán: cụ thể, đo được | ✅ | Công cụ hiện có sai mà không báo: agent một mình hỏng 10/20 lần trên tập test; sinh sơ đồ bịa 9.8% quan hệ; kiểm qua import sót khoảng 20% ở mức class, 0/137 giữa service |
| 2. Khảo sát, research gap | ✅ | Ma trận 34 công trình, chạy lại baseline (mục 3.1, 3.6). Gap: chưa ai đo độ tin cậy qua nhiều lần chạy và chặn lần hỏng âm thầm |
| 3. Giải pháp, trade-off | ✅ | Mỗi khối gắn với một failure case (mục 3.4). Đã so phương án khác: chia nhỏ (gấp 3 chi phí), đồ thị tĩnh (gỡ nhầm 72), multi-agent kiểm cùng việc (không hơn, mục 3.5) |
| 4. Hiện thực | ❌ | Các khối chạy rời; chưa nối thành MVP |
| 5. Đánh giá định lượng, có baseline | ✅ phần lớn | 4 baseline: LLM trực tiếp, kiểm qua import, build_gt, agent đơn; tách dev/test, chốt luật trước. Thiếu phân tích thống kê chính thức (mục 7.5) |
| 6. Đóng góp kiểm chứng được | ✅ | Claim đã qua tập test, kèm luật thu hẹp chốt trước (mục 6) |

### 7.2. Checklist "đề tài có khó thật không"

| Câu hỏi | Trả lời |
|---|---|
| Cần thiết kế dataset? | ✅ Sơ đồ cài lỗi có kiểm soát, nhãn Spoon, làm sạch microSecEnD |
| Cần đo lường? | ✅ |
| Có trade-off? | ✅ Độ đúng, chi phí, gỡ nhầm |
| Có failure case? | ✅ F1–F5 |
| Có phần AI "không biết đúng sai"? | ✅ Agent không tự biết lần chạy nào hỏng; F4 cần định nghĩa "mặc định" |

Theo sáu hướng tạo chiều sâu của training, đề tài nằm ở bốn hướng: **evaluation problem** (định nghĩa lần hỏng, quan hệ bịa, đo lần tệ nhất thay vì trung bình), **multi-stage pipeline** (quét → sinh → kiểm → chạy lại; lỗi lan truyền đã thấy ở maven r3), **data-centric** (dataset có nhãn tự dựng), **method design** (cơ chế chặn).

### 7.3. Công thức A–B–C–D (bản nháp)

| | Nội dung |
|---|---|
| A, hệ thống | Hệ thống đa tác tử sinh và kiểm sơ đồ kiến trúc có bằng chứng: quét deterministic, agent sinh, agent kiểm, chạy lại có chọn lọc |
| B, bài toán | Sơ đồ kiến trúc lệch code; công cụ hiện có sai mà không báo |
| C, ràng buộc | Repo Java thật; bằng chứng có thể nằm ngoài repo; chi phí khoảng $1 mỗi sơ đồ; không có chuyên gia gán nhãn |
| D, đánh giá | Độ đúng từng quan hệ; tỉ lệ lần hỏng âm thầm; độ đúng của lần tệ nhất; tỉ lệ quan hệ bịa; chi phí |

### 7.4. Mức thuyết phục của bằng chứng

| Mức | Bằng chứng |
|---|---|
| Mạnh: tập test, chốt trước, 5 lần | F1 hỏng 10/20; cơ chế 83.6% → 97.2%, cứu 9/10; F5 bịa 9.8%, G2 gỡ 95.3%, gỡ nhầm 0.3% |
| Khá: deterministic, dữ liệu lớn | Kiểm qua import sót 381/422 quan hệ cùng package; 0/137 giữa service |
| Khá: dev + test, phân tích lại | F2: lỗi riêng, nhỏ (0.86% so với 0.04%, p = 0.00004), quét trước chặn hết ([di-sau-f2](di-sau-f2/README.md)) |
| Âm trên tập test | Cơ chế chặn F3: tải config và unknown đều không đạt luật; F3 vẫn tái lập ([tap-test-f3](tap-test-f3/README.md)) |
| Khá: 10 lần, 43 cạnh gateway | F3 dạng ngầm định: lựa chọn `implicit` 30/30 nhất quán; bộ quét nhận 2/2 ca F3 thật; luật không đạt do 1 nhãn sai ([f3-gateway](f3-gateway/README.md)) |
| Yếu: n = 1 hoặc chưa giải được | Ngách cập nhật theo commit (37/37); F4 phần điều kiện ngoài Java (1 quan hệ) |
| Khá: 10 lần, 70 quan hệ | F4 phần annotation: agent ghi đúng conditional 86.6% ([di-sau-f4](di-sau-f4/README.md)) |

Giới hạn chung: chỉ Java, chỉ sonnet; nhãn Spoon là phân tích tĩnh; sơ đồ cài lỗi, không phải sơ đồ người vẽ; chưa có người kiểm thứ hai; tỉ lệ hỏng khác mạnh theo repo (0/5 đến 4/5).

### 7.5. Khoảng tin cậy sơ bộ (Wilson 95%)

| Tỉ lệ | Khoảng |
|---|---|
| Lần hỏng, tập test 10/20 | 30–70% |
| Lần hỏng, tập dev 2/20 | 3–30% |
| Cơ chế cứu được 9/10 | 60–98% |
| Quan hệ bịa khi sinh 85/864 | 8–12% |
| G2 gỡ được 81/85 | 89–98% |

Hai khoảng tỉ lệ hỏng chỉ chạm nhau ở mép. Các lần chạy cùng một sơ đồ không độc lập hẳn (tỉ lệ hỏng phụ thuộc repo), nên đây là khoảng lạc quan. Báo cáo chính thức cần phân tích theo sơ đồ hoặc thêm sơ đồ.

### 7.6. Còn thiếu so với training

1. MVP nối các khối (câu hỏi 4), phần chính của Thực tập.
2. Phân tích thống kê chính thức (câu hỏi 5), theo sơ đồ.
3. Người kiểm thứ hai cho nhãn và các phát hiện kiểm tay.
4. F3 đã chạy tập test (cơ chế không đạt); cần cơ chế mới cho kiểu "gateway suy từ mặc định" và thêm app có gateway. F4 ghi vào giới hạn hoặc chốt định nghĩa rồi đo lại.

## 8. Kết luận sau đợt đào sâu (2026-12-24)

Mục này gom kết luận của toàn bộ đợt đào sâu failure case. Không thêm kết quả mới; mọi số liệu có link ở mục 3.4 và các thư mục thí nghiệm. Loại đề tài: **ứng dụng (xây dựng sản phẩm)**; các kết luận dưới đây là cơ sở thiết kế và chương đánh giá của sản phẩm.

### 8.1. Sáu failure case

| | Failure case | Bằng chứng | Cơ chế trong sản phẩm | Mức |
|---|---|---|---|---|
| F1 | Agent đi tắt, bỏ dở mà không báo | Hỏng 2/20 lần (dev), 10/20 lần (test); lần tệ nhất đúng 45–58% | Quét trước + phát hiện lần chạy hỏng + chạy lại có chọn lọc: 83.6% → 97.2%, cứu 9/10, +16% chi phí | ✅ Đạt trên tập test |
| F5 | Bịa quan hệ khi sinh sơ đồ cho tài liệu | 6.1% (dev), 9.8% (test), cùng quan hệ lặp lại | Agent thứ hai kiểm lại: gỡ 95%, gỡ nhầm 0.3% | ✅ Đạt trên tập test |
| F2 | Sót quan hệ cùng package | 0.86% so với 0.04% ở lần chạy bình thường, Fisher p = 0.00004; nguyên nhân: kết luận theo import | Quét deterministic trước: chặn 11/11 | ✅ Có kiểm định thống kê |
| F4 | Quan hệ có điều kiện | 29 class bị khóa ở 4/20 repo; agent ghi đúng `conditional` 86.6% với annotation | Bộ quét điều kiện ($0) + agent; trạng thái ◐ "chỉ khi bật profile X" | ✅ Agent làm tốt với annotation; còn mở: điều kiện ngoài Java |
| F3 | Quan hệ ngầm định qua gateway | 2/2 ca F3 thật là route mặc định của Zuul; prompt gốc chia đôi có/không | Bộ quét gateway ($0) + lựa chọn `implicit` (30/30 nhất quán); trạng thái ◐ "ngầm định" | 📝 Luật chưa đạt (13.3% > 10%, 5/6 do 1 nhãn sai) |
| F6 | Lệch quy ước quan hệ ở mức service (phương pháp TN17/TN18 đưa lên service) | Test 8 app: giữ sai 18/130, giữ đúng 77.0%, đổi kết luận 23 → 2; nguyên nhân: GT luồng dữ liệu (chiều ngược), broker là node riêng, quan hệ ngầm định | Luật quy ước cấu hình được (chưa làm) | ❌ Không đạt (TN19); ổn định thì giữ được |

### 8.2. So với công cụ hiện có

| | Sinh bằng LLM (GitDiagram, Swark) | Kiểm qua import (Arrowproof, archproof) | Hệ thống của nhóm |
|---|---|---|---|
| Biết khi lần chạy hỏng | Không | Không cần (deterministic) | Có, cứu 9/10 |
| Gỡ quan hệ bịa | Không | — | Gỡ 95% |
| Quan hệ cùng package | Có, không kiểm | Sót gần hết (381/422 lần sót) | Có, quét trước |
| Quan hệ giữa service | Có, không kiểm | 0/137 | 87.6%, kèm bằng chứng |
| Trạng thái có điều kiện / ngầm định | Không | Không | Có (F3, F4) |

### 8.3. Mức bằng chứng

- Tập test, luật chốt trước, 5 lần: F1, F5, F3 (tái lập).
- Kiểm định thống kê: F2.
- Đo lặp 10 lần trên dữ liệu có nhãn: F4 (70 quan hệ), F3 dạng ngầm định (43 cạnh).
- Giới hạn chung: chỉ Java/Spring, chỉ sonnet; nhãn Spoon và bộ quét là phân tích tĩnh; sơ đồ cài lỗi, không phải sơ đồ người vẽ; chưa có người kiểm thứ hai; một số tập nhỏ (6 cạnh ngầm định, 1 quan hệ F4 ngoài Java).

### 8.4. Việc tiếp theo

1. **MVP** (việc chính của đề tài ứng dụng): nối các khối đã có (quét deterministic, bộ quét điều kiện và gateway, agent sinh, agent kiểm, phát hiện lần hỏng, tải repo config) thành công cụ xuất sơ đồ Mermaid, mỗi mũi tên có trạng thái và bằng chứng.
   - ✅ Bản MVP nhỏ đã có (2026-12-24, [mvp-nho](mvp-nho/README.md)): Java, mức class trong một package; sinh và đánh giá; Mermaid kèm bảng bằng chứng; tách nhóm gián tiếp. **Tập test** (4 package mới × 5 lần, luật chốt trước): **đạt**, bỏ nhầm 0/478, 0 quan hệ trực tiếp thiếu dấu vết; 26/28 quan hệ ngoài nhãn là nhãn Spoon sót (`throws`, static, generic, `.class`). 📝 Chỗ yếu tìm được: bằng chứng ở file khác vẫn được tính (2 quan hệ qua getter ở 1 lượt). Còn lại cho MVP đầy đủ: mức microservice (bộ quét gateway, điều kiện, config), giao diện.
2. Tùy chọn, làm khi cần thêm tính năng: bộ quét gateway xét thêm quan hệ client (config, registry, admin); bộ quét điều kiện đọc YAML, XML, script build; gắn cờ lại lần chạy lại (F1).
3. Hỏi giảng viên: claim chỉ những gì kiểm được bằng code (không có chuyên gia); Thực tập và khóa luận có dùng chung đề tài không.

