# Báo cáo checkpoint: những gì đã làm tới ngày 2026-12-23

Đề tài đã đăng ký: "Hệ thống đa tác tử có kiểm chứng bằng bằng chứng để sinh và đánh giá sơ đồ kiến trúc phần mềm từ mã nguồn và đặc tả ngôn ngữ tự nhiên" (Evidence-Grounded Multi-Agent System for Generating and Verifying Software Architecture Diagrams from Source Code and NL Specifications).

Báo cáo này đứng một mình, không cần mở file nào khác. Chi tiết, script và số liệu thô vẫn nằm trong thư mục `kham-pha/architecture-recovery/` của workspace.

## 1. Tình trạng chung

| Gói việc | Trạng thái | Ghi chú |
|---|---|---|
| Khảo sát rộng Repository Understanding | Xong (2026-12-11) | Bản đồ 6 nhánh, ma trận paper, danh mục benchmark |
| WP01 Literature Review | Xong, Gate 1 GO | Người dùng xác nhận |
| WP02 Existing System Audit | Xong, Gate 2 GO | Còn vài việc ghi thành giới hạn |
| WP03 Dataset Discovery & Audit | Conditional | Xong, trừ việc người thứ hai duyệt GT và ánh xạ |
| WP04 Baseline Reproduction | Đã chạy một phần | Baseline chạy thăm dò, n = 1-2 |
| WP05 Failure Case Collection | Đã có nhiều điểm gãy | Chưa đủ để qua Gate 3 |
| WP06-WP10 | Chưa làm | Bao gồm việc xây hệ thống của nhóm |

Nói gọn: phần khảo sát và chuẩn bị đo (dữ liệu, GT, baseline, điểm gãy) đã làm xong. Hệ thống của nhóm, tức agent ghép với bộ kiểm, chưa được xây.

## 2. Các quyết định người dùng đã đưa ra

| Quyết định | Nội dung |
|---|---|
| Không có chuyên gia đánh giá | Mọi đánh giá phải tất định hoặc có người trong nhóm duyệt |
| Chạy bằng subscription | Dùng `claude -p` (Sonnet) thay cho API trả phí |
| Ưu tiên thí nghiệm rẻ | Thu hẹp phạm vi, tìm điểm gãy trước, không tái lập toàn bộ |
| Gate 1 và Gate 2 | GO |
| Quy ước chiều mũi tên | A → B nghĩa là A gọi hoặc phụ thuộc B. Với kho dữ liệu chỉ tính X → DB |
| Tập dữ liệu | Dev: MediaStore, TeaStore. Test: TEAMMATES, JabRef, BigBlueButton. Phụ: 6 repo G-R2A và microSecEnD. Không chỉnh prompt hay luật theo kết quả tập test |
| WP03 | Conditional, còn nợ người thứ hai duyệt |
| Hoãn | TransArC (khoảng 50 GB) |

## 3. WP01: khảo sát tài liệu

Nhóm lập ma trận 26 công trình và so sánh chúng theo 8 tiêu chí (evidence, verification, ground truth, multi-agent và các tiêu chí khác). Ý tưởng của đề tài chạm vào bốn dòng nghiên cứu đã có:
- architecture recovery cổ điển (SARIF, SemRef, ARCADE);
- LLM sinh tài liệu và sơ đồ kiến trúc từ code (ArchView, CIAO, Code2UML, ArchAgent, Code of Theseus);
- truy vết giữa tài liệu kiến trúc và code (ArDoCo, TransArC);
- static analysis có truy vết dòng code (Code2DFD và dataset microSecEnD).

Lượt khảo sát bổ sung về multi-agent sinh sơ đồ cho kết quả như sau:
- Grabowski chỉ kiểm sơ đồ có render hay compile được không, và input là văn bản.
- NOMAD dùng LLM làm bộ kiểm. MAS-ProVe cũng không có bộ kiểm tất định.
- Với model mạnh, single-agent thường không thua multi-agent.
- Code2UML trên arXiv vẫn là bản v1. Phần sửa chỉ có trong gói replication.
- ArchAgent chỉ tự ghi là được nhận ở ICASSP 2026, chưa thấy bằng chứng độc lập.

Gap nghiên cứu có cơ sở nhất: chưa công trình nào dùng bộ kiểm tất định đối chiếu bằng chứng trong code để kiểm sơ đồ kiến trúc do LLM sinh ra.

## 4. WP02: audit và chạy lại các hệ thống có sẵn

Nhóm audit 12 artifact. Các hệ thống cần API đều chạy được bằng subscription, qua một proxy nội bộ giả lập API kiểu OpenAI. Code of Theseus chạy trong Docker với Arcan (image 1.2 GB), SARIF chạy trong Docker Ubuntu 22.04.

