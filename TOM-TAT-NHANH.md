# Tóm tắt hiện trạng (cập nhật 2026-12-23)

Đọc trang này trước. Mọi con số dưới đây lấy từ file kết quả gốc (link ở từng dòng). Hướng nghiên cứu: [06](06-huong-nghien-cuu.md). Câu hỏi mở và bước tiếp theo: [08](08-cau-hoi-mo-va-buoc-tiep.md).

Cách ghi mức chắc chắn:
- **Kiểm tay**: đã mở code xem từng trường hợp.
- **Tự động**: đo bằng script, chưa có người thứ hai kiểm.
- **n = 1**: mỗi cấu hình chạy một lần, chưa đo dao động.

## 1. Đề tài

Đã đăng ký (05/11/2026): *Hệ thống đa tác tử có kiểm chứng bằng bằng chứng để sinh và đánh giá sơ đồ kiến trúc phần mềm từ mã nguồn và đặc tả ngôn ngữ tự nhiên.* Người dùng làm phần Thực tập dự án tốt nghiệp (sản phẩm); Khóa luận làm sau.

Câu hỏi nhóm đã trả lời trong ba tháng qua: **sơ đồ kiến trúc do LLM sinh từ code sai ở đâu, và các công cụ hiện có gãy ở đâu?** Đây là việc giảng viên yêu cầu ngày 30/10: "tìm ra case nó fail, để từ đó tạo giải pháp".

Thuật ngữ: một **quan hệ phụ thuộc** A → B nghĩa là thành phần A gọi, dùng, hoặc đọc/ghi vào B. **Kiểm chứng** một quan hệ là tìm dòng code chứng minh A thật sự phụ thuộc B.

## 2. Lời dặn của giảng viên và mức đã đáp ứng

| Ngày | Giảng viên dặn | Hiện trạng |
|---|---|---|
| 11/09 | Paper ít nhất 2025, dùng connectedpapers xem có ai làm tiếp | Đạt: ArchView, CIAO, Code2UML đều 2026; đã dò đồ thị trích dẫn (590 bài) |
| 17/09 | Đúng sai tính theo tỉ lệ, không dựa vào một trường hợp | Đạt: các con số ở mục 4 đều trên nhiều mẫu |
| 13/10 | Phải có MVP và phần khó, không chỉ gọi LLM | **Chưa có MVP**. Phần khó đã xác định: kiểm chứng quan hệ không qua import |
| 18/10 | Phải có độ đo chứng minh giải pháp tốt | Có độ đo: so với đáp án có bằng chứng code |
| 28/10 | Không đấu compute | Đạt: mỗi lượt $0.07–9 quy đổi |
| 30/10 | Đánh giá phải dùng chuyên gia | **Chưa có chuyên gia** (D9) |
| 30/10 | Không để LLM tự đọc tự sửa | Đạt: bộ kiểm chạy bằng luật, không dùng LLM |
| 30/10 | Tìm case fail rồi tạo giải pháp | Đạt phần case fail (mục 4). **Chưa có giải pháp** |
| 31/10 | Single agent hay multi agent (bài Anthropic) | Số liệu nghiêng về single agent (mục 4.7) |
| 19/11 | Chạy baseline trước, kế thừa repo có sẵn | Đạt: dùng lại CIAO, ArchView, Code2DFD, ArDoCo, microSecEnD |

## 3. Đã làm gì

