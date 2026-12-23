# Thí nghiệm: LLM có phát hiện được chỗ lệch mô hình↔code ở mức quan hệ không? (2026-12-23)

Trạng thái: **khám phá**, mỗi cấu hình chạy 1–2 lần. Đây không phải kết luận.

## Thiết lập

- **Input:** mô tả mô hình lấy từ PCM (component, thư mục code theo gold standard, các quan hệ; [model_*.txt](drift/)) cùng với code đúng commit của benchmark.
- **Nhiệm vụ:**
  1. Với từng quan hệ của mô hình, chọn một trong `supported`, `not_found`, `contradicted`, `unclear`.
  2. Liệt kê các phụ thuộc có trong code mà mô hình thiếu, kèm evidence.
- **Cấu hình:** B1 (đưa code làm phẳng, không cho tool) trên MediaStore và TeaStore; B2 (tác tử đơn, Read/Grep/Glob) lặp 2 lần trên cả 4 dự án. Model sonnet, chạy bằng subscription.
- **Đáp án dựng deterministic từ code** ([drift/answer_key.json](drift/answer_key.json)), xem [02-ardoco](02-ardoco.md). Những quan hệ không kiểm được thì bỏ khỏi phần chấm.
- **Kết quả thô:** [drift/runs/score-all.txt](drift/runs/score-all.txt).
- **Sự cố:** lượt chạy đầu dính lỗi script (bash 3.2 không có mảng kết hợp), nên 8/10 lần dùng nhầm code BigBlueButton. Các lần này được giữ ở [drift/runs-invalid-wrong-code/](drift/runs-invalid-wrong-code/README.txt) làm **đối chứng âm vô tình**: khi đưa nhầm code, LLM trả `not_found` cho mọi quan hệ và **không bịa ra evidence nào**.

## Kết quả

| Dự án | Cấu hình | Gắn cờ đúng quan hệ sai của mô hình (TP/FP/FN) | Tìm ra quan hệ mô hình thiếu (recall) | Đề xuất ngoài đáp án | Evidence hợp lệ |
|---|---|---|---|---|---|
| MediaStore | B1 | 2/0/0 | 3/3 | 0 | 40/40 |
| | B2 ×2 | 0/0/2 và 2/0/0 | 3/3, 3/3 | 1, 0 | 100% |
| TeaStore | B1 | 3/0/0 | 10/10 | 8 | 34/34 |
| | B2 ×2 | 3/0/0, 3/0/0 | 8/10, 9/10 | 1, 3 | 100% |
| TEAMMATES | B2 ×2 | (không có quan hệ sai để bắt) | 5/13, 9/13; **cả 2 lần đều tìm ra `Logic → UI`** | 0 | 100% |
| BigBlueButton | B2 ×2 | (không có quan hệ sai để bắt) | 1/2, 1/2 (cả 2 lần sót `HTML5 Client → WebRTC-SFU`) | 0 | 100% |

Không có lần nào gắn cờ nhầm một quan hệ mà code hỗ trợ (FP = 0 ở cả 10 lần chạy hợp lệ).

## Diễn giải

1. **Giả thuyết "LLM không phát hiện được lệch mức quan hệ" KHÔNG được ủng hộ** trên 4 dự án nhỏ này. Chỉ một prompt (B1) đã bắt đủ quan hệ sai ở MediaStore và TeaStore. Lần B2-r1 trên MediaStore không gắn cờ 2 quan hệ mà chọn `unclear`, với lý do hợp lý là chuỗi download được cấu hình lúc chạy.
2. **Đáp án do mình dựng deterministic lại thiếu.** 8 quan hệ "ngoài đáp án" ở TeaStore B1 đều có thật trong code, gồm 3 quan hệ service đăng ký với Registry (`ImageProviderStartup.java:66`…) và 4 quan hệ kế thừa `AbstractRecommender` (`SlopeOneRecommender.java:31`…). Nghĩa là **chính đáp án mới là điểm yếu của việc đánh giá**, không phải LLM. Ở mức quan hệ, đáp án của người làm cũng như của mô hình PCM đều không đầy đủ.
3. **Evidence đúng vị trí nhưng có thể sai chủ thể.** Ví dụ quan hệ `WebUI → Recommender` trích một file trong `registryclient`, thuộc thư viện chứ không thuộc WebUI. Bước kiểm tra "file và dòng có tồn tại" không bắt được lỗi này. Cần kiểm chứng **nội dung** evidence: dòng trích có thuộc component nguồn không, và có nhắc tới component đích không.
4. **Kết quả dao động giữa các lần chạy:** TEAMMATES đạt recall 5/13 rồi 9/13, MediaStore lúc gắn cờ lúc chọn `unclear`. Muốn so sánh cấu hình phải chạy lặp.
5. **Kênh lúc chạy vẫn khó:** `HTML5 Client → WebRTC-SFU` (một websocket tới URL lấy từ cấu hình) bị sót cả 2 lần.

## Ý nghĩa với đề tài (giả thuyết)

Gap dịch từ "LLM không làm được" sang **"không đánh giá được LLM làm tốt đến đâu"**:
- Chưa có ground truth quan hệ đầy đủ và có bằng chứng trong code. PCM sai so với code, còn đáp án do người dựng thì thiếu.
- Chưa có cách kiểm chứng nội dung evidence một cách deterministic.
- Trên 4 dự án nhỏ, baseline đơn giản đã gần trần. Muốn thấy giá trị của multi-agent thì phải đi tới repo lớn hơn, kênh lúc chạy, hoặc yêu cầu độ ổn định giữa các lần chạy.

Hướng có thể kiểm chứng khách quan: **dựng GT quan hệ bằng hợp nhất có kiểm chứng** (static analysis + nhiều lần chạy LLM + kiểm tra evidence deterministic), rồi đo xem mỗi nguồn bỏ sót gì. Đây là ứng viên gap G2 (benchmark có truy vết) kết hợp G1a.
