# Báo cáo baseline: Architecture Recovery, tình trạng ngày 2026-12-23

Đề tài đã đăng ký: "Evidence-Grounded Multi-Agent System for Generating and Verifying Software Architecture Diagrams from Source Code and NL Specifications".

Báo cáo này tổng hợp những gì nhóm đã chạy cho đề tài: baseline, dữ liệu, ground truth (GT), bộ kiểm và các điểm gãy tìm được, kèm số liệu. Báo cáo đọc được độc lập. Script, log và kết quả thô nằm trong thư mục `kham-pha/architecture-recovery/` của workspace.

Đọc số liệu với ba lưu ý chung:
- Hầu hết các lượt chạy là thăm dò, mỗi cấu hình chạy 1 đến 2 lần. Chưa có kết quả nào đạt mức `Reproduced` theo nghĩa chạy lặp có giao thức đóng băng.
- Các bước gọi LLM chạy bằng subscription (`claude -p`, model Sonnet), không dùng API trả phí. Chi phí ghi trong báo cáo là "USD quy đổi" do CLI tự báo, không phải tiền đã trả.
- Mọi ánh xạ, luật và phân loại do agent làm đều chưa có người thứ hai duyệt.

## 1. Tiến độ

| Gói việc | Trạng thái |
|---|---|
| WP01 Literature Review | Xong, Gate 1 GO. Ma trận 34 công trình, so sánh theo 8 tiêu chí |
| WP02 Existing System Audit | Xong, Gate 2 GO. Audit 12 artifact |
| WP03 Dataset Discovery & Audit | Conditional: xong, trừ việc người thứ hai duyệt GT và ánh xạ |
| WP04 Baseline Reproduction | Một phần: đã chạy trên repo nhỏ, microSecEnD và 2 repo lớn (apollo, mall); chưa chạy chính thức trên tập test |
| WP05 Failure Case Collection | Đủ bằng chứng (mục 7); Gate 3 chờ người dùng xác nhận |
| WP06 đến WP10 (giải pháp, đánh giá) | Chưa làm; chờ chốt trọng tâm |

## 2. Thiết lập chung

**Quy ước chiều quan hệ** (người dùng chốt): A → B nghĩa là A gọi hoặc phụ thuộc B. Với kho dữ liệu chỉ tính X → DB.

**Quy ước chấm** (người dùng chốt): báo hai điểm.
- Điểm chặt chỉ dùng hai quy ước trên.
- Điểm theo quy ước áp dụng thêm R3 đến R8: interface tính cho bên cài đặt; thư viện dùng chung không phải component, client kết nối tính bắc cầu; wiring qua config chỉ tính khi config có thật trong repo; bỏ quan hệ chỉ ở mức khái niệm; cạnh dưới mức chi tiết của sơ đồ ghi là ngoài phạm vi; bỏ cạnh tự trỏ và code test.
- Trường hợp A chỉ import hoặc bắt exception của B: điểm chặt tính là cạnh, điểm theo quy ước thì không.

Bộ chấm hiện mới cài điểm chặt. Các số trong báo cáo đều là điểm chặt.

**Baseline chính thức** (người dùng chốt): B1, B2, CIAO, cộng thêm Code2DFD khi chạy trên microSecEnD. Các hệ thống khác trong báo cáo (ArchView, Code of Theseus, Code2UML, R2ABench, SARIF) được chạy để audit và tìm điểm gãy.

| Baseline | Cách chạy |
|---|---|
| B1, LLM trực tiếp | Đưa toàn bộ code đã làm phẳng (có số dòng) vào một prompt, không cho dùng tool |
| B2, agent đơn | Claude Code headless, chỉ có Read/Grep/Glob, chạy trên bản copy của repo |
| CIAO | Code gốc của CIAO, chỉ thay hàm gọi GPT-5 bằng `claude -p` |
| Code2DFD | Phân tích tĩnh, chạy trong Docker, không gọi LLM |

B1 và B2 dùng chung một prompt. Prompt yêu cầu trả về JSON gồm components và edges, mỗi mục kèm evidence dạng `file:line`, cùng sơ đồ PlantUML.

## 3. Dữ liệu và GT