| Giai đoạn | Việc chính | Chi tiết |
|---|---|---|
| Đọc tài liệu | Ma trận 34 công trình, phần lớn 2025–2026; dò đồ thị trích dẫn kiểu Connected Papers (590 bài) | [ma trận](kham-pha/architecture-recovery/wp01/01-ma-tran-tai-lieu.md), [khảo sát multi-agent](kham-pha/architecture-recovery/wp01/06-khao-sat-multi-agent-diagram.md) |
| Kiểm tra công cụ có sẵn | Tải và chạy lại 12 artifact: Code2DFD, CIAO, ArchView, Code2UML, Code of Theseus, R2ABench, SARIF | [WP02](kham-pha/architecture-recovery/wp02/00-bao-cao-wp02.md), [chạy bằng subscription](kham-pha/architecture-recovery/pilot/06-artifact-subscription.md) |
| Dữ liệu và đáp án | Làm sạch microSecEnD; dựng đáp án có bằng chứng code cho 5 dự án ArDoCo; dựng bộ kiểm | [WP03](kham-pha/architecture-recovery/wp03/00-data-cards.md), [đáp án](kham-pha/architecture-recovery/pilot/04-gt-kiem-chung.md) |
| Tìm chỗ gãy | Chạy baseline trên repo nhỏ, 2 repo lớn (apollo, mall), chấm lại 540 sơ đồ của luận văn khác | [pilot](kham-pha/architecture-recovery/pilot/00-ket-qua-pilot.md), [apollo](kham-pha/architecture-recovery/pilot/runs-dev-large/apollo/README.md), [mall](kham-pha/architecture-recovery/pilot/runs-dev-large/mall/README.md), [Dokovic](kham-pha/architecture-recovery/pilot/ngoai-dokovic-c3/README.md) |
| Thử giải pháp | Prototype: agent đề xuất quan hệ, bộ kiểm duyệt, agent sửa | [proto-huong3](kham-pha/architecture-recovery/proto-huong3/README.md) |

LLM chạy bằng subscription (`claude -p`, Sonnet). Chi phí ghi là "USD quy đổi" do CLI báo, không phải tiền đã trả.

## 4. Phát hiện

### 4.1. Ở mức service, LLM gần như không sai

| Repo | Baseline | Kết quả | Mức chắc chắn |
|---|---|---|---|
| MediaStore, TeaStore (nhỏ) | CIAO | P/R 1.00 / 1.00 cả hai | Tự động, n = 1 |
| apollo (lớn) | CIAO đã chỉnh cấu hình | 6/6 quan hệ trong đáp án | Kiểm tay, n = 1 |
| apollo | B2 (agent đọc code) | 3/6 nếu chấm chặt (gộp hai DB thành một); 6/6 nếu coi DB gộp là đúng | Kiểm tay, n = 1 |
| mall (lớn) | B2 | 12/12 | Kiểm tay, n = 1 |
| mall | CIAO đã chỉnh cấu hình | 9/9 quan hệ không điều kiện; thiếu 3 quan hệ Logstash | Kiểm tay, n = 1 |
| microSecEnD (17 app) | Code2DFD (không dùng LLM) | P/R 0.97 / 0.78 | Tự động |

Nghĩa là: làm agent vẽ sơ đồ mức service tốt hơn baseline là hướng khó chứng minh, vì baseline đã gần đúng hết.

### 4.2. Ở mức chi tiết (class), LLM chỉ đọc code thì vẽ thiếu nhiều và vẽ thêm quan hệ không có

Nguồn: 540 sơ đồ C3 công khai của luận văn Dokovic & Rakocevic (Mälardalen, 10/2026), chấm bằng bộ kiểm của nhóm. Luận văn đó chỉ đo độ ổn định, không đo độ đúng.

| Đầu vào LLM nhận | Precision | Recall |
|---|---|---|
| Chỉ code | 0.705 | 0.205 |
| Code + kết quả phân tích code (Spoon) | 0.840 | 0.426 |
| Chỉ kết quả phân tích code | 0.929 | 0.703 |

- Với đầu vào chỉ code, 314/388 quan hệ không có bằng chứng cũng không có đường gián tiếp trong code. **Tự động; kiểm tay 4 mẫu đều đúng là LLM vẽ thêm.**
- GPT-4.1 nano: precision 0.169 trong khi luận văn báo độ ổn định cao, tức là ổn định không có nghĩa là đúng.
- Đưa kết quả phân tích code vào giúp độ đúng tăng rõ, trái với kết luận "không giúp" của luận văn (vì luận văn đo độ ổn định).

Trên apollo, CIAO (đọc toàn bộ code) đạt precision 0.91, recall 0.60 ở mức class; phần thiếu chủ yếu là phụ thuộc vào class cấu hình. Không thấy quan hệ vẽ thêm. **Tự động, kiểm tay 13 trường hợp.** [Chi tiết](kham-pha/architecture-recovery/pilot/runs-dev-large/apollo/cham-ciao-module-class/README.md)

### 4.3. Công cụ gãy ở khâu đưa repo vào, không ở khâu vẽ