| Hệ thống | Kết quả chính |
|---|---|
| Code2DFD | Chạy lại trên 17 app microSecEnD, mỗi app 1-10 giây CPU. Sau khi truy nguyên nhân lệch (mục 6.4), số liệu khớp Table 4 của paper: 314/27/61 so với 314/27/62 |
| CIAO | MediaStore và TeaStore: P/R 1.00/1.00 trên GT kiểm chứng |
| ArchView | MediaStore P 0.67, R 0.73. TeaStore P 1.00, R 0.58. Thống kê RQ1 của paper tái hiện được |
| Code of Theseus | MediaStore P 0.50, R 0.55. TeaStore 1.00/1.00. Đồ thị tĩnh không có wiring `ejbconfig` nên sai ở MediaStore |
| Code2UML | Multi-agent có P quan hệ 0.35, single-agent 0.671, chi phí gấp khoảng 18 lần. Kiểm lại audit của họ: 438/697 cạnh bị gắn "not_found" (63%, cận dưới) thật ra có dùng trong code |
| R2ABench | Thống kê tái lập được. Cùng một sơ đồ, đổi LLM làm giám khảo thì Edge F1 đổi từ 0.12 lên 0.38 |
| SARIF | Chạy ra kết quả tất định nhưng được 17 cụm, paper báo 15. Output không có mũi tên |

Audit GT của microSecEnD:
- 2/17 file trace không phải JSON hợp lệ.
- Tên node không nhất quán giữa DFD và trace.
- 57/397 trace trỏ tới file không tồn tại.
- 84% trace trỏ theo tên nhánh thay vì commit SHA.

## 5. Các pilot tìm điểm gãy

| Pilot | Kết quả |
|---|---|
| B1 (LLM trực tiếp) và B2 (single-agent) trên 3 app microSecEnD | Lỗi hướng mũi tên trông như nguồn lỗi lớn nhất. Sau này mới thấy phần lớn là do lệch quy ước (mục 6.3). B2 khám phá nông: 4-6 lượt rồi dừng, recall callista 0.52. 195/195 evidence trỏ đúng file và dòng |
| B1/B2 trên ArDoCo | Mô hình tham chiếu PCM lệch code ở mức mũi tên, ở cả 4 dự án |
| LLM phát hiện lệch giữa mô hình và code | Làm tốt: không gắn cờ nhầm lần nào trong 10 lượt hợp lệ. Khi lỡ đưa nhầm code, LLM trả `not_found` và không bịa evidence |
| Dựng GT mũi tên tất định (MediaStore, TeaStore, TEAMMATES) | PCM chỉ đạt R 0.14-0.62 so với code. Khoảng 7% trích dẫn của LLM trỏ đúng chỗ nhưng sai chủ thể |
| Kiểm mù trên JabRef (chốt cấu hình trước, ghi SHA-256) | Code vi phạm 6/9 quy tắc cấm trong SAD. LLM bắt được 5/6. Bộ kiểm không phải chỉnh. SAD, luật ArchUnit và code mâu thuẫn nhau |
| Kiểm mù trên 6 repo G-R2A | 65 cạnh tham chiếu, 33 cạnh kiểm được. Trong đó 13 cạnh khớp chiều, 10 cạnh chỉ có chiều ngược (sơ đồ vẽ luồng dữ liệu), 10 cạnh không có bằng chứng. Code có 22 phụ thuộc mà sơ đồ không vẽ. Lượt kiểm mù cũng làm lộ một lỗi của bộ kiểm, gây 2 cạnh sai; đã sửa |

## 6. WP03: dữ liệu và GT

### 6.1. Bộ kiểm tất định

Script `build_gt.py` gán file cho component theo gold standard của ArDoCo, rồi xác nhận cạnh A → B khi code của A có import, có dùng kiểu, có gọi qua biến, có marker kênh, hoặc có wiring trong config trỏ tới B. Script cũng kiểm nội dung evidence mà LLM trích. Trong WP03, bộ kiểm đã được:
- sửa lỗi trùng tên kiểu ở default package;
- làm cho output tất định;
- mở rộng sang Scala, Groovy và JS (Meteor).

### 6.2. GT kiểm chứng và data card

| Dự án | GT | Ghi chú |
|---|---|---|
| MediaStore | 11 cạnh verified | Dev |
| TeaStore | Có GT verified | Dev |
| TEAMMATES | Có GT verified | Test, khoảng 1.18M token Claude |
| JabRef | Có GT, kiểm mù | Test, khoảng 2.77M token |
| BigBlueButton | 12 cạnh verified | Test, khoảng 1.35M token. Gold standard ArDoCo thiếu code Scala và hai thư mục `api/`, `api2/`; agent phải thêm ánh xạ |

Số token được ước lượng bằng cl100k nhân 1.7, hệ số rút từ 2 lượt chạy CIAO. Ngưỡng context 1M chưa được thử trực tiếp. Data card cho 14 dự án ghi commit, license, kích thước, đặc tả, GT và mục đích dùng.