| Tập | Vai trò | GT | Ghi chú |
|---|---|---|---|
| MediaStore | Dev | 11 cạnh verified | Khoảng 38K token |
| TeaStore | Dev | 21 cạnh verified | Khoảng 270K token |
| TEAMMATES | Test | 20 cạnh verified | Khoảng 1.18M token |
| JabRef | Test | GT kiểm mù, 9 quy tắc trong SAD | Khoảng 2.77M token |
| BigBlueButton | Test | 12 cạnh verified | Khoảng 1.35M token. Gold standard ArDoCo thiếu code Scala và hai thư mục `api/`, `api2/` |
| microSecEnD (17 app) | Phụ | 385 cặp sau làm sạch | Dataset của Code2DFD |
| G-R2A (6 repo) | Phụ | 65 cạnh tham chiếu | Từ benchmark R2ABench |
| apollo | Dev (repo lớn) | 6 quan hệ từ sơ đồ chủ repo, kiểm với code | Java khoảng 448K token, commit `3e4d152` |
| mall | Dev (repo lớn) | 12 quan hệ từ sơ đồ chủ repo, tách theo service bằng code | Java khoảng 542K token (414K là code tự sinh), commit `dcaa93b` |
| Luận văn Dokovic | Ngoài | 540 sơ đồ C3 công khai, chấm bằng bộ kiểm | jhipster, spring-boot-admin, maven 3.9.15 |

Số token là ước lượng (cl100k nhân 1.7, hệ số rút từ 2 lượt chạy CIAO). Ba tập test đều vượt 1M token, nên B1 có thể không chạy được trên chúng. Ngưỡng này chưa được thử trực tiếp.

GT của 5 dự án ArDoCo do bộ kiểm deterministic `build_gt.py` dựng (mục 5.1). Vì bộ kiểm nằm trong hướng hệ thống mà nhóm đang cân nhắc, các GT này chỉ dùng làm tập dev. Nhóm đang có bốn nguồn GT độc lập với bộ kiểm:
- microSecEnD đã làm sạch;
- sơ đồ tham chiếu G-R2A;
- 9 quy tắc trong tài liệu kiến trúc (SAD) của JabRef;
- phiếu gán nhãn mù 48 cạnh cho MediaStore: 28 cạnh do ít nhất một nguồn đề xuất, cộng 20 cạnh chọn ngẫu nhiên với seed 20261223. Phiếu đã có nhưng chưa có ai gán.

### Làm sạch microSecEnD

Audit GT gốc tìm thấy bốn vấn đề:
- 2/17 file trace không phải JSON hợp lệ.
- Tên node không nhất quán giữa DFD và trace.
- 57/397 trace trỏ tới file không tồn tại.
- 84% trace trỏ theo tên nhánh thay vì commit SHA.

Nhóm chuẩn hóa tên, sửa 5 lỗi chính tả, gộp DFD với trace thành 385 cặp node, rồi định chiều lại theo quy ước bằng luật dựa trên vai trò của node. 162 cặp (42%) phải đảo chiều, vì DFD vẽ theo chiều dữ liệu chảy (ví dụ config server → service). Còn 21 cặp luật không xác định được chiều.

## 4. Kết quả baseline

### 4.1. B1 và B2 trên microSecEnD (3 app, n = 1)

Chấm với GT gốc của microSecEnD (DFD hợp với trace).

| App | | Node P/R | Cạnh có hướng P/R | Cạnh vô hướng P/R | Evidence hợp lệ |
|---|---|---|---|---|---|
| koushikkothagal (5K token) | B1 | 0.80/0.80 | 0.83/0.83 | 0.83/0.83 | 18/18 |
| | B2 | 0.80/0.80 | 0.83/0.83 | 0.83/0.83 | 11/11 |
| ewolff/microservice-kafka (20K) | B1 | 1.00/1.00 | 0.64/0.58 | 1.00/1.00 | 26/26 |
| | B2 | 1.00/0.88 | 0.40/0.33 | 1.00/0.91 | 20/20 |
| callista/blog-microservices (30K) | B1 | 1.00/0.94 | 0.58/0.58 | 0.86/0.88 | 73/73 |
| | B2 | 1.00/0.71 | 0.48/0.28 | 0.88/0.52 | 47/47 |