- **CIAO nguyên bản trả tài liệu rỗng mà không báo lỗi ở 2/2 repo lớn**: apollo 1.59M token, mall 561K token, đều vượt ngưỡng 400K cài sẵn trong CIAO.
- Chỉ chạy được sau khi đổi cấu hình gom file (chỉ Java, bỏ code test). Khi đó CIAO không còn là bản gốc. Trên mall, mỗi lượt gọi dùng 983K token, sát giới hạn 1M, chủ yếu do 414K token code tự sinh.
- Chi phí: CIAO $7.46 (apollo), $9.27 (mall) mỗi lượt; B2 $0.07–0.09.
- Agent đơn khám phá nông: B2 dừng sau 4–10 lượt. Trên microSecEnD callista, B2 bỏ cả cụm ELK, recall 0.52.

### 4.4. Bằng chứng LLM đưa ra không chứng minh được điều nó nói

- Kiểm 328 trích dẫn của LLM qua 16 lượt: 100% đúng file và dòng có thật, nhưng 6.7% nói về sai thành phần và 2.7% không có dấu hiệu phụ thuộc. Nếu chỉ kiểm vị trí thì không thấy lỗi nào. **Tự động.** [Chi tiết](kham-pha/architecture-recovery/pilot/04-gt-kiem-chung.md)
- B2 trên apollo dẫn dòng `spring.datasource.url = ${spring_datasource_url}` làm bằng chứng nối DB; dòng này không cho biết DB nào. **Kiểm tay.**
- ArchView và Code of Theseus trên MediaStore: bước tóm tắt trung gian làm mất wiring trong `ejbconfig.xml`, LLM tự điền một cấu hình trông hợp lý nhưng sai. **Kiểm tay.**

### 4.5. Đáp án công bố và sơ đồ do người vẽ cũng lệch code

| Nguồn | Lệch thế nào | Mức chắc chắn |
|---|---|---|
| Mô hình PCM của ArDoCo | Lệch code ở 4/4 dự án; so với đáp án có bằng chứng chỉ đạt recall 0.14–0.73 | Tự động |
| microSecEnD | 42% cặp phải đảo chiều (vẽ theo luồng dữ liệu); 57/397 trace trỏ file không tồn tại | Tự động, luật định chiều chưa có người duyệt |
| Audit của Code2UML | Ít nhất 63% quan hệ gắn "not_found" thật ra có trong code | Tự động |
| R2ABench | Đổi LLM chấm điểm thì Edge F1 của cùng sơ đồ đổi từ 0.12 lên 0.38 | Tự động |
| Tài liệu kiến trúc JabRef | Code vi phạm 6/9 quy tắc cấm | Kiểm mù, cấu hình đóng băng trước |
| Sơ đồ chủ repo apollo | Vẽ năm 2018, chỉ có Eureka; từ 03/2026 bản build mặc định dùng database discovery | Kiểm tay |
| Sơ đồ chủ repo mall | Vẽ Logstash, nhưng tính năng này mặc định tắt | Kiểm tay |

### 4.6. Quan hệ phụ thuộc không đi qua dòng import là vùng mọi công cụ đều hụt

Ví dụ: gọi service khác qua URL (apollo Portal → Admin Service qua `/services/admin`), kết nối khai báo trong file cấu hình, quan hệ chỉ đúng khi bật một profile (Logstash ở mall, Eureka ở apollo), tham chiếu bean qua chuỗi SpEL.
- Code2DFD bỏ sót 102 quan hệ; 33 nằm ở repo cấu hình riêng, 35 nằm trong repo nhưng qua URL ghép chuỗi, logging, OAuth, messaging.
- Bộ kiểm của nhóm sót 5/10 mẫu "không có bằng chứng" (đều thuộc loại này) và không đọc được SpEL.
- LLM thường vẽ đúng các quan hệ này (B2 12/12 trên mall) nhưng không phân biệt quan hệ có điều kiện, và bằng chứng dẫn ra có lúc không chứng minh được.

### 4.7. Multi-agent chưa cho thấy tốt hơn một agent

- Gói replication của Code2UML: multi-agent precision quan hệ 0.35, single-agent 0.671, đắt hơn khoảng 18 lần.
- Bài Collaborative LLM Agents for C4 (arXiv 2510.22787): single-agent tốt hơn, multi-agent tốn khoảng 12 lần token.
- Bài Anthropic giảng viên gửi ngày 31/10: một agent thắng nhiều subagent.
- Trong các lượt của nhóm, một agent (B2) đã đủ 12/12 trên mall.

