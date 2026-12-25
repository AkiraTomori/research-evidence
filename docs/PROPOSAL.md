# Báo cáo đề xuất đề tài đồ án tốt nghiệp

**Trường Đại học Khoa học Tự nhiên, ĐHQG-HCM · Khoa Công nghệ Thông tin**

| | |
|---|---|
| Đề tài | Hệ thống đa tác tử có kiểm chứng bằng bằng chứng để sinh và đánh giá sơ đồ kiến trúc phần mềm từ mã nguồn và đặc tả ngôn ngữ tự nhiên |
| Chương trình đào tạo | Công nghệ Thông tin, CLC (Kỹ thuật phần mềm) |
| Giảng viên hướng dẫn | ThS. Trần Duy Quang |
| Loại đề tài | Ứng dụng (xây dựng sản phẩm) |
| Ngày đăng ký đề tài | 2026-11-05 |
| Ngày viết báo cáo | 2026-12-24 |
| Sản phẩm mục tiêu | Công cụ dòng lệnh nhận một repo Java, xuất sơ đồ kiến trúc dạng Mermaid; mỗi mũi tên trên sơ đồ kèm dòng code làm bằng chứng |

Danh sách thành viên nhóm (6 sinh viên):

| STT | MSSV | Họ và tên | Email |
|---|---|---|---|
| 1 | 23127128 | Nguyễn Thành Tiến | nttien231@clc.fitus.edu.vn |
| 2 | 23127379 | Thái Minh Huy | tmhuy23@clc.fitus.edu.vn |
| 3 | 23127449 | Nguyễn Tấn Phát | ntphat23@clc.fitus.edu.vn |
| 4 | 23127479 | Thái Chí Thạnh | tcthanh23@clc.fitus.edu.vn |
| 5 | 23127499 | Lê Huy Toàn | lhtoan23@clc.fitus.edu.vn |
| 6 | 23127510 | Phùng Ngọc Tuấn | pntuan23@clc.fitus.edu.vn |

Tình trạng: đề tài đã đăng ký, nhưng nhóm chưa quyết định giữ nguyên, thu hẹp hay đổi đề tài. Phạm vi và claim (điều nhóm khẳng định) trong báo cáo này là đề xuất của nhóm, chưa được giảng viên duyệt. Phần lớn công việc đến nay là thí nghiệm tìm lỗi (làm trong ngày 2026-12-23 và 2026-12-24); sản phẩm mới ở mức MVP nhỏ. Kiến trúc chi tiết nằm ở [Architecture.md](Architecture.md). Số liệu chi tiết của từng thí nghiệm nằm ở [REPORT.md](REPORT.md).

## Tóm tắt

Sơ đồ kiến trúc giúp người mới hiểu một hệ thống phần mềm, nhưng sơ đồ thường lệch khỏi code: người vẽ quên cập nhật, còn sơ đồ do AI vẽ thì có quan hệ không có thật hoặc thiếu quan hệ có thật. Các công cụ hiện có hoặc sinh sơ đồ mà không kiểm, hoặc chỉ kiểm qua câu lệnh `import` nên sót nhiều.

Nhóm đã chạy thử nhiều cách làm trên các repo Java thật. Kết quả chính:

- Một agent mạnh hiện nay (Claude Code) kiểm sơ đồ đúng 97–99% ở lần chạy bình thường. Nhưng trên tập test, 10/20 lần chạy là **lần chạy sót âm thầm**: agent được giao kiểm một sơ đồ 250 mũi tên, trả về kết quả trông bình thường nhưng sót từ 3 quan hệ có thật trở lên, và không báo gì. Có hai dạng: bỏ dở (ví dụ chỉ trả lời 10/250 mũi tên) và trả lời mà không đọc code (ghi "không có" kèm lý do "not verified"). Ngưỡng 3 quan hệ do nhóm tự đặt.
- Khi agent tự vẽ sơ đồ cho tài liệu, 9.8% quan hệ không có tham chiếu nào trong code.
- Kiểm chỉ qua `import` sót gần hết quan hệ trong cùng package, và không xác nhận được quan hệ nào giữa các microservice (0/137).

Đề tài đề xuất một hệ thống ghép bước quét code không dùng LLM với hai vai agent (agent sinh, agent kiểm), cộng cơ chế phát hiện lần chạy sót âm thầm và chạy lại. Đến nay có hai loại kết quả, cần đọc tách riêng:

- Các cơ chế đo bằng script thí nghiệm riêng, trên sơ đồ cài lỗi có nhãn: trên tập test chốt luật trước, quét trước + chạy lại đưa độ đúng từ 83.58% lên 97.20% và cứu 9/10 lần sót âm thầm; agent kiểm lại gỡ 95.3% quan hệ bịa, gỡ nhầm 0.3%. Cơ chế cho F3 không đạt luật, F4 còn hở phần điều kiện nằm ngoài Java.
- Bản MVP nhỏ (một script 193 dòng) ghép các cơ chế F1, F2, F5 lại, chạy được cho một package Java ở mức class. Trên tập test riêng (4 package × 5 lần), MVP bỏ nhầm 0/478 quan hệ có thật. MVP chưa chạy trên các sơ đồ lớn 250 quan hệ dùng để đo F1, chưa có mức microservice, chưa có giao diện.

## Hiện trạng thật (2026-12-24)

| Đã có, chạy trong MVP | Đã đo bằng script thí nghiệm, chưa ghép vào MVP | Chưa có |
|---|---|---|
| Agent sinh sơ đồ (có hoặc không có đặc tả) | Bộ quét gateway (F3), lựa chọn `implicit`: luật chưa đạt | Mức microservice trong công cụ |
| Chế độ đánh giá sơ đồ có sẵn | Bộ quét điều kiện (F4), chỉ đọc annotation Java | Cách xử lý điều kiện trong YAML, XML, script build (F4) |
| Quét trước, quét kế thừa | Tải repo config riêng (F3): không đạt luật trên tập test | Cơ chế chặn F3 đạt luật |
| Agent kiểm + chạy lại 1 lần | Đo F1 trên sơ đồ lớn 250 quan hệ (dùng `build_gt`, không dùng MVP) | Gắn cờ lại lần chạy lại (lần chạy lại cũng có thể đi tắt) |
| Lọc bằng chứng, luật getter | | Giao diện |
| Phạm vi: Java, mức class, một package | | Ablation một agent so với hai vai agent |

Những giới hạn ảnh hưởng tới mọi con số trong báo cáo:

- Phần lớn đáp án là nhãn Spoon (phân tích tĩnh) và sơ đồ cài lỗi do nhóm dựng, không phải sơ đồ người vẽ. Quan hệ giả trong sơ đồ cài lỗi là cặp class ngẫu nhiên, dễ bác hơn lỗi thật.
- Chỉ Java/Spring, chỉ một model (Sonnet).
- Chưa có người kiểm thứ hai cho nhãn và các phát hiện kiểm tay; nhóm không có chuyên gia đánh giá, và giảng viên chưa đồng ý cách đánh giá không có chuyên gia.
- Mỗi cấu hình chạy 5 lần, nhiều tỉ lệ có khoảng tin cậy rộng (ví dụ lần sót âm thầm 10/20 nằm trong 30–70%). Tỉ lệ sót âm thầm khác mạnh theo repo, và tập test (10/20) khác xa tập dev (2/20) mà chưa rõ vì sao.
- Các tập test đã dùng một lần. Mọi cách sửa tiếp theo phải đo trên dữ liệu mới.
- Tên đề tài nhấn "đa tác tử", nhưng bằng chứng hiện có không cho thấy nhiều agent tốt hơn một agent.
- F1 (lần chạy sót âm thầm), kết quả mạnh nhất về số liệu, được tìm ra trong bài toán do nhóm dựng (kiểm sơ đồ cài lỗi 250 mũi tên), chưa nối được với một nhu cầu người dùng đã ghi nhận (Mục 1.5).
- Phần "đặc tả ngôn ngữ tự nhiên" trong tên đề tài: MVP mới có tùy chọn `--spec`. Pilot đối chiếu tài liệu với code trên ArDoCo (Mục 5.12) chưa đạt luật; tài liệu có rất ít câu khẳng định quan hệ.
- Ở vùng phụ thuộc code tĩnh, một script tìm tên không dùng AI đã đạt 96.5% (Mục 5.3). Giá trị của agent nằm ở vùng script không thấy (Mục 5.11).

## Thuật ngữ dùng trong báo cáo