Chi phí quy đổi mỗi lượt từ $0.04 đến $0.33. Riêng callista phải dùng bảng alias 1-1, vì model dùng tên service trong docker-compose còn GT dùng tên mô tả. Không có alias thì node P chỉ còn 0.31.

Ban đầu điểm cạnh có hướng thấp trông như do LLM vẽ sai chiều. Chấm lại với GT đã làm sạch thì phần lớn là do lệch quy ước: P có hướng của B2 tăng từ 0.40 lên 0.90 ở ewolff-kafka và từ 0.48 lên 0.88 ở callista.

B2 chỉ dùng 4 đến 6 lượt rồi dừng. Ở callista, B2 bỏ sót cả cụm ELK (logstash, elasticsearch, kibana) và node user, nên recall cạnh vô hướng chỉ còn 0.52, thấp hơn B1 dù repo vẫn vừa context.

### 4.2. Code2DFD trên microSecEnD (17 app)

Mỗi app chạy 1 đến 10 giây CPU. Trên cả 17 app, Code2DFD đạt node P/R 0.97/0.97 và cạnh có hướng 0.97/0.78. Recall 0.78 thấp hơn con số 0.84 trong paper. Sau khi truy nguyên nhân, số đếm khớp Table 4 của paper: 314/27/61 so với 314/27/62.

Recall lệch là do môi trường đã trôi:
- Repo config của petclinic đã xóa cấu hình Zipkin vào 05/2026.
- Paper chạy piomin trên một bản clone khác.
- GT của callista có thêm 10 cạnh logstash. Riêng điểm này vẫn là giả thuyết.

Việc làm sạch GT chỉ ảnh hưởng khoảng 1.4 điểm, còn cách lấy trung bình không phải nguyên nhân vì paper cũng tính micro.

102 cạnh Code2DFD bỏ sót, phân theo nguyên nhân:

| Nguyên nhân | Số cạnh |
|---|---|
| Bằng chứng nằm ở repo Spring Cloud Config riêng, ngoài repo được phân tích | 33 |
| GT không có bằng chứng | 19 |
| Trace của GT hỏng | 5 |
| Code2DFD thiếu node hoặc chỉ có chiều ngược | 10 |
| Bằng chứng nằm trong repo mà vẫn sót (URL ghép chuỗi, logging docker, annotation OAuth, messaging) | 35 |

### 4.3. B1 và B2 trên MediaStore và TeaStore (n = 1 đến 2)

Mỗi dự án chạy 4 cấu hình: B1 hoặc B2, đưa chỉ code hoặc code kèm SAD. Bốn cấu hình cho sơ đồ giống hệt nhau. Thêm SAD chỉ làm xuất hiện thêm mục `spec_conflicts`, phần lớn được gắn nhãn `unclear`.

Chấm P/R cạnh có hướng với ba loại đáp án:

| Đáp án | MediaStore | TeaStore |
|---|---|---|
| Mô hình tham chiếu PCM của ArDoCo | 0.67 / 0.55 | 0.00 / 0.00 |
| Wiring trích deterministic từ `ejbconfig.xml` | 1.00 / 1.00 | (không áp dụng) |
| GT verified từ code, so với recovery B1/B2 | 1.00 / 0.82 | 1.00 / 0.33 |

Hàng GT verified chấm theo quy ước DB (MediaStore 11 quan hệ). TeaStore bị chấm 0 so với PCM vì PCM vẽ Registry làm trung tâm, còn code cho thấy WebUI gọi thẳng các service.

Ở bài phát hiện lệch giữa mô hình và code (drift), LLM đạt R 1.00 trên MediaStore và TeaStore với B1. B2 dao động giữa các lượt: TeaStore từ 0.57 lên 0.71, TEAMMATES từ 0.70 lên 0.90. Trong 10 lượt hợp lệ, LLM không gắn cờ nhầm lần nào. Khi lỡ đưa nhầm code, LLM trả `not_found` và không bịa evidence.

### 4.4. CIAO, ArchView, Code of Theseus (MediaStore và TeaStore, n = 1)

Chấm với GT verified, sau khi chốt quy ước DB.

