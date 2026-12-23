# Báo cáo gửi thầy: kết quả khảo sát đề tài sơ đồ kiến trúc (2026-12-24)

Thưa thầy,

Nhóm đã chạy baseline và tìm chỗ gãy cho đề tài đã đăng ký ("Hệ thống đa tác tử có kiểm chứng bằng bằng chứng để sinh và đánh giá sơ đồ kiến trúc phần mềm từ mã nguồn và đặc tả ngôn ngữ tự nhiên"). Kết quả cho thấy các hệ thống có sẵn, nhất là một agent đọc code như Claude Code, đã làm tốt gần hết những gì đề tài yêu cầu. Nhóm xin báo cáo theo 5 ý dưới đây và xin ý kiến thầy về phạm vi đề tài.

LLM chạy bằng `claude -p` (Sonnet). Chi phí ghi theo giá API.

## 1. Đã chạy thử những hệ thống nào

| Loại | Hệ thống |
|---|---|
| Sinh sơ đồ từ code | Code2DFD (không dùng LLM), CIAO, ArchView, Code of Theseus, Code2UML, B1 (LLM sinh trực tiếp một lượt), B2 (một agent Claude Code đọc repo) |
| Kiểm sơ đồ với code | V0 (Claude Code kiểm từng quan hệ), V1 (chỉ dựa vào import, mô phỏng công cụ Arrowproof), V2 (bộ kiểm Spring Cloud của nhóm), `build_gt.py` (bộ kiểm dựa trên luật của nhóm, không dùng LLM) |
| Dữ liệu chấm lại | 540 sơ đồ class công khai của luận văn Dokovic & Rakocevic (2026); R2ABench |

Repo đã dùng: MediaStore, TeaStore, TEAMMATES, BigBlueButton, JabRef (benchmark ArDoCo), 17 app microSecEnD, apollo, mall, maven.

## 2. Các hệ thống đó giải quyết được những yêu cầu nào của đề tài

| Yêu cầu trong đề tài | Kết quả đo được |
|---|---|
| Sinh sơ đồ từ code, mức service | Gần trần: CIAO P/R 1.00/1.00 trên MediaStore và TeaStore, đúng 6/6 quan hệ trên apollo; B2 đúng 12/12 trên mall; Code2DFD P/R 0.97/0.78 trên 17 app |
| Kiểm chứng sơ đồ với code | V0 đúng 27/28 trên sơ đồ do chủ repo apollo và mall vẽ; 118/125 trên sơ đồ class; 97–99% trên 3 repo mới (250 quan hệ mỗi repo); 0/300 quan hệ giả cài vào bị nhận nhầm |
| Bằng chứng cho từng quan hệ | Trích dẫn của LLM 100% đúng file và dòng có thật (328 trích dẫn); của V0: 62/64 và 183/185 |
| Đa tác tử so với một agent | Gói replication của Code2UML: multi-agent precision 0.35, single-agent 0.671, đắt hơn khoảng 18 lần. Bài C4 agents (arXiv 2510.22787) và bài Anthropic thầy gửi ngày 31/10 cũng nghiêng về một agent |
| Đặc tả ngôn ngữ tự nhiên | Thêm tài liệu kiến trúc (SAD) vào code **không làm sơ đồ thay đổi** (MediaStore, TeaStore, 4 cấu hình cho cùng điểm). LLM phát hiện được quan hệ của mô hình lệch code: bắt đủ ở MediaStore và TeaStore, 0 lần gắn cờ nhầm trong 10 lượt |

## 3. Tiêu chí đánh giá đã dùng

- Đáp án có bằng chứng trong code (file:dòng), dựng bằng bộ kiểm không dùng LLM; ở mức class dùng nhãn Spoon.
- Precision, recall theo quan hệ; tỉ lệ kết luận đúng của bộ kiểm; tỉ lệ trích dẫn đúng.
- Đóng băng prompt, script chấm và nhãn bằng SHA-256 trước mỗi lượt chạy.
- Độ ổn định: chạy lại 3 lần, 0/153 quan hệ đổi kết luận.
- Chi phí mỗi lượt.

## 4. Kết quả cho thấy phương án ban đầu không còn nhiều chỗ cải thiện

- **Kiểm chứng (lõi của đề tài):** agent có sẵn đạt 97–99%. Các chỗ hở nhóm tìm được đều sửa được bằng prompt hoặc chia nhỏ sơ đồ, không cần hệ thống mới:
  - kết quả không ổn định;
  - lệch quy ước chấm;
  - đi tắt khi sơ đồ lớn: 1/3 lần ở sơ đồ 263 quan hệ.
- **Kết hợp bộ kiểm của nhóm với agent** trên 1013 quan hệ: 97.5%, so với 96.4% khi chỉ dùng agent. Chỉ tăng khoảng 1 điểm, chi phí giảm còn khoảng một nửa ($1.66 so với $2.94).
- **Sinh sơ đồ mức service:** baseline đã gần đúng hết, nên khó chứng minh một hệ thống mới tốt hơn.
- **Đa tác tử:** mọi số liệu nhóm có đều nghiêng về một agent.
- **Công cụ cùng hướng trên thị trường** (Arrowproof, CodeBoarding, GitDiagram, Swark...) chỉ dựa vào import hoặc không kiểm chứng. Nhưng chính Claude Code đã làm tốt hơn các công cụ đó.

## 5. Vì sao nhóm chưa xác định được đóng góp kỹ thuật

- Câu hỏi "có xây được hệ thống multi-agent sinh và kiểm sơ đồ không" đã được trả lời: được, và một agent có sẵn đã làm tốt. Xây lại các agent đó không tạo ra đóng góp nghiên cứu.
- Câu hỏi "có phương pháp mới giải quyết hạn chế mà hệ thống hiện có chưa giải quyết tốt không": ở những chỗ đã đo, nhóm chưa tìm ra.
- Hai chỗ **chưa đo**:
  - **Agent sinh sơ đồ mức class:** con số thấp hiện có (recall 0.205) là của LLM sinh một lượt, chưa phải của agent.
  - **Đặc tả → sơ đồ khi không có code:** không có đáp án khách quan, và nhóm không có chuyên gia để đánh giá.

## Nhóm xin ý kiến thầy

1. Nhóm có nên điều chỉnh câu hỏi nghiên cứu hoặc phạm vi trong đề tài đã đăng ký, hay đổi đề tài? Nếu đổi thì thủ tục thế nào?
2. Thực tập và khóa luận có dùng chung một đề tài không?

Số liệu gốc và script của mọi lượt chạy nằm trong thư mục [luu-tru/architecture-recovery/](00-tom-tat.md) của nhóm. Bảng số liệu đầy đủ: [báo cáo baseline](bao-cao-baseline-architecture-recovery-2026-12-23.md) và [các thí nghiệm kiểm sơ đồ](pilot/kiem-so-do/README.md).
