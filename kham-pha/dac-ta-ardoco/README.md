# Pilot đặc tả ↔ code trên ArDoCo (MediaStore, TeaStore)

Chạy ngày 2026-12-24 · $1.07 theo giá API · 16 lượt (agent kiểm 2 dự án × 5, LLM rút câu 2 dự án × 3) · Đóng băng trước khi chạy: [PREREG.md](PREREG.md), [prereg_sha256.txt](prereg_sha256.txt) (kiểm lại: 8/8 OK)

## Kết luận theo luật: CHƯA ĐẠT

| Luật | Kết quả | Ngưỡng |
|---|---|---|
| R1: câu khẳng định trong tài liệu mâu thuẫn với code | 1 | ≥ 1 ✅ |
| R2: agent kiểm khớp đáp án có bằng chứng | 42/45 lượt = 93.3% | ≥ 80% ✅ |
| R3: LLM tự rút câu khẳng định (recall so với danh sách tay) | 58.3% | ≥ 80% ❌ |

- ✅ **Tìm được một chỗ tài liệu nói sai so với code.** SAD của MediaStore câu 17: *"the MediaManagement component forwards these audio files from the TagWatermarking component to the user"*. Đáp án có bằng chứng: không có quan hệ `MediaManagement -> TagWatermarking`. Agent bác câu này ở 3/5 lượt, dẫn đúng `ejbconfig.xml:40-49`: interface `IDownload` của MediaManagement được nối tới MediaAccess, không tới TagWatermarking.
- 📝 Hai lượt còn lại agent ghi `conditional`, lý do là cấu hình EJB có thể nối lại `IDownload` sang TagWatermarking. Lý do này có thể đúng, nên mâu thuẫn ở đây là giữa tài liệu và **cấu hình mặc định**.
- 📝 Một lượt (MediaStore r5) agent bỏ trống kết luận cho `MediaAccess -> DB`. Đây là F1 (lần chạy sót) ở dạng nhỏ.
- ❌ R3 trượt chủ yếu do luật nhóm tự viết không khớp prompt: 5/6 câu khẳng định của TeaStore là câu mở rộng ("service instances register themselves at the registry" → 5 service), còn prompt rút câu dặn chỉ tính câu nêu đủ tên hai component. Trên các câu không mở rộng, LLM rút đúng 4/4 ở mọi lượt (chỉ để đọc, không đổi luật).

## Phát hiện quan trọng hơn kết luận: tài liệu nói về quan hệ rất ít

| | MediaStore | TeaStore |
|---|---|---|
| Số câu trong SAD | 37 | 43 |
| Câu khẳng định quan hệ, nêu rõ tên (rút tay) | 3 quan hệ, 7 câu | 1 quan hệ (3 câu) + 5 quan hệ mở rộng từ 2 câu |
| Câu chỉ ngầm nói tới component (không chấm) | 4 | 6 |
| Quan hệ có trong code (đáp án verified) mà SAD không nhắc | 9/11 | 15/21 |

Đối chiếu đặc tả với code ở đây chủ yếu cho ra chiều ngược lại: **code có 24/32 quan hệ mà tài liệu không nhắc**. Chiều này lấy được từ đáp án hoặc output của công cụ, không cần LLM rút câu.

## Cách làm

- Câu khẳng định rút tay theo luật trong PREREG ([claims_tay.json](claims_tay.json)): chỉ câu nêu rõ tên hai component; câu nói chung về "service instances" thì mở rộng; câu ngầm ghi riêng.
- Đáp án: `build_gt` đã dựng từ trước (2026-12-23), có bằng chứng `file:dòng`.
- Agent kiểm: prompt V0, component kèm thư mục code theo bảng ánh xạ của benchmark ([run.py](run.py)).
- LLM rút câu: [prompt_extract.txt](prompt_extract.txt), chỉ thấy văn bản và danh sách component, không thấy code.
- Chấm: [score.py](score.py).

## Ý nghĩa cho đề tài (phần "đặc tả ngôn ngữ tự nhiên")

- Kiểm câu khẳng định của tài liệu bằng code làm được: agent khớp đáp án 93%, và đã tìm ra một câu sai.
- Nhưng tài liệu kiến trúc của hai benchmark có rất ít câu khẳng định quan hệ (3 và 6). Với dữ liệu này, phần đặc tả khó thành một phương pháp có đánh giá riêng.
- Hướng dùng được cho sản phẩm: đặt tài liệu cạnh sơ đồ có bằng chứng, đánh dấu (a) câu tài liệu nói mà code không có, (b) quan hệ code có mà tài liệu không nhắc. Phần (b) chiếm đa số và không phụ thuộc vào việc rút câu.

## Giới hạn

- 2 dự án nhỏ, 9 câu khẳng định (5 là mở rộng), 1 câu mâu thuẫn.
- Luật rút câu viết sau khi đã đọc SAD một lần; người rút tay là Claude, chưa có người kiểm thứ hai.
- Luật mở rộng câu "service instances" không có trong prompt rút câu, làm R3 trượt; không chỉnh lại trên cùng dữ liệu.
- Đáp án `build_gt` coi DB là "sink" và có quy ước riêng cho quan hệ không có chủ trong code (FileStorage).