| Hệ thống | MediaStore P/R | TeaStore P/R | Chi phí quy đổi (MS / TS) | Ghi chú |
|---|---|---|---|---|
| CIAO | 1.00 / 1.00 | 1.00 / 1.00 | $0.29 / $4.09 | TeaStore chỉ vẽ 6 service; 9 cạnh giữa các thuật toán recommender nằm ngoài mức chi tiết này nên không tính |
| ArchView | 0.67 / 0.73 | 1.00 / 0.58 | $2.31 / $6.16 | TeaStore thiếu 5 cạnh X → Registry vì vẽ qua node thư viện `registryclient` |
| Code of Theseus | 0.50 / 0.55 | 1.00 / 1.00 | $0.30 cả hai | Đồ thị phụ thuộc tĩnh của Arcan không có cạnh EJB → EJB |

CIAO về bản chất cùng loại với B1: gọi LLM trực tiếp trên repo đã làm phẳng. Trên hai dự án nhỏ này, cả hai đều gần trần. CIAO không gắn evidence file và dòng cho quan hệ.

ArchView và Code of Theseus sai cùng một kiểu ở MediaStore. Bước trung gian (bản tóm tắt của ArchView, đồ thị package của Arcan) làm mất thông tin wiring trong `ejbconfig.xml`, nên bước sinh tự điền một cấu hình trông hợp lý nhưng sai. ArchView chọn một thứ tự nối chuỗi các bean download. Code of Theseus đoán Facade gọi thẳng 6 EJB.

Khác với bản gốc: CIAO và ArchView chạy bằng Sonnet thay vì GPT-5, Gemini 2.0 Flash và Claude 3.5 Sonnet. Vì vậy đây không phải tái lập số liệu của paper.

### 4.5. Code2UML (audit, không phải baseline)

Hệ multi-agent của Code2UML chạy được bằng subscription. Kết quả gần trùng lượt của tác giả:
- 5/5 sơ đồ compile.
- 69 cạnh có hai đầu mút trong repo, 60 cạnh có căn cứ trong code.
- 9 cạnh không có căn cứ, đúng 9 cạnh đó cũng có trong lượt của tác giả. Đây là quan hệ khái niệm, ví dụ `CartBean` chỉ giữ `String userId`.

Gói replication của họ có so sánh multi-agent với single-agent: relationship precision 0.35 so với 0.671, chi phí $2.70 so với $0.15 mỗi case, tức khoảng 18 lần.

Nhóm kiểm lại 697 cạnh mà audit của Code2UML gắn "not_found". 438 cạnh (63%) thật ra có dùng trong code. Tính riêng 564 cạnh kiểm được, tỷ lệ này là 78%. Con số 63% là cận dưới, vì kiểm theo tên kiểu vẫn sót các trường hợp dùng qua field static hoặc qua quy ước annotation của Mindustry.

### 4.6. R2ABench và SARIF (audit, không phải baseline)

**R2ABench.** Phần thống kê offline tái lập được: 165 phép kiểm khớp file phát hành, 110 unit test qua. Thử đổi judge LLM dùng để ghép node, giữ nguyên cặp sơ đồ: trên 6 case, Edge F1 có case tăng từ 0.12 lên 0.38, node coverage có case giảm từ 0.96 xuống 0.52. Điểm quan hệ của benchmark này không tách được khỏi judge LLM.

**SARIF.** Chạy được trong Docker Ubuntu 22.04 và deterministic giữa 2 lượt, nhưng ra 17 cụm trong khi paper báo 15. Output là cụm file, không có quan hệ, nên không dùng làm baseline.

### 4.7. Repo lớn: apollo và mall (n = 1, chấm tay)

Đáp án lấy từ sơ đồ do chủ repo vẽ, rồi kiểm từng quan hệ với code bằng grep. Cả hai sơ đồ đã lệch code: sơ đồ apollo vẽ năm 2018 chỉ có Eureka, trong khi từ 03/2026 bản build mặc định dùng database discovery; sơ đồ mall vẽ Logstash nhưng tính năng này mặc định tắt.