### 6.3. Làm sạch microSecEnD

Nhóm chuẩn hóa tên, sửa 5 lỗi chính tả và gộp DFD với trace thành 385 cặp node, rồi định chiều lại theo quy ước đã chốt bằng luật dựa trên vai trò của node. Kết quả:
- 162 cặp (42%) phải đảo chiều, vì DFD vẽ chiều dữ liệu chảy, ví dụ config server → service.
- Chấm lại pilot với GT đã làm sạch, P có hướng của B2 tăng từ 0.40 lên 0.90 ở ewolff-kafka và từ 0.48 lên 0.88 ở callista.

Như vậy phần lớn "lỗi hướng" trong pilot là do lệch quy ước, không phải do LLM sai.

### 6.4. Code2DFD bỏ sót gì, và vì sao recall thấp hơn paper

102 cạnh Code2DFD bỏ sót chia theo nguyên nhân:

| Nguyên nhân | Số cạnh |
|---|---|
| Bằng chứng nằm ở repo Spring Cloud Config riêng, ngoài repo được phân tích | 33 |
| GT không có bằng chứng | 19 |
| Trace của GT hỏng | 5 |
| Code2DFD thiếu node hoặc chỉ có chiều ngược | 10 |
| Bằng chứng nằm trong repo mà vẫn sót (URL trong chuỗi ghép, logging của docker, annotation OAuth, messaging) | 35 |

Recall thấp hơn paper (0.78 so với 0.84) không phải do GT bị sửa nhiều (chỉ ảnh hưởng khoảng 1.4 điểm), cũng không phải do cách lấy trung bình (paper cũng tính micro). Nguyên nhân là môi trường đã trôi:
- Repo config của petclinic đã xóa cấu hình Zipkin vào 05/2026.
- Paper chạy piomin trên một bản clone khác.
- GT của callista có thêm 10 cạnh logstash. Riêng điểm này vẫn là giả thuyết.

## 7. Điều rút ra được tới giờ

Các điểm gãy chia làm hai nhóm.

Nhóm thiếu cạnh: agent khám phá nông, bỏ sót cạnh gián tiếp, bằng chứng nằm ngoài repo. Đây là chỗ agent có thể giúp.

Nhóm bằng chứng sai: evidence đúng vị trí nhưng sai nội dung, vẽ cấu hình "hợp lý" thay vì cấu hình thật (ArchView, Code of Theseus ở MediaStore). Đây là chỗ bộ kiểm tất định giúp được.

Thêm hai bài học về cách đánh giá:
- Quy ước chiều mũi tên và giám khảo LLM có thể làm điểm số đổi vài lần, nên mọi bảng điểm cần ghi rõ quy ước và nên báo cả điểm chấm chặt lẫn điểm theo quy ước.
- Tái lập phụ thuộc cả vào các repo phụ, không chỉ repo chính.

Về hướng đề tài, dữ liệu hiện có nghiêng về hướng kết hợp: agent tìm bằng chứng, bộ kiểm tất định làm trọng tài. Đây mới là nhận xét từ số đo, chưa phải quyết định.

## 8. Việc còn mở

Quyết định đang chờ người dùng:
1. Trọng tâm đề tài là agent, bộ kiểm hay kết hợp. Nếu bộ kiểm nằm trong hệ thống thì phải tách nó khỏi phần dựng GT để tránh tự chấm.
2. Baseline chính thức. Gợi ý tối thiểu: B1, B2, CIAO, thêm Code2DFD cho microSecEnD. Code2UML có thể chỉ để ở phần related work, vì nó ở mức class diagram.
3. Có áp dụng các quy ước chấm R3-R8 không (interface tính cho bên cài đặt, bỏ thư viện dùng chung, wiring qua config, quan hệ khái niệm, mức chi tiết, bỏ cạnh tự trỏ và test).

Việc còn nợ:
- Người thứ hai duyệt: mẫu GT, ánh xạ do agent đặt (BBB, G-R2A), luật định chiều microSecEnD, mẫu "not_found" của Code2UML, phân loại FN của Code2DFD.
- TransArC (đang hoãn).
- WP04 trở đi: chạy baseline chính thức có lặp lại, rồi xây hệ thống của nhóm.

## 9. Giới hạn cần nhớ

- Phần lớn pilot chỉ chạy 1-2 lần.
- CIAO và ArchView chạy bằng Sonnet, không phải model mà paper dùng.
- Mọi ánh xạ, luật và phân loại do agent làm đều chưa có người duyệt.
- BigBlueButton không phải kiểm mù.
- GT microSecEnD đã làm sạch được định chiều bằng luật, chưa qua bộ kiểm code. Còn 21 cặp chưa rõ chiều.
- Số token là ước lượng.
- SARIF ra kết quả khác paper (17 so với 15 cụm).