| Thuật ngữ | Nghĩa trong báo cáo này |
|---|---|
| Sơ đồ kiến trúc | Hình vẽ gồm các thành phần (class, module hoặc service) và mũi tên giữa chúng |
| Quan hệ A → B | A gọi, dùng hoặc đọc/ghi B. Đây là một mũi tên trên sơ đồ |
| Bằng chứng | Vị trí `file:dòng` trong code cho thấy A thật sự dùng B |
| Kiểm một quan hệ | Tìm bằng chứng cho quan hệ đó. Có bằng chứng thì giữ, không có thì bỏ |
| Agent | LLM được phép tự mở file, tìm chữ trong repo rồi mới trả lời. Ở đây là Claude Code, model Sonnet, chỉ được dùng ba công cụ Read, Grep, Glob (đọc file, tìm chữ, tìm file) |
| V0 | Tên nhóm đặt cho cách dùng agent một mình để kiểm cả sơ đồ, với một prompt cố định |
| Quét deterministic | Bước quét code bằng script thông thường, không dùng LLM. Chạy lại bao nhiêu lần cũng ra cùng kết quả, chi phí gần bằng 0 |
| Spoon | Công cụ phân tích code Java. Nhóm dùng kết quả của Spoon làm nhãn (đáp án) cho quan hệ giữa các class |
| `build_gt` | Bộ kiểm deterministic nhóm tự viết, xác nhận quan hệ bằng cách tìm tham chiếu trong code |
| Sơ đồ cài lỗi | Sơ đồ nhóm dựng từ nhãn, cố ý trộn quan hệ giả và quan hệ đảo chiều để biết chắc đáp án |
| Precision | Trong số quan hệ được vẽ hoặc được nhận, bao nhiêu phần trăm là có thật |
| Recall | Trong số quan hệ có thật, bao nhiêu phần trăm được vẽ hoặc được nhận |
| Failure case | Tình huống cụ thể mà một cách làm cho kết quả sai, có ví dụ và tái lập được |
| Lần chạy sót âm thầm | Một lần agent kiểm sơ đồ mà sót từ 3 quan hệ có thật trở lên (quan hệ có tham chiếu trực tiếp trong code, `build_gt` xác nhận được), trong khi output vẫn trông bình thường và không báo lỗi. Hai dạng: bỏ dở, và trả lời mà không đọc code. Ngưỡng 3 do nhóm tự đặt, không phải chuẩn chung |
| Tập dev, tập test | Tập dev là dữ liệu dùng để tìm lỗi và thiết kế cơ chế. Tập test là dữ liệu mới, chỉ dùng một lần để kiểm cơ chế đã đóng băng |
| Đóng băng (pre-registration) | Ghi luật đạt/không đạt và lưu mã SHA-256 của prompt, script trước khi chạy, để chứng minh không sửa luật sau khi thấy kết quả |

## 1. Bài toán

### 1.1. Vấn đề: sơ đồ kiến trúc lệch code, và sơ đồ do AI vẽ có thể sai mà không ai biết

Tài liệu kiến trúc lỗi thời là vấn đề được người làm phần mềm thừa nhận. Trong khảo sát của Anthony và cộng sự tại ICSA 2024 (63 lập trình viên), 64% đồng ý rằng tài liệu lỗi thời là vấn đề lớn với nhóm của họ, và 85% cho rằng tài liệu kém làm code dễ lệch khỏi kiến trúc [1].

Sơ đồ do LLM sinh ra cũng chưa đáng tin. Nhóm chấm lại 540 sơ đồ C3 trong luận văn của Dokovic và Rakocevic [2] (3 model, 3 dự án Java). Khi LLM chỉ đọc code, precision của quan hệ là 0.705 và recall là 0.205: khoảng 3 mũi tên được vẽ thì 1 mũi tên không có thật, và 4/5 quan hệ có thật bị bỏ qua. Trong 388 quan hệ không có bằng chứng trực tiếp, 314 quan hệ cũng không có đường gián tiếp nào trong code. Khi được đưa thêm kết quả phân tích của Spoon, con số lên 0.929 và 0.703, tức là có công cụ phân tích code thì LLM vẽ tốt hơn hẳn.

Ngay cả đáp án do các nhóm nghiên cứu công bố cũng lệch code. Nhóm đã đối chiếu và thấy:

| Nguồn | Lệch thế nào |
|---|---|
| Mô hình PCM của bộ benchmark ArDoCo | Lệch code ở 4/4 dự án; recall 0.14–0.73 so với đáp án có bằng chứng |
| Dataset microSecEnD [3] | 42% cặp quan hệ phải đảo chiều theo quy ước "A gọi B"; 57/397 trace trỏ tới file không tồn tại |
| Audit của Code2UML [4] | Ít nhất 63% quan hệ gắn "not_found" thật ra có trong code |
| R2ABench [5] | Đổi LLM chấm điểm thì Edge F1 của cùng một sơ đồ đổi từ 0.12 lên 0.38 |
| Sơ đồ do chủ repo apollo, mall vẽ | apollo vẽ năm 2018, chỉ có Eureka; mall vẽ Logstash dù tính năng này mặc định tắt |

### 1.2. Ai gặp vấn đề, ở quy mô nào

- Lập trình viên mới vào một dự án lớn, cần sơ đồ để biết bắt đầu đọc từ đâu.
- Người bảo trì dự án mã nguồn mở. Trên Hacker News và diễn đàn OpenWrt, người bảo trì phàn nàn DeepWiki "hallucinating pretty convincingly", đưa "misleading architecture or dependency information" và không tự cập nhật khi repo đổi [6].
- Người dùng các công cụ sinh sơ đồ như GitDiagram, Swark. Người dùng GitDiagram viết rằng "erroneous and missed connections limit their usefulness" [6]. Theo README, cả hai công cụ chỉ sinh sơ đồ Mermaid và không kiểm quan hệ với code.

Điểm chung: người đọc sơ đồ không có cách biết mũi tên nào đúng, mũi tên nào sai, trừ khi tự mở code ra kiểm.

### 1.3. Vì sao cách làm hiện tại chưa đủ

Thị trường đã có công cụ. Câu hỏi là chúng có giải quyết hết vấn đề chưa. Nhóm chia thành ba nhóm và đo từng nhóm:

1. Sinh sơ đồ bằng LLM mà không kiểm (GitDiagram, Swark, DeepWiki, CIAO [7]). Sơ đồ đẹp, nhưng không có bước nào bắt quan hệ bịa. CIAO còn trả về tài liệu rỗng mà không báo lỗi ở 2/2 repo lớn (apollo 1.59 triệu token, mall 561 nghìn token), mỗi lượt tốn $7–9.
2. Kiểm qua `import` (Arrowproof, archproof, arch-drift [8], ra mắt tháng 10–11/2026). Các công cụ này kiểm từng mũi tên bằng cách xem file của A có `import` B không. Nhóm đo trên 2013 quan hệ mức class: đúng 77.7% (dev) và 79.8% (test), sót gần hết quan hệ trong cùng package (381/422 quan hệ bị sót), vì Java không cần `import` khi hai class cùng package. Ở mức microservice, cách này xác nhận được 0/137 quan hệ có thật, vì service gọi nhau qua HTTP, Eureka, Feign và config, không import class của nhau.
3. Dùng một agent mạnh để kiểm (V0). Ở lần chạy bình thường, agent đúng 97–99%. Vấn đề là có những lần chạy sót âm thầm (định nghĩa ở Mục Thuật ngữ): trên tập test, 10/20 lần, nếu lấy lần chạy tệ nhất của mỗi sơ đồ thì độ đúng chỉ còn 63.8%. Người dùng nhận một file JSON hợp lệ, trông bình thường, nhưng thiếu hoặc sai hàng chục quan hệ.

Agent đã vẽ và kiểm sơ đồ khá tốt. Chỗ còn thiếu là cách biết lần chạy nào đáng tin và lần nào không.

### 1.4. Nếu không làm, hậu quả gì

- Người đọc tin vào sơ đồ sai và hiểu sai hệ thống. Lỗi không lộ ra vì sơ đồ trông hợp lý.
- Công cụ dựa vào một lần chạy agent sẽ cho kết quả khác nhau giữa các lần, và lần tệ có thể sót hơn 100 quan hệ trên một sơ đồ 250 quan hệ mà không có cảnh báo.
- Đánh giá các công cụ sinh sơ đồ tiếp tục dựa trên đáp án lệch code hoặc LLM chấm điểm, nên con số công bố khó so sánh với nhau (ví dụ R2ABench ở Mục 1.1).

### 1.5. Nhu cầu và số liệu: chỗ nào nối được, chỗ nào chưa

Không phải mọi số liệu trong báo cáo đều xuất phát từ nhu cầu đã ghi nhận của người dùng. Bảng dưới đây tách rõ:

| Bước trong lập luận | Có bằng chứng từ người dùng thật? | Ghi chú |
|---|---|---|
| Sơ đồ kiến trúc lỗi thời là vấn đề | ✅ Có | Khảo sát ICSA 2024: 64% coi là vấn đề lớn [1] |
| Sơ đồ do AI vẽ sai, có quan hệ bịa hoặc thiếu | ✅ Có | Người dùng GitDiagram, DeepWiki phàn nàn công khai [6] |
| Công cụ kiểm qua import sót nhiều | ✅ Có | Đo trực tiếp trên luật của các công cụ đó; Arrowproof tự ghi giới hạn này trong README |
| Sơ đồ DeepWiki có mũi tên sai thật ở mức class | ✅ Có (nhãn nháp) | 243 mũi tên class → class của 3 repo (REPORT, TN14–TN15): 4.5% sai hẳn (có ca nhầm sang class tên gần giống), 19% vẽ ngược chiều, 10% là quan hệ ở mức khác. Nhãn do Claude gán, chưa có người kiểm thứ hai |
| F5: agent thêm quan hệ bịa khi vẽ sơ đồ cho tài liệu | ✅ Khá sát | Đúng loại lỗi người dùng GitDiagram than phiền. Mới đo ở mức class, trên 8 package |
| F1: lần chạy sót âm thầm khi agent kiểm sơ đồ 250 mũi tên | ❌ Chưa | Nhóm tìm ra trong bài toán do chính nhóm dựng: sơ đồ cài lỗi, kích thước do nhóm chọn. Chưa có ai nói họ cần kiểm một sơ đồ class 250 mũi tên bằng agent. Lập luận hiện có là suy luận: công cụ nào dựa vào một lần chạy agent đều chịu rủi ro này |
| F3, F4: quan hệ ngầm định, có điều kiện | 📝 Một phần | Có trong code thật (gateway Zuul, `@Profile`), nhưng chưa thấy ai phàn nàn về chúng |

Vì vậy, kết quả mạnh nhất về mặt số liệu (F1, cứu 9/10 lần sót âm thầm) lại là phần xa nhu cầu thật nhất; còn phần sát nhu cầu nhất (sơ đồ AI vẽ có quan hệ bịa) mới đo ở phạm vi nhỏ. Các cách nối chỗ hở mà nhóm đang cân nhắc, chưa chọn:

- Chạy công cụ trên sơ đồ do GitDiagram hoặc DeepWiki sinh ra cho các repo đã có nhãn, để đo lỗi thật thay vì lỗi cài. Đã chạy thử với DeepWiki (Mục 5.10, REPORT TN14); GitDiagram vẽ ở mức khái niệm nên chưa chấm được.
- Giữ F1 ở dạng rủi ro suy ra cho mọi công cụ dựa vào một lần chạy agent, và ghi rõ đây là suy luận.
- Hỏi giảng viên dạng "nhu cầu suy ra từ khảo sát và phàn nàn công khai" có đủ không, vì nhóm không có người dùng hay chuyên gia để hỏi trực tiếp.

Nguồn tham khảo Mục 1