| | apollo (6 quan hệ) | mall (12 quan hệ) |
|---|---|---|
| B2 | 3/6 chấm chặt (gộp hai DB); 6/6 nếu coi DB gộp là đúng; $0.07, 93 s | 12/12; $0.09, 26 s |
| CIAO nguyên bản | Tài liệu rỗng, không báo lỗi (1.59M token, vượt ngưỡng 400K của CIAO); $0 | Tài liệu rỗng, không báo lỗi (561K token); $0 |
| CIAO đã chỉnh (chỉ Java, bỏ `src/test`) | 6/6; $7.46, 164 s | 9/9 quan hệ không điều kiện, thiếu 3 quan hệ Logstash (không thấy file cấu hình); 983K token Claude, sát giới hạn 1M; $9.27, 278 s |

Sơ đồ mức module và class của CIAO trên apollo, chấm bằng bộ kiểm: module 33/33 quan hệ phụ thuộc có import; class precision 0.91, recall 0.60 trong các class đã vẽ; không thấy quan hệ vẽ thêm, phần thiếu chủ yếu là phụ thuộc vào class cấu hình.

Chi tiết: `pilot/runs-dev-large/apollo/README.md`, `pilot/runs-dev-large/mall/README.md`.

### 4.8. Chấm lại 540 sơ đồ C3 của luận văn Dokovic & Rakocevic (tự động)

Luận văn thạc sĩ Mälardalen (10/2026) chỉ đo độ ổn định giữa các lần chạy. Nhóm chấm độ đúng bằng `build_gt.py`, mỗi class là một thành phần.

| Đầu vào LLM nhận | Precision | Recall |
|---|---|---|
| Chỉ code | 0.705 | 0.205 |
| Code + kết quả Spoon | 0.840 | 0.426 |
| Chỉ kết quả Spoon | 0.929 | 0.703 |

Với đầu vào chỉ code, 314/388 quan hệ không có bằng chứng cũng không có đường gián tiếp trong code; kiểm tay 4 mẫu đều đúng là LLM vẽ thêm. GPT-4.1 nano đạt precision 0.169 dù luận văn báo độ ổn định cao. Chi tiết: `pilot/ngoai-dokovic-c3/README.md`.

## 5. Bộ kiểm và kiểm chứng GT

### 5.1. Bộ kiểm deterministic `build_gt.py`

Bộ kiểm gán file cho component theo gold standard của ArDoCo. Cạnh A → B được xác nhận khi code của A có import, dùng kiểu, gọi qua biến, có marker kênh, hoặc có wiring trong config trỏ tới B. Mỗi dự án chạy dưới 1 giây và không tốn token. Bộ kiểm đã được mở rộng sang Scala, Groovy và JS (Meteor).

Kiểm nội dung 328 trích dẫn của LLM qua 16 lượt chạy:

| | Số lượng |
|---|---|
| Đúng vị trí (file có thật, dòng nằm trong file) | 328 (100%) |
| Đúng nội dung | 297 (90.5%) |
| Sai chủ thể: trích file không thuộc component nguồn | 22 (6.7%) |
| Đúng chủ thể nhưng không có marker | 9 (2.7%) |

Nếu chỉ kiểm vị trí, cả 31 trích dẫn sai đều được tính là hợp lệ.

### 5.2. Mô hình tham chiếu lệch code

| Dự án | Quan hệ PCM có bằng chứng trong code | Quan hệ code có mà PCM thiếu |
|---|---|---|
| MediaStore | 6/11 | 3 |
| TeaStore | 3/6 | Hơn 10 |
| TEAMMATES | 9/10 | 13, trong đó 1 vi phạm phân tầng thật (`Logic → UI`) |
| BigBlueButton | 8/12, 4 không kiểm được | 2 |

So với GT verified, PCM chỉ đạt R từ 0.14 (TeaStore) đến 0.73 (MediaStore). PCM là đáp án tệ nhất trong các đáp án đã thử.

### 5.3. Kiểm mù