Điểm này ảnh hưởng trực tiếp tới chữ "đa tác tử" trong tên đề tài.

## 5. Đang có trong tay

| Thứ | Làm được gì | Giới hạn |
|---|---|---|
| Bộ kiểm `build_gt.py` | Nhận code và danh sách thành phần, trả từng quan hệ có bằng chứng hay không kèm file:dòng; chạy dưới 1 giây, không dùng LLM. Java, Scala, Groovy, JS (Meteor) | Cần ánh xạ thành phần → thư mục; chỉ thấy quan hệ qua import, dùng kiểu, gọi hàm, marker kênh khai báo tay. [Code](kham-pha/architecture-recovery/pilot/gt/build_gt.py) |
| Bộ kiểm Spring Cloud | Đọc thêm cấu hình Spring và repo cấu hình riêng; trên 14 app microSecEnD xác nhận 196/326 quan hệ | Mẫu kiểm: 15/15 kết luận "có bằng chứng" đúng; 5/10 kết luận "không có" là sót. [README](kham-pha/architecture-recovery/spring-verifier/README.md) |
| Prototype agent + bộ kiểm | Sửa được 5/5 quan hệ có bằng chứng sai | Không tìm được quan hệ bị thiếu (TeaStore đứng ở recall 0.76); tự chấm, n = 1 |
| Đáp án | 5 dự án ArDoCo; microSecEnD đã làm sạch (385 cặp); G-R2A (65 quan hệ); apollo (6), mall (12); quy ước chấm R1–R8 | Chưa có người thứ hai duyệt; phiếu gán nhãn 48 quan hệ MediaStore chưa ai gán |
| Script chấm | Đọc PlantUML, ghép nhãn với class, chấm theo bộ kiểm | [ngoai-dokovic-c3](kham-pha/architecture-recovery/pilot/ngoai-dokovic-c3/README.md) |

## 6. Chưa có, chưa chốt, bước tiếp theo

Chưa có: giải pháp cho chỗ gãy; MVP; người kiểm thứ hai và chuyên gia; toàn văn bài gần nhất (El Outmani et al., ICSA-C 2026, DOI 10.1109/ICSA-C68850.2026.00097); lặp lại (gần như mọi lượt là n = 1).

Đã chốt: quan hệ A → B nghĩa là A gọi hoặc phụ thuộc B, DB chỉ nhận X → DB; baseline chính thức B1, B2, CIAO (thêm Code2DFD trên microSecEnD); báo điểm chặt và điểm theo quy ước R1–R8; tập dev MediaStore, TeaStore, apollo, mall; tập test TEAMMATES, JabRef, BigBlueButton; chạy LLM bằng subscription. Chi tiết theo ngày: [nhật ký](07-nhat-ky-quyet-dinh.md).

Chưa chốt và bước tiếp theo: [08](08-cau-hoi-mo-va-buoc-tiep.md). Việc đầu tiên: hỏi giảng viên về chữ "đa tác tử", rồi xây MVP.

## 7. Tài liệu

| Cần gì | Mở |
|---|---|
| Trạng thái hiện tại | File này |
| Ba hướng và gap | [06-huong-nghien-cuu.md](06-huong-nghien-cuu.md) |
| Câu hỏi mở, bước tiếp theo | [08-cau-hoi-mo-va-buoc-tiep.md](08-cau-hoi-mo-va-buoc-tiep.md) |
| Số liệu đầy đủ của mọi lượt chạy | [bao-cao-baseline-architecture-recovery-2026-12-23.md](bao-cao-baseline-architecture-recovery-2026-12-23.md) |
| Bối cảnh, quy tắc làm việc | [01-boi-canh-va-uu-tien.md](01-boi-canh-va-uu-tien.md) |
| Quyết định theo ngày | [07-nhat-ky-quyet-dinh.md](07-nhat-ky-quyet-dinh.md) |
| Bằng chứng gốc, script | [kham-pha/architecture-recovery/](kham-pha/architecture-recovery/00-tom-tat.md) |
| Khung training của giảng viên | [tham-khao/](tham-khao/05-danh-gia-khoa-luan.md) |