- [1] Anthony, Berntsson, Santilli, Wohlrab, "We're Drifting Apart", ICSA 2024. https://rebekkaa.github.io/files/2024_ICSA.pdf
- [2] Dokovic, Rakocevic, *Automated C4 Diagram Generation from Source Code: Static-Analysis Grounding and the Consistency of LLM Output*, luận văn thạc sĩ, Mälardalen University, 2026-10-11. https://mdu.diva-portal.org/smash/get/diva2:2115043/FULLTEXT01.pdf ; dữ liệu Zenodo 10.5281/zenodo.23298354
- [3] Code2DFD và dataset microSecEnD, JSS 2023. https://github.com/tuhh-softsec/code2DFD ; https://tuhh-softsec.github.io/microSecEnD/
- [4] Văduva và cộng sự, Code2UML, arXiv 2605.24453, 2026.
- [5] R2ABench, arXiv 2604.06683, 2026.
- [6] Hacker News: Show HN GitDiagram (https://news.ycombinator.com/item?id=42521769), DeepWiki (https://news.ycombinator.com/item?id=45011615); diễn đàn OpenWrt (https://forum.openwrt.org/t/important-consideration-deepwiki-ai-generated-docs-may-contain-inaccuracies/249471)
- [7] De Luca và cộng sự, CIAO: Code In Architecture Out, arXiv 2604.08293, 2026.
- [8] Arrowproof (https://github.com/ahmtsahin/arrowproof), archproof (https://github.com/NebulaTris/archproof), arch-drift (https://github.com/stmic168/arch-drift)

## 2. Khảo sát

### 2.1. Các hướng làm sơ đồ kiến trúc từ code

Nhóm lập ma trận 34 công trình và chạy lại 12 artifact. Có thể xếp các hướng theo mức độ dựa vào code như sau:

1. LLM đọc code rồi vẽ, không có công cụ hỗ trợ (CIAO, luận văn Dokovic ở điều kiện chỉ có code). Nhanh, nhưng sót nhiều và có quan hệ bịa.
2. Phân tích tĩnh không dùng LLM (Code2DFD [3] cho microservice). Chính xác cao trên loại hệ thống nó hỗ trợ, nhưng sót các quan hệ nằm ngoài mẫu đã lập trình sẵn.
3. LLM kết hợp kết quả phân tích tĩnh (Dokovic có Spoon, ArchAgent dùng graph AST). Tốt hơn hẳn hướng 1.
4. Nhiều agent chia việc (Code2UML 5 agent, ArchView, bài C4 agents). Tốn hơn nhiều, và chưa có bằng chứng tốt hơn một agent.
5. Kiểm sơ đồ có sẵn (Arrowproof, archproof kiểm qua import). Đây là hướng gần nhất với phần "đánh giá" của đề tài.

### 2.2. Bảng so sánh các hướng

Cột "Điểm yếu" lấy từ số liệu nhóm tự đo khi chạy lại, trừ chỗ ghi rõ là số của tác giả.

| Hướng / công cụ | Cơ chế | Điểm mạnh | Điểm yếu | Đề tài khắc phục gì |
|---|---|---|---|---|
| LLM chỉ đọc code (luận văn Dokovic [2]) | Đưa code vào prompt, LLM vẽ sơ đồ C4 bằng PlantUML | Đơn giản | Precision 0.705, recall 0.205 trên 540 sơ đồ; chỉ 4/27 điều kiện C2 cho cùng sơ đồ cả 10 lần dù temperature 0 | Mọi quan hệ phải qua bước kiểm bằng bằng chứng |
| CIAO [7] | Một LLM (GPT-5), mỗi mục tài liệu một prompt, đính kèm cả repo | Tài liệu đầy đủ mục, chi phí tác giả báo trung bình $1.19 mỗi repo nhỏ | Trả tài liệu rỗng, không báo lỗi, ở 2/2 repo lớn; chỉ đánh giá bằng cảm nhận của developer | Agent tự đọc file theo nhu cầu, không nhồi cả repo vào prompt |
| Code2DFD [3] | Phân tích tĩnh, không LLM, cho microservice Spring | P/R 0.97 / 0.78 trên microSecEnD (nhóm tái lập đúng Table 4 của paper) | Sót 102 quan hệ: 33 ở repo config riêng, 35 qua URL ghép chuỗi, annotation, messaging | Agent đọc được config và code không theo mẫu; bước quét deterministic giữ phần chắc chắn |
| Code2UML [4] | 5 agent trên Claude Agent SDK | Sinh 7 loại sơ đồ UML | Trong gói replication của chính Code2UML, bản nhiều agent có precision quan hệ 0.35, bản một agent 0.671, đắt hơn khoảng 18 lần; metric của tác giả tính đúng cả cạnh không có phụ thuộc | Không dùng nhiều agent cho cùng một việc; chỉ tách vai khi có lý do đo được |
| Kiểm qua import (Arrowproof, archproof) [8] | Xem file A có import B không | Không dùng LLM, nhanh, nhận sai rất ít (6/2013) | Mức class đúng 77.7–79.8%, sót 381/422 quan hệ cùng package; mức service 0/137 | Quét theo tên class trong thân code (không chỉ import), rồi agent kiểm phần còn lại |
| Agent mạnh một mình (V0) | Claude Code đọc code, kiểm từng mũi tên | 97–99% ở lần bình thường; bằng chứng trích ra trỏ tới file:dòng có thật (183/185) | Sót âm thầm 10/20 lần trên tập test; khi vẽ cho tài liệu, 9.8% quan hệ không tham chiếu | Phát hiện lần chạy sót âm thầm, chạy lại có chọn lọc, agent thứ hai kiểm lại sơ đồ vừa sinh |

### 2.3. Hai công trình gần nhất

- El Outmani và cộng sự, ICSA-C 2026 [9]: sinh gói tài liệu kiểu C4/arc42 từ repo, mỗi thành phần và quan hệ có trace link về bằng chứng trong repo. Đây là registered report giai đoạn 1, tức là mới có kế hoạch, chưa có kết quả. Bài là closed access, nhóm chưa đọc được toàn văn nên chưa biết bước kiểm bằng chứng là deterministic hay do LLM, và có so nhiều agent với một agent không. Khi viết đóng góp, nhóm sẽ trích bài này và nêu khác biệt.
- Luận văn Dokovic [2]: đo độ ổn định của sơ đồ qua 10 lần chạy, nhưng không đo độ đúng. Tác giả tự ghi cần kiến trúc tham chiếu ở phần hướng phát triển. Đưa Spoon vào prompt là cách grounding duy nhất; output không được kiểm lại.

### 2.4. Khoảng trống nghiên cứu (research gap)

Từ khảo sát và các lần chạy lại, nhóm thấy ba chỗ chưa ai làm hoặc chưa ai đo:

1. Chưa có công trình nào đo độ tin cậy của agent qua nhiều lần chạy rồi chặn những lần sót âm thầm. Các bài đều báo một con số trung bình, trong khi người dùng gặp từng lần chạy riêng lẻ.
2. Các công cụ kiểm sơ đồ hiện có chỉ dựa vào import, nên mù với quan hệ cùng package và quan hệ giữa service. Nhóm chưa thấy công trình nào đánh giá chúng có hệ thống. Nhóm đã đo trên 2013 quan hệ có nhãn (Mục 1.3).
3. Chưa có trạng thái riêng cho quan hệ có điều kiện (chỉ có khi bật profile hoặc cờ cấu hình) và quan hệ ngầm định (gateway tự route tới service mà không có dòng code nào nhắc tên service). Cả đáp án công bố lẫn agent đều xử lý hai loại này không nhất quán.

### 2.5. Tổng kết: kế thừa gì, khắc phục gì

Đề tài kế thừa:
- Agent có sẵn (Claude Code) làm phần đọc và kiểm code, vì ở lần chạy bình thường nó đã đúng 97–99%.
- Ý tưởng dùng phân tích tĩnh làm nền (Dokovic, ArchAgent, Code2DFD), ở dạng bước quét deterministic.
- Dữ liệu có nhãn sẵn: microSecEnD (đã làm sạch còn 385 cặp), benchmark ArDoCo, nhãn Spoon của luận văn Dokovic.

Đề tài khắc phục:
- Lần chạy sót âm thầm của agent (F1), bằng kiểm độ phủ và chạy lại có chọn lọc.
- Quan hệ bịa khi sinh sơ đồ cho tài liệu (F5), bằng agent thứ hai kiểm lại.
- Điểm mù cùng package (F2), bằng quét deterministic trước.
- Thiếu trạng thái cho quan hệ có điều kiện và ngầm định (F4, F3), bằng bộ quét riêng và thêm trạng thái vào kết quả.

Nguồn tham khảo Mục 2

- [9] El Outmani, Hatahet, Osterholz, Rausch, Shenoy, *Knowledge-Guided Architecture Documentation Recovery with Evidence Grounding and Traceability*, ICSA-C 2026, tr. 534–541, DOI 10.1109/ICSA-C68850.2026.00097.
- [10] Collaborative LLM Agents for C4, arXiv 2510.22787.
- Các nguồn [2]–[8] như Mục 1.

## 3. Giải pháp

### 3.1. Tổng quan

Hệ thống nhận một repo Java (có thể kèm đặc tả bằng ngôn ngữ tự nhiên, hoặc một sơ đồ có sẵn cần kiểm) và trả về một sơ đồ Mermaid. Mỗi mũi tên trên sơ đồ có trạng thái và bằng chứng `file:dòng`. Mũi tên nào không tìm được bằng chứng thì bị bỏ khỏi sơ đồ và ghi vào bảng "quan hệ bị bỏ" kèm lý do.

Nguyên tắc thiết kế: phần nào kiểm được bằng script thì làm bằng script trước (rẻ, không dao động giữa các lần chạy); agent chỉ xử lý phần còn lại; kết quả của agent luôn được kiểm lại bằng máy trước khi đưa lên sơ đồ.

### 3.2. Kiến trúc tổng thể

Sơ đồ thành phần và sơ đồ luồng xử lý vẽ ở [Architecture.md](Architecture.md). Quy trình dưới đây là quy trình của MVP hiện tại (mức class, một package). Phần mức microservice mới ở dạng thiết kế (Architecture, Mục 2.3). Quy trình xử lý một yêu cầu:

1. Sinh (chỉ ở chế độ sinh): agent sinh đọc code của package và đề xuất danh sách quan hệ. Nếu có đặc tả, đặc tả được thêm vào prompt để agent ưu tiên các class và quan hệ mà đặc tả nhắc tới. Ở chế độ đánh giá, bước này được thay bằng sơ đồ người dùng đưa vào.
2. Quét trước: với mỗi quan hệ A → B, script tìm tên class B trong thân code của A (bỏ qua dòng `import`, `package` và comment). Thấy thì xác nhận luôn, ghi lại tối đa 3 vị trí `file:dòng`.
3. Quét kế thừa: nếu không thấy, script đi lên class cha và interface của A (tối đa 3 tầng, tính cả class ngoài package). Class nào trên đường đi nhắc tới B thì quan hệ được ghi là gián tiếp, kèm chuỗi bằng chứng.
4. Kiểm bằng agent: các quan hệ còn lại gửi cho agent kiểm (prompt V0). Agent trả một trong bốn kết luận kèm bằng chứng. Nếu agent không trả lời một quan hệ, hoặc trả "not_supported" với lý do yếu (kiểu "not verified", "no import", "not found"), quan hệ đó được gửi lại cho agent một lần nữa.
5. Lọc: chỉ giữ quan hệ "supported" và "conditional". Với bằng chứng agent dẫn ra, script kiểm ±3 dòng quanh dòng được dẫn xem có nhắc tên B không. Không nhắc thì quan hệ chuyển sang nhóm "gián tiếp / cần xem", không nằm ở nhóm trực tiếp.
6. Xuất: `diagram.mmd` (sơ đồ Mermaid), `report.md` (bảng bằng chứng của từng quan hệ, quan hệ gián tiếp, quan hệ bị bỏ), `result.json`.

### 3.3. Vì sao dùng agent có sẵn, không tự huấn luyện model

1. Agent có sẵn đã đủ giỏi ở phần đọc code: kiểm sơ đồ cài lỗi 250 quan hệ đúng 97–99%, nhận nhầm 0/300 quan hệ cài sai (kể cả 120 quan hệ đảo chiều), và 183/185 trích dẫn trỏ tới `file:dòng` có thật. Vấn đề còn lại là độ tin cậy giữa các lần chạy, và vấn đề này giải được bằng lớp hệ thống bao quanh, không cần model khác.
2. Nhóm không có dữ liệu huấn luyện, không có GPU (giảng viên dặn không mua GPU), và không có chuyên gia gán nhãn.
3. Chi phí chạy chấp nhận được: một lượt MVP trên một package tốn $0.03–0.16 theo giá API và chạy dưới 1 phút; kiểm một sơ đồ lớn 250 quan hệ tốn khoảng $1.

Đóng góp của đề tài vì vậy nằm ở lớp hệ thống quanh agent (quét deterministic, phát hiện lần sót âm thầm, chạy lại, kiểm lại bằng chứng, trạng thái quan hệ) và ở bộ đánh giá có hệ thống, không nằm ở việc huấn luyện model.

### 3.4. Đầu vào và đầu ra

| | Nội dung |
|---|---|
| Đầu vào | Đường dẫn repo Java; tên package; tùy chọn: file đặc tả ngôn ngữ tự nhiên (`--spec`) hoặc sơ đồ có sẵn cần kiểm (`--diagram`); tùy chọn model (mặc định Sonnet) |
| Đầu ra | Sơ đồ Mermaid; báo cáo Markdown liệt kê từng quan hệ với kết luận, ai xác nhận (quét trước, quét kế thừa, agent lần 1 hay lần 2), bằng chứng, cờ khớp bằng chứng, lý do; file JSON chứa toàn bộ dữ liệu và chi phí từng bước |
| Agent | Claude Code chạy không tương tác (`claude -p`), chỉ được dùng Read, Grep, Glob, mỗi lượt giới hạn $3, chạy trên bản sao của repo |
| Ký hiệu trên sơ đồ | `-->` quan hệ trực tiếp; `-.->` quan hệ có điều kiện; `--o` quan hệ gián tiếp hoặc cần xem |

### 3.5. Mỗi khối trong hệ thống gắn với một failure case

Nhóm không thêm khối nào chỉ vì "nên có". Mỗi khối được thêm vì đã thấy agent sai ở đúng chỗ đó, có ví dụ cụ thể và đo lại nhiều lần.

| Failure case | Agent sai thế nào | Khối xử lý | Trạng thái |
|---|---|---|---|
| F1: đi tắt, bỏ dở | Bỏ dở giữa chừng (ví dụ mall chỉ trả lời 10/250 quan hệ) hoặc kết luận theo import mà không đọc code, không báo gì. Lần sót âm thầm thường rẻ bất thường | Quét trước + kiểm độ phủ + chạy lại có chọn lọc | ✅ Có trong MVP. Đo trên tập test bằng script thí nghiệm: cứu 9/10 lần sót âm thầm; lần chạy lại cũng có thể đi tắt |
| F2: sót quan hệ cùng package | Ghi "No import" rồi kết luận không có, trong khi class cùng package không cần import | Quét trước theo tên class trong thân code | ✅ Có trong MVP; chặn hết trên dữ liệu đã đo |
| F3: quan hệ ngầm định qua gateway | Gateway Zuul tự route tới mọi service đăng ký Eureka; không dòng code nào nhắc service. Agent lúc nói có, lúc nói không | Bộ quét gateway + trạng thái "ngầm định" | ❌ Luật chưa đạt; chưa ghép vào MVP |
| F4: quan hệ có điều kiện | Quan hệ chỉ có khi bật profile hoặc cờ cấu hình nhưng không được ghi "conditional" | Bộ quét điều kiện + trạng thái "có điều kiện" | 📝 Agent đã làm tốt với annotation (86.6%); điều kiện ngoài Java chưa có cách xử lý; bộ quét chưa ghép |
| F5: quan hệ bịa khi vẽ cho tài liệu | Agent thêm quan hệ "theo khái niệm", ví dụ `ProjectUtils -> MavenProject`, trong khi file nguồn không nhắc class đích lần nào | Kiểm lại từng quan hệ sau khi sinh, lọc bằng chứng | ✅ Có trong MVP; đạt luật trên tập test |

### 3.6. Trạng thái của một quan hệ

Một mũi tên không chỉ có hai trạng thái "có" và "không". Từ F3 và F4, nhóm dùng các trạng thái sau:

| Trạng thái | Nghĩa | Ví dụ thật |
|---|---|---|
| Có (supported) | Code của bản build mặc định cho thấy A dùng B | `private final RoleInitializationService roleInitializationService;` trong `SystemRoleManagerService` (apollo) |
| Có điều kiện (conditional) | Chỉ có khi bật một profile, cờ hoặc cấu hình | apollo `DatabaseDiscoveryService` chỉ bật với `@Profile("database-discovery")` |
| Ngầm định (implicit) | Có lúc chạy, nhưng không có dòng code nào nhắc tên đích | `zuul -> service_b`: `@EnableZuulProxy` + Eureka tự route tới mọi service |
| Gián tiếp (indirect) | A không nhắc B, nhưng class cha của A nhắc B | `DingTalkNotifier` kế thừa `AbstractContentNotifier`, class này mới dùng đích |
| Không có (not_supported) | Không tìm được bằng chứng | Quan hệ cài sai trong sơ đồ cài lỗi |
| Không kiểm được (no_code) | Code của A hoặc B không nằm trong repo | Database, dịch vụ bên ngoài |

### 3.7. Đánh đổi của các quyết định thiết kế chính

| Quyết định | Phương án khác đã thử | Vì sao chọn phương án hiện tại |
|---|---|---|
| Quét deterministic trước, agent sau | Agent kiểm toàn bộ sơ đồ một mình | Agent một mình đúng 94.39% (dev) và 83.58% (test) vì có lần sót âm thầm; quét trước + agent + chạy lại đạt 97.61% và 97.20%. Quét trước không tốn thêm tiền |
| Quét theo tên class trong thân code | Quét theo import như Arrowproof | Theo import đúng 77.7–79.8% ở mức class; thêm bước cùng package thì lên 97.5% / 96.5% |
| Chạy lại có chọn lọc (chỉ quan hệ bị gắn cờ) | Chia sơ đồ lớn cho nhiều lượt agent | Chia nhỏ đạt 97.6%, ngang quét trước + agent, nhưng chi phí gấp 3. Chạy lại có chọn lọc chỉ thêm 9.5% (dev) đến 15.7% (test) |
| Agent thứ hai kiểm lại sơ đồ vừa sinh (G2) | Chỉ giữ quan hệ có trong đồ thị tĩnh của Spoon (G1) | G1 gỡ hết quan hệ bịa nhưng gỡ nhầm 72 quan hệ có thật (exception, kiểu lồng nhau Spoon không đếm). G2 gỡ 73/74 và không gỡ nhầm quan hệ nào |
| Hai vai agent riêng (sinh, kiểm), không thêm agent cho cùng việc | Nhiều agent cùng làm một việc (Code2UML, ArchView) | Không có bằng chứng nhiều agent tốt hơn: trong gói replication của Code2UML, nhiều agent có precision 0.35, một agent 0.671, đắt hơn khoảng 18 lần; bài C4 agents [10] thấy một agent tốt hơn, nhiều agent tốn khoảng 12 lần token |
| Thêm trạng thái "ngầm định", "có điều kiện" | Chỉ có "có" / "không" | Với prompt chỉ có có/không, cùng một cạnh ngầm định bị chia đôi giữa các lần chạy (10 có, 20 không trên 30 lượt). Thêm lựa chọn `implicit` thì agent nhất quán 30/30 |
| Chỉ hỗ trợ Java | Nhiều ngôn ngữ ngay từ đầu | Mọi đáp án và công cụ có nhãn nhóm có đều là Java; không có cách chấm cho ngôn ngữ khác |

## 4. Hiện thực

### 4.1. Phạm vi đã hiện thực tại thời điểm đề xuất

Trước khi xây giao diện hay mở rộng sang microservice, nhóm ưu tiên kiểm phần rủi ro nhất: các cơ chế đã đo rời rạc có ghép được thành một công cụ chạy từ đầu đến cuối không, và khi ghép lại có còn giữ được chất lượng không. Kết quả là bản MVP nhỏ `archcheck.py` (193 dòng Python), chạy bằng một lệnh:

```
python3 -I archcheck.py --repo <repo> --package <java.package> --out <dir> [--spec dac-ta.txt | --diagram so-do.json]
```

| Thành phần | Trạng thái | Ghi chú |
|---|---|---|
| Agent sinh sơ đồ (có hoặc không có đặc tả) | ✅ Đã chạy thật | Prompt lấy từ thí nghiệm sinh sơ đồ class; đặc tả thêm vào cuối prompt |
| Chế độ đánh giá sơ đồ có sẵn | ✅ Đã chạy thật | Nhận JSON danh sách quan hệ hoặc output thô của `claude -p` |
| Quét trước theo tên class | ✅ Đã chạy thật | Bản đơn giản, không cần `build_gt` |
| Quét kế thừa (quan hệ gián tiếp) | ✅ Đã chạy thật | Tối đa 3 tầng, không dùng LLM |
| Agent kiểm + chạy lại có chọn lọc | ✅ Đã chạy thật | Prompt V0 nguyên bản; chạy lại tối đa 1 lần |
| Lọc bằng chứng (±3 dòng) và luật getter | ✅ Đã chạy thật | Bằng chứng không nhắc tên đích thì chuyển sang nhóm gián tiếp / cần xem |
| Xuất Mermaid, báo cáo, JSON | ✅ Đã chạy thật | |
| Bộ quét gateway (F3) | 📝 Có script thí nghiệm, chưa ghép vào MVP | Đã quét 20 repo, nhận ra 2/2 ca F3 thật |
| Bộ quét điều kiện (F4) | 📝 Có script thí nghiệm, chưa ghép vào MVP | Đọc `@Profile`, `@ConditionalOnProperty`, `@ConditionalOnExpression`; chưa đọc YAML, XML, script build |
| Tải repo config riêng (F3) | 📝 Có luật tìm repo config, chưa ghép | Tìm đúng repo config ở 5/5 app tập dev |
| Mức microservice | ❌ Chưa xây | Kế hoạch giai đoạn kế tiếp |
| Giao diện | ❌ Chưa xây | Kế hoạch giai đoạn kế tiếp |

### 4.2. Bằng chứng chạy thật, có số liệu

Chạy thử 4 trường hợp, so với nhãn Spoon:

| Lượt | Đề xuất | Giữ (đúng nhãn) | Bỏ (bỏ nhầm) | Chi phí |
|---|---|---|---|---|
| Sinh, spring-boot-admin `server.notify` | 12 | 12 (12) | 0 (0) | $0.04 |
| Sinh, apollo `portal.service`, có đặc tả | 14 | 14 (14) | 0 (0) | $0.03 |
| Đánh giá sơ đồ cũ của maven | 58 | 41 (38) | 17 (0) | $0.16 |
| Đánh giá sơ đồ cũ của spring-boot-admin | 23 | 23 (14) | 0 (0) | $0.05 |

Ở maven, công cụ bỏ đúng 17/17 quan hệ bịa và không bỏ nhầm quan hệ có thật nào. Hai lượt sinh không có quan hệ bịa chỉ là dao động: khi chạy lặp 4 package × 5 lần (tập dev), lúc sinh có 87/803 quan hệ (10.8%) ngoài nhãn, gần với 9.8% của thí nghiệm F5. Sau khi lọc, không quan hệ nào bị bỏ nhầm (0/20 quan hệ bị bỏ nằm trong nhãn).

Trên tập test riêng (4 package mới chọn theo luật cơ học × 5 lần, luật chốt trước): bỏ nhầm 0/478, không có quan hệ trực tiếp nào thiếu dấu vết trong code, 0/20 lượt lỗi (lượt không xuất ra được kết quả). Chi phí cả tập test $1.89. Chi tiết ở Mục 5.9.

### 4.3. Thách thức kỹ thuật đã gặp và cách xử lý

| Thách thức | Cách xử lý |
|---|---|
| Agent trả JSON hợp lệ nhưng chỉ trả lời một phần sơ đồ (mall: 10/250), không báo lỗi | Đếm số quan hệ đã có kết luận; quan hệ thiếu kết luận được gửi lại cho agent |
| Agent tự ghi "not verified" nhưng vẫn kết luận "not_supported" | Bắt các lý do yếu bằng biểu thức chính quy (regex) và gửi lại quan hệ đó; quét trước nhận các quan hệ có tham chiếu trực tiếp trước khi tới lượt agent |
| Lần chạy lại cũng có thể đi tắt (maven r3 ở tập test: agent ghi "I did not open any file for this edge") | Chưa xử lý. Cách sửa dự kiến là áp lại luật gắn cờ lên lần chạy lại, tối đa 2 vòng. Phải đo trên dữ liệu mới, vì tập test hiện tại đã thành dev cho câu hỏi này |
| Nhãn Spoon không tính `throws`, truy cập static, tham số generic, literal `.class` nên trông như agent "bịa" | Đọc từng dòng code của mọi quan hệ ngoài nhãn còn giữ; tách thành "nhãn sót" khi code có tham chiếu thật. Trên tập test MVP, 26/28 quan hệ ngoài nhãn là nhãn sót |
| Quan hệ đi qua class cha (spring-boot-admin: 36/36 quan hệ ngoài nhãn đều là kế thừa gián tiếp) lẫn vào sơ đồ trực tiếp | Thêm bước quét kế thừa; tách được 10/10 quan hệ gián tiếp ở lượt thử, không cần gọi agent |
| Quan hệ đi qua getter (`projectBuild.getTaskSegment()`) được agent xác nhận dù dòng code không nhắc tên đích | Luật getter (chốt trước tập test): bằng chứng không nhắc tên đích thì vào nhóm gián tiếp / cần xem |
| Bằng chứng agent dẫn ở file khác vẫn được tính (2 quan hệ ở 1 lượt tập test) | Đã tìm ra, chưa sửa. Cách sửa: chỉ tính bằng chứng trong file của A hoặc trong chuỗi kế thừa của A; cần tập test mới để đo |
| "Mặc định" có hai nghĩa ở F4: trong code Eureka bật, theo script build chính thức thì dùng database discovery | Chốt định nghĩa mới: quan hệ có điều kiện là có điều kiện, bất kể mặc định là gì. Định nghĩa được người dùng đồng ý trước khi đo lại |
| Đáp án công bố có nhãn sai (node `user` ánh xạ trùng thư mục; `admin_server -> discovery_server` có `@EnableDiscoveryClient` thật) | Không sửa luật sau khi thấy kết quả; báo riêng phần phân tích độ nhạy, ghi rõ chỉ để đọc |

### 4.4. Phần còn lại để có MVP đầy đủ

1. Mức microservice: ghép bộ quét gateway, bộ quét điều kiện và bước tải repo config vào công cụ.
2. Sửa hai chỗ yếu đã biết: chỉ tính bằng chứng trong file của A; gắn cờ lại lần chạy lại. Mỗi sửa đổi đo trên dữ liệu mới.
3. Giao diện xem sơ đồ và bảng bằng chứng.
4. Phân vai trong nhóm và mốc thời gian chi tiết: `TBD`.

## 5. Đánh giá

### 5.1. Mục tiêu và tiêu chí đánh giá

Câu hỏi chính: hệ thống có cho sơ đồ đúng hơn và đáng tin hơn các cách làm hiện có không, và phải trả thêm bao nhiêu?

Vì nhóm không có chuyên gia đánh giá, nhóm chỉ đo những thuộc tính kiểm được bằng code hoặc bằng đáp án có sẵn. Nhóm không claim về "chất lượng kiến trúc" hay "mức trừu tượng đúng". Các chỉ số:

| Chỉ số | Nghĩa |
|---|---|
| Độ đúng từng quan hệ | Tỉ lệ kết luận (có / không) khớp đáp án |
| Tỉ lệ lần sót âm thầm | Bao nhiêu lần chạy sót từ 3 quan hệ có thật trở lên mà không báo |
| Độ đúng của lần tệ nhất | Thay vì chỉ báo trung bình, báo lần chạy kém nhất của mỗi sơ đồ |
| Tỉ lệ quan hệ bịa | Quan hệ trên sơ đồ mà file nguồn không có tham chiếu nào tới class đích |
| Tỉ lệ gỡ nhầm | Quan hệ có thật bị cơ chế lọc gỡ bỏ |
| Chi phí | USD theo giá API, thời gian chạy |

### 5.2. Phương pháp thực nghiệm

- Dữ liệu: các repo Java thật gồm apollo, mall, JabRef, maven, spring-boot-admin cho mức class; 17 app microservice của microSecEnD cho mức service.
- Đáp án: nhãn Spoon cho quan hệ giữa class; microSecEnD đã làm sạch cho quan hệ giữa service. Sơ đồ cài lỗi 250 quan hệ gồm 150 quan hệ thật, 60 cặp không liên quan và 40 quan hệ đảo chiều.
- Baseline: LLM sinh trực tiếp (số liệu 540 sơ đồ Dokovic), kiểm qua import (luật kiểu Arrowproof), `build_gt`, agent một mình (V0).
- Tách tập dev và tập test. Cơ chế được thiết kế trên tập dev. Tập test là dữ liệu mới, cơ chế chép nguyên từ dev, cùng mã SHA-256.
- Đóng băng: luật đạt/không đạt viết trước khi chạy, mã SHA-256 của prompt và script lưu lại, kiểm lại sau khi chạy.
- Chạy lặp: mỗi cấu hình chạy 5 lần (một số thí nghiệm 10 lần) thay vì một lần, để thấy dao động giữa các lần chạy.
- Agent: Claude Code, model Sonnet, chỉ Read/Grep/Glob.
- Công cụ đo: các Mục 5.3–5.8 đo bằng script thí nghiệm riêng cho từng failure case (quét trước dùng `build_gt`), chưa phải bằng MVP. Mục 5.9 và 5.10 đo trên MVP (5.10 dùng sơ đồ DeepWiki thay cho sơ đồ cài lỗi). Hai bên dùng cùng cơ chế nhưng MVP mới chạy ở mức một package.

### 5.3. So với các baseline trên sơ đồ class

8 sơ đồ class lớn, 2013 quan hệ có nhãn (4 sơ đồ dev, 4 sơ đồ test):

| Cách làm | Tập dev (1013 quan hệ) | Tập test (1000 quan hệ) |
|---|---|---|
| Kiểm chỉ qua import | 77.7% | 79.8% |
| Import + cùng package | 97.5% | 96.5% |
| `build_gt` | 94.3% | 94.8% |
| Agent một mình (V0), trung bình 5 lần | 94.4% | 83.6% |
| Agent một mình, lần tệ nhất mỗi sơ đồ | 81.8% | 63.8% |
| Hệ thống: quét trước + agent + chạy lại | 97.6% | 97.2% |

Ở mức service (5 app microservice): kiểm qua import xác nhận 0/124 cạnh có trong code app; agent xác nhận 543/620 lượt (87.6%), kèm bằng chứng.

📝 Nhãn Spoon cũng là phân tích tĩnh theo tên class, nên tự nhiên gần với cách kiểm tĩnh. Quan hệ giả trong sơ đồ cài lỗi là cặp class ngẫu nhiên, dễ bác. Trên sơ đồ người vẽ, khoảng cách giữa các cách làm có thể nhỏ hơn.

### 5.4. F1: lần chạy sót âm thầm (tập test)

| Sơ đồ | Số lần sót âm thầm (agent một mình) | Điểm ở lần bình thường | Điểm ở lần sót âm thầm, agent một mình | Điểm ở lần sót âm thầm, sau cơ chế |
|---|---|---|---|---|
| apollo | 4/5 | 241/250 | 164–239 | 243–245 ✅ |
| JabRef | 4/5 | 239/250 | 113–234 | 241–246 ✅ |
| maven | 2/5 | 240–245/250 | 119, 145 | 241 ✅, 237 ❌ |
| spring-boot-admin | 0/5 | 242–246/250 | — | — |

- ✅ F1 tái lập trên dữ liệu mới và xảy ra nhiều hơn: 10/20 lần sót âm thầm (tập dev: 2/20).
- ✅ Cơ chế đưa độ đúng tổng từ 83.58% lên 97.20%, chi phí thêm $2.52 (+15.7%).
- ❌ maven r3 chưa về mức bình thường (237 so với 240–245) vì lần chạy lại cũng đi tắt. Theo luật đã chốt, claim phải nói "cứu 9/10 lần sót âm thầm", không nói "mọi lần".
- Mọi lần sót âm thầm nặng đều rẻ bất thường: $0.20–0.52 so với $0.8–1.3 ở lần bình thường.

### 5.5. F5: quan hệ bịa khi sinh sơ đồ cho tài liệu

| | Tập dev | Tập test | Luật chốt trước |
|---|---|---|---|
| Quan hệ không có tham chiếu | 74/1205 (6.1%) | 85/864 (9.8%) | ≥ 3% ✅ |
| Agent kiểm lại gỡ được | 73/74 | 81/85 (95.3%) | ≥ 80% ✅ |
| Gỡ nhầm quan hệ có thật | 0/1131 | 2/779 (0.3%) | ≤ 2% ✅ |

Kiểm tay 6 quan hệ bị thêm nhiều nhất ở tập dev: file nguồn không nhắc tên class đích lần nào, kể cả trong comment.

### 5.6. F2: sót quan hệ cùng package

Phân tích lại 40 lần chạy có sẵn (không gọi LLM, $0), bỏ các lần sót âm thầm của F1, còn 28 lần bình thường:

| | Bị sót |
|---|---|
| Quan hệ cùng package | 12/1396 (0.86%) |
| Quan hệ khác package | 1/2481 (0.04%) |

Cùng package bị sót nhiều gấp khoảng 21 lần. Phép kiểm Fisher một phía cho p = 0.00004, nghĩa là chênh lệch này gần như không thể do ngẫu nhiên. Nguyên nhân chính (6/12 lần) là agent kết luận theo import. Quét trước chặn được hết 11 lần sót thật.

### 5.7. F3: quan hệ ngầm định qua gateway

- Tập test F3 (8 app mới, chuyển file config ra ngoài repo, 3 điều kiện × 5 lần): F3 tái lập (`zuul -> service_b` bị nhận 5/5 lần chỉ từ mặc định của framework). Hai cơ chế cũ (tải config, cho phép `unknown`) đều không đạt luật. Tải config tăng tỉ lệ cạnh có trích được file config từ 12% lên 84%.
- Đi sâu: F3 là quan hệ ngầm định. Thêm lựa chọn `implicit` vào prompt thì cạnh ngầm định được ghi đúng 30/30 (prompt gốc: 10 có, 20 không). Cạnh khai báo vẫn được nói có 92.1%.
- 📝 Theo luật đã chốt, cơ chế không đạt vì cạnh bị chặn bị nhận 13.3% (ngưỡng 10%). 5/6 lần trượt là cùng một cạnh mà nhãn của bộ quét sai (agent đúng: Spring Boot Admin client chỉ bật ở profile `kubernetes`).

### 5.8. F4: quan hệ có điều kiện

Quét 20 repo Spring tìm được 29 class bị khóa theo điều kiện ở 4 repo. Trên 70 quan hệ có điều kiện bằng annotation, đo 10 lần: agent ghi đúng "conditional" 303/350 lượt (86.6%, ngưỡng 80%), ghi nhầm "conditional" cho quan hệ không điều kiện 3.7% (ngưỡng 10%). Kết luận: agent làm tốt khi điều kiện nằm trong annotation Java. F4 thu hẹp về điều kiện nằm ngoài Java (script build, YAML, XML), như ca gốc ở `scripts/build.sh` của apollo.

📝 Agent không ổn định ở một phần quan hệ: apollo có 20/50 quan hệ đổi kết luận giữa các lần chạy. Dùng bộ quét làm lớp chính có thể chặn phần này, nhưng chưa đo.

### 5.9. Tập test của MVP

| Chỉ số | Kết quả | Ngưỡng chốt trước |
|---|---|---|
| Bỏ nhầm quan hệ có thật | 0/478 (0.00%) | ≤ 2% |
| Quan hệ trực tiếp không có dấu vết trong code | 0 | 0 |
| Lượt lỗi (không xuất ra được `result.json`) | 0/20 | ≤ 2 |

Kết luận theo luật: ✅ đạt. Trong 20 lượt, MVP đề xuất 631 quan hệ, bỏ 62, giữ 565 ở nhóm trực tiếp, đưa 4 vào nhóm gián tiếp / cần xem. Trong 28 quan hệ khác nhau được giữ mà nhãn không có, 26 là nhãn Spoon sót (12 kiểu exception trong `throws`, 9 truy cập static, 3 tham số generic, 2 literal `.class`); 2 quan hệ đi qua getter lọt vào nhóm trực tiếp vì bằng chứng ở file khác vẫn được tính (Mục 4.3).

### 5.10. Thử trên sơ đồ DeepWiki (công cụ thật)

Để nối chỗ hở ở Mục 1.5, nhóm chạy MVP trên sơ đồ DeepWiki của apollo, spring-boot-admin, mall (lấy qua MCP chính thức của DeepWiki), nhãn Spoon trên đúng bản code mới nhất, 5 lượt mỗi repo, luật chốt trước. Chỉ 243 mũi tên class → class (khoảng 7% sơ đồ) chấm được. maven, JabRef (Spoon không chạy trên code mới) và GitDiagram (vẽ ở mức khái niệm) đã khảo sát nhưng không chấm được.

| Chỉ số | Kết quả | Ngưỡng |
|---|---|---|
| Mũi tên không căn cứ theo Spoon | 101/243 = 41.6% | ≥ 3% ✅ |
| Bỏ nhầm mũi tên có thật | 0/540 lượt | ≤ 2% ✅ |
| Gỡ mũi tên không căn cứ | 85.0% | ≥ 80% ✅ |
| Lượt lỗi | 0/15 | ≤ 2 ✅ |

Đạt theo luật, nhưng luật đo chưa đúng thứ cần đo:
- 📝 Ngưỡng 3% chỉ là điều kiện để có cái mà đo; bỏ nhầm 0/540 phần lớn được bảo đảm bởi bước quét trước.
- 📝 Phân tích sau (chỉ để đọc): nhiều mũi tên "không căn cứ" là quan hệ có thật khi chạy (ước lượng theo đồ thị Spoon 61/101; nhãn tay ở Mục 5.11 hiệu chỉnh còn 30 đúng khi chạy, thêm 9 tùy cấu hình), chủ yếu qua interface (controller gọi interface, mũi tên vẽ tới bản `Impl`). Vì vậy 85% "gỡ được" có lẫn việc bỏ mũi tên đúng theo nghĩa runtime.
- ✅ Có mũi tên sai thật: kiểm tay 12 mũi tên không có đường nối nào, khoảng 4 sai rõ, phần lớn là nhầm sang class tên gần giống (`StatusUpdater` dùng `InstanceRepository`, sơ đồ vẽ `InstanceRegistry`). Mẫu nhỏ, chưa suy ra tỉ lệ.
- 📝 Công cụ lúc giữ lúc bỏ mũi tên qua interface (giữ 96/170 lượt). Nhóm chưa chốt quy ước cho loại mũi tên này.

Chi tiết: REPORT, TN14. Chi phí $4.90.

### 5.11. Nhãn tay ở vùng script không thấy

Trong 101 mũi tên DeepWiki mà Spoon và script tìm tên không thấy, nhóm gán nhãn tay (bản nháp do Claude gán, chưa có người kiểm thứ hai) theo câu hỏi "khi chạy với cấu hình mặc định, A có gọi hoặc dùng B không". Kết quả: 30 mũi tên đúng khi chạy (qua interface, đăng ký listener, bản cài đặt), 9 đúng tùy cấu hình, 62 không đúng ở mức class.

| Cách làm | Giữ đúng (30) | Bỏ đúng (62) | Độ đúng |
|---|---|---|---|
| Script tìm tên | 0% | 100% | 67.4% |
| Script dò đường qua interface trong Spoon | 90% | 81% | 83.7% |
| Công cụ (5 lượt) | 69% | 100% | 89.8% |

- ✅ Công cụ không giữ sai mũi tên nào (0/310 lượt) ở vùng script tĩnh không thấy. Đây là số đo không phụ thuộc vào việc nhãn và bước quét cùng là phân tích tĩnh.
- 📝 Công cụ không ổn định ở mũi tên qua listener (6/7 mũi tên đổi kết luận giữa các lượt) và qua bản cài đặt của interface nguồn (6/8). Mũi tên tới bản cài đặt duy nhất của interface thì ổn định (61/65 lượt).
- 📝 Dữ liệu là dev (công cụ đã chạy trên đúng 101 mũi tên này); cần repo mới để khẳng định.

Chi tiết: REPORT, TN15.

### 5.12. Pilot đặc tả ↔ code

Trên tài liệu kiến trúc của MediaStore và TeaStore (benchmark ArDoCo), theo luật chốt trước: **chưa đạt**. Tìm được 1 câu tài liệu mâu thuẫn với cấu hình mặc định của code (MediaManagement lấy file từ TagWatermarking); agent kiểm câu khẳng định khớp đáp án 93.3%; LLM tự rút câu khẳng định chỉ đạt 58.3% recall, chủ yếu vì luật rút tay của nhóm có bước mở rộng không có trong prompt. Hai tài liệu chỉ có 3 và 6 câu khẳng định quan hệ, còn code có 24/32 quan hệ mà tài liệu không nhắc. Chi tiết: REPORT, TN16.

### 5.13. Khoảng tin cậy sơ bộ

Khoảng tin cậy Wilson 95% cho biết tỉ lệ thật có thể nằm trong khoảng nào khi số lần đo còn ít:

| Tỉ lệ | Khoảng |
|---|---|
| Lần sót âm thầm, tập test 10/20 | 30–70% |
| Lần sót âm thầm, tập dev 2/20 | 3–30% |
| Cơ chế cứu được 9/10 | 60–98% |
| Quan hệ bịa khi sinh 85/864 | 8–12% |
| Agent kiểm lại gỡ được 81/85 | 89–98% |

Các lần chạy cùng một sơ đồ không độc lập hẳn (tỉ lệ sót âm thầm phụ thuộc repo, từ 0/5 đến 4/5), nên đây là khoảng lạc quan. Báo cáo chính thức cần phân tích theo sơ đồ hoặc thêm sơ đồ.

### 5.14. Giới hạn của phần đánh giá

- Chỉ Java/Spring, chỉ model Sonnet.
- Nhãn Spoon và các bộ quét là phân tích tĩnh, khớp theo tên class; đã thấy nhãn sai do trùng tên (JabRef `Dialog`).
- Phần lớn sơ đồ là sơ đồ cài lỗi, không phải sơ đồ người vẽ.
- Chưa có người kiểm thứ hai cho nhãn và các phát hiện kiểm tay.
- Một số tập nhỏ: 6 cạnh ngầm định (F3), 1 quan hệ có điều kiện ngoài Java (F4).
- Tỉ lệ đi tắt trên tập test (10/20) cao hơn nhiều tập dev (2/20); nguyên nhân chưa rõ.

## 6. Kết luận

### 6.1. Đóng góp (đề xuất, chờ giảng viên duyệt)

1. Một công cụ sinh và kiểm sơ đồ kiến trúc trong đó mỗi mũi tên đều có bằng chứng đã được máy kiểm lại. Hiện có MVP mức class cho một package (bỏ nhầm 0/478 trên tập test). Các cơ chế bên trong đã đo riêng trên tập test: cứu 9/10 lần sót âm thầm (83.58% → 97.20%), gỡ 95.3% quan hệ bịa với gỡ nhầm 0.3%. Còn phải chứng minh lại khi chạy toàn bộ trong công cụ, trên sơ đồ lớn và mức microservice.
2. Năm failure case của agent mạnh khi làm sơ đồ kiến trúc (F1–F5), mỗi case có ví dụ thật, được đo lặp lại, và có cơ chế xử lý đã đo.
3. Đánh giá có hệ thống các cách làm hiện có trên cùng dữ liệu có nhãn: LLM sinh trực tiếp, kiểm qua import, `build_gt`, agent một mình. Các công cụ kiểm qua import được đo trên 2013 quan hệ mức class và 137 quan hệ mức service; trước đó nhóm chưa thấy đánh giá có hệ thống nào cho chúng.
4. Ở vùng quan hệ mà script tĩnh không thấy (qua interface, listener, bản cài đặt), công cụ không giữ sai mũi tên nào trên 101 mũi tên DeepWiki có nhãn tay (bản nháp), và giữ đúng 69% mũi tên đúng khi chạy.
5. Thêm trạng thái "có điều kiện", "ngầm định", "gián tiếp" cho quan hệ trên sơ đồ. Hiện "gián tiếp" đã có trong MVP; "có điều kiện" do agent gán; "ngầm định" mới ở dạng thí nghiệm và luật chưa đạt.

### 6.2. Đối chiếu với câu hỏi ở Mục 1

| Câu hỏi | Trả lời từ số liệu |
|---|---|
| Sơ đồ do LLM sinh sai ở đâu? | LLM chỉ đọc code: precision 0.705, recall 0.205. Agent có công cụ vẽ tốt hơn hẳn, nhưng khi vẽ cho tài liệu vẫn thêm 6–10% quan hệ không có tham chiếu |
| Công cụ kiểm hiện có gãy ở đâu? | Kiểm qua import sót quan hệ cùng package (381/422 lần sót) và không thấy quan hệ giữa service (0/137) |
| Agent mạnh nhất còn sai ở đâu? | Sót âm thầm 10/20 lần trên tập test; sót quan hệ cùng package; xử lý không nhất quán quan hệ ngầm định và có điều kiện |
| Hệ thống của nhóm sửa được bao nhiêu? | Đo bằng script thí nghiệm: F1 cứu 9/10, F5 gỡ 95%, F2 chặn hết; F4 agent làm tốt với annotation; F3 có cách nhất quán nhưng luật chưa đạt |

### 6.3. Giới hạn tổng thể

- Phạm vi MVP hiện tại: Java, mức class trong một package.
- Agent kiểm mới chạy lại một lần; lần chạy lại cũng có thể đi tắt.
- Không có chuyên gia đánh giá. Giảng viên lưu ý ngày 2026-10-30 rằng đánh giá phải dùng chuyên gia, không nhờ người thường. Mâu thuẫn này chưa giải quyết.
- Tên đề tài nhấn mạnh "đa tác tử", nhưng bằng chứng hiện có không cho thấy nhiều agent tốt hơn một agent. Nhóm sẽ giữ phần này làm ablation và báo kết quả trung thực.

### 6.4. Hướng phát triển tiếp theo

1. Mở rộng MVP sang mức microservice: ghép bộ quét gateway, bộ quét điều kiện, tải repo config.
2. Sửa hai chỗ yếu (bằng chứng ở file khác, lần chạy lại đi tắt) và đo trên dữ liệu mới.
3. Mở rộng bộ quét điều kiện sang YAML, XML, script build.
4. Ablation: một agent so với hai vai agent; có và không có từng khối.
5. Phân tích thống kê chính thức theo sơ đồ; thêm người kiểm thứ hai cho nhãn.
6. Xây giao diện xem sơ đồ và bằng chứng.

### 6.5. Câu hỏi cần giảng viên quyết định

1. Có chấp nhận dạng đóng góp "công cụ + đánh giá có hệ thống" khi agent mạnh đã kiểm đúng 97–99% ở lần chạy bình thường không?
2. Có đồng ý chỉ claim những gì kiểm được bằng code (không có chuyên gia) không?
3. Có đồng ý không claim nhiều agent tốt hơn một agent, chỉ báo ablation trung thực không?
4. Nhu cầu suy ra từ khảo sát và phàn nàn công khai (Mục 1.5) có đủ không, hay nhóm cần đo trên sơ đồ do công cụ thật (GitDiagram, DeepWiki) sinh ra?