Hai lượt kiểm mù đều chốt cấu hình trước khi chạy và ghi SHA-256:
- **JabRef:** code vi phạm 6/9 quy tắc cấm trong SAD, LLM bắt được 5/6. Bộ kiểm không phải chỉnh. SAD, luật ArchUnit và code mâu thuẫn nhau.
- **6 repo G-R2A:** 65 cạnh tham chiếu, kiểm được 33. Trong 33 cạnh đó, 13 khớp chiều, 10 chỉ có chiều ngược (sơ đồ vẽ luồng dữ liệu), 10 không có bằng chứng. Code còn có 22 phụ thuộc mà sơ đồ không vẽ. Lượt này cũng làm lộ một lỗi của bộ kiểm gây 2 cạnh sai, đã sửa.

### 5.4. Bộ kiểm Spring Cloud cho microSecEnD

Luật được viết trên 3 app dev, đóng băng bằng SHA-256, rồi chạy một lần trên 14 app còn lại. Repo config được clone và ghi commit (8 repo, 3.3 MB).

| | GT | verified | chỉ chiều ngược | chỉ bằng chứng yếu | không có bằng chứng | không gán được node |
|---|---|---|---|---|---|---|
| Dev, có repo config | 59 | 40 | 0 | 15 | 1 | 3 |
| 14 app, có repo config | 326 | 196 (60%) | 16 | 14 | 77 | 23 |
| 14 app, không repo config | 326 | 189 (58%) | 16 | 14 | 84 | 23 |

Trong 196 cạnh verified có 3 cạnh sai do gán nhầm node `user`. 9 trong 16 cạnh chỉ có chiều ngược nằm ở petclinic: GT ghi config/discovery/tracing → service, còn code cho thấy service gọi tới các node đó.

Với các cạnh Code2DFD bỏ sót, bộ kiểm thấy được:
- 25/33 cạnh nhóm repo config riêng khi có repo config, 16/33 khi không có;
- 19/35 cạnh nhóm bằng chứng nằm trong repo.

Trong 21 cặp mà luật không xác định được chiều, code phân định được 5 cặp bằng bằng chứng mạnh.

Agent tự kiểm mẫu (chưa có người duyệt):
- 15/15 hit của cạnh verified là đúng.
- Trong 10 cạnh no_evidence, chỉ 5 cạnh thật sự không có bằng chứng; 5 cạnh còn lại là bộ kiểm bỏ sót.

Kết luận tạm: bộ kiểm có precision cao, recall thấp. Nhãn "không có bằng chứng" nên được hiểu là "chưa xác nhận".

## 6. Prototype agent kết hợp bộ kiểm (tự chấm, n = 1)

Một agent đề xuất cạnh kèm evidence. Bộ kiểm chấm từng cạnh và trả lý do reject. Agent sửa tối đa 2 vòng. Prototype chạy trên tập dev, với GT do chính bộ kiểm dựng, nên kết quả là tự chấm.

| Lượt | Vòng 0 | Cuối | Reject vòng 0 | Sửa được |
|---|---|---|---|---|
| MediaStore, có ánh xạ file → component | P 1.00 R 1.00 | P 1.00 R 1.00 | 0 | |
| MediaStore, chỉ có tên component | P 1.00 R 0.82 (cạnh được chấp nhận) | P 1.00 R 1.00 | 2 (sai chủ thể) | 2/2 |
| TeaStore, có ánh xạ | P 1.00 R 0.76 | P 1.00 R 0.76 | 0 | |
| TeaStore, chỉ có tên | P 1.00 R 0.62 (cạnh được chấp nhận) | P 1.00 R 0.76 | 3 (dòng import, không có lời gọi) | 3/3 |

Tổng cộng 6 lượt `claude -p`, 189 giây, khoảng $0.58 quy đổi.

Kết quả thấy được:
- Phản hồi của bộ kiểm sửa được 5/5 cạnh có bằng chứng sai, nhưng cả 5 đều là cạnh có thật. Chưa gặp cạnh sai thật (FP bằng 0 ở mọi lượt).
- Recall TeaStore đứng ở 0.76, vì vòng sửa chỉ xem lại cạnh bị reject. Hai lượt TeaStore thiếu những cạnh hoàn toàn khác nhau; gộp hai lượt thì đủ 21/21.
- Khi prompt có ánh xạ file → component, lỗi sai chủ thể biến mất (0/15, 0/25). B2 tự đặt tên thì có 9/19 trích dẫn sai chủ thể.

## 7. Điểm gãy tổng hợp

Nhóm thiếu cạnh:
- Agent đơn khám phá nông: B2 dừng sau 4 đến 10 lượt, recall callista 0.52, TeaStore 0.33.
- Cạnh gián tiếp bị sót: khai báo qua URL trong config, OAuth token, dashboard.
- Bằng chứng nằm ngoài repo: 33/102 cạnh Code2DFD bỏ sót nằm trong repo config riêng.
- Phản hồi của bộ kiểm không giúp tìm cạnh thiếu.

Nhóm bằng chứng sai:
- Trích dẫn đúng vị trí nhưng sai chủ thể: 6.7%.
- Bước trung gian làm mất cấu hình thật, LLM điền cấu hình "hợp lý" (ArchView, Code of Theseus ở MediaStore).

Nhóm gãy ở khâu đưa repo vào:
- CIAO nguyên bản trả tài liệu rỗng mà không báo lỗi ở 2/2 repo lớn; chỉ chạy được sau khi đổi cấu hình gom file.
- Ở mức class, LLM chỉ đọc code vẽ thêm và bỏ sót nhiều (precision 0.705, recall 0.205 trên 540 sơ đồ).

Nhóm quan hệ chỉ đúng khi bật cấu hình:
- Logstash ở mall, Eureka ở apollo: B2 và sơ đồ chủ repo vẽ như luôn đúng; CIAO chỉ đọc Java nên không thấy.

Nhóm lỗi đánh giá:
- Quy ước chiều quan hệ làm P có hướng đổi gấp đôi (0.40 lên 0.90).
- Judge LLM làm Edge F1 đổi hơn 3 lần trên cùng sơ đồ.
- Mô hình tham chiếu PCM và GT công bố sẵn lệch code ở cả 4 dự án ArDoCo và ở microSecEnD; sơ đồ chủ repo apollo và mall cũng lệch.
- Audit của Code2UML gắn "not_found" sai cho ít nhất 63% cạnh.
- Bộ kiểm của nhóm có recall thấp: khoảng một nửa nhãn no_evidence trong mẫu là bỏ sót.

## 8. Quyết định đã chốt

| Quyết định | Nội dung |
|---|---|
| Đánh giá | Không có chuyên gia; mọi đánh giá phải deterministic hoặc có người trong nhóm duyệt |
| Chạy LLM | Bằng subscription (`claude -p`, Sonnet) |
| Chiến lược | Ưu tiên thí nghiệm rẻ, tìm điểm gãy trước |
| Gate 1, Gate 2 | GO |
| WP03 | Conditional, còn nợ người thứ hai duyệt |
| Tập dữ liệu | Dev: MediaStore, TeaStore, apollo, mall. Test: TEAMMATES, JabRef, BigBlueButton. Phụ: G-R2A, microSecEnD. Không chỉnh prompt hay luật theo kết quả tập test |
| Chiều quan hệ | A → B = A gọi hoặc phụ thuộc B; DB chỉ tính X → DB |
| Baseline chính thức | B1, B2, CIAO; thêm Code2DFD trên microSecEnD |
| Chấm điểm | Báo điểm chặt và điểm theo quy ước R1 đến R8 |
| Exception-only | Điểm chặt tính, điểm theo quy ước không tính; người gán ghi `yes` kèm tag `exception_only` |
| Dòng import của client kênh | Chấp nhận làm bằng chứng yếu nếu cùng file có dòng gọi |
| Hoãn | TransArC (khoảng 50 GB) |

## 9. Giới hạn và việc còn lại

Giới hạn:
- Phần lớn lượt chạy n = 1 đến 2, chưa đo dao động có hệ thống.
- CIAO và ArchView chạy bằng Sonnet, khác model của paper.
- Bộ kiểm `build_gt.py` được chỉnh sau khi xem evidence của LLM ở TeaStore (thêm 3 marker và luật `var_use`).
- BigBlueButton không phải kiểm mù.
- Số token là ước lượng.
- Chế độ chấm theo quy ước và quy ước dòng import mới có trong tài liệu, chưa cài vào code.

Việc còn lại: xem `08-cau-hoi-mo-va-buoc-tiep.md` (quyết định còn mở, câu hỏi kỹ thuật, bước tiếp theo).
