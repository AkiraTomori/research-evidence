# Bốn chỗ hở của V0 (nhờ agent kiểm sơ đồ): chỗ nào là phần khó thật?

[← Mức service](../README.md) · [← Cấp class](../class/README.md) · Chạy ngày 2026-12-24 · Trạng thái: thăm dò

## Câu hỏi

V0 (Claude Code sonnet, chỉ Read/Grep/Glob) đã kiểm đúng 27/28 quan hệ ở mức service và 118/125 ở cấp class. Còn 4 chỗ nghi là hở. Với mỗi chỗ: hở thật không, và **chỉ sửa prompt có hết không**? Sửa prompt mà hết thì đó không phải phần khó của đề tài.

## Cách làm

- Đầu vào: [make_inputs.py](make_inputs.py). Prompt dặn thêm: [prompt_v0_build.txt](prompt_v0_build.txt) (TN2, viết chung cho mọi repo, không nhắc tên apollo hay file cụ thể), [prompt_v0_conv.txt](prompt_v0_conv.txt) (TN4b). Runner: [run_v0p.sh](run_v0p.sh), cùng cờ với V0 gốc.
- Đóng băng: [prereg_sha256.txt](prereg_sha256.txt) ghi trước khi chạy TN2–TN4b. TN1 dùng nguyên cấu hình đã đóng băng trước đó. Lần chạy đầu của TN2–TN4b hỏng vì lệnh gọi thiếu tham số thư mục tạm (không có output, không tốn tiền); chạy lại với cùng file đã đóng băng.
- Chấm: [score_all.py](score_all.py). Output thô ở `runs/` (TN2–TN4b), `../runs/V0-*-r2|r3` và `../class/runs/V0-*-r2|r3` (TN1).
- Chi phí mới: $3.57 theo giá API (TN1 $1.76, TN2 $0.64, TN3 $0.64, TN4b $0.53).

## Kết quả

| # | Chỗ hở | Kết quả | Phần khó thật? |
|---|---|---|---|
| 1 | Ổn định | 3 lần chạy trên 6 sơ đồ (153 quan hệ): **0 quan hệ đổi kết luận**; điểm từng lần giống hệt | **Không** (ở cỡ sơ đồ này) |
| 2 | Bản build mặc định | Prompt gốc: sai ở apollo sau PR #5580 cả 3/3 lần (nói "supported" cho quan hệ chỉ đúng ở chế độ Eureka); đúng ở commit trước PR. Prompt dặn đọc build mặc định: nhận ra đúng ở cả hai commit ("default database-discovery mode… only the non-default Eureka mode"), nhưng ghi nhãn "not_supported" thay vì "conditional"; mall vẫn 21/21 | **Một phần**: sửa prompt giúp V0 tìm ra bản build mặc định, nhưng vẫn lẫn loại nhãn. Mới có 1 trường hợp nên chưa đủ kết luận |
| 3 | Sơ đồ lớn (263 quan hệ, 71 class, gộp mọi sơ đồ maven) | V0 241/263 (91.6%), build_gt 244/263 (92.8%). V0 trả lời đủ 263, nhưng **bỏ sót 9 quan hệ có tham chiếu trực tiếp rõ ràng**, tự ghi "I did not open Result", "I did not confirm this" (24 lần trong output). Ví dụ `DefaultProjectBuildingRequest.java:46` `private MavenProject project;` bị V0 ghi "No reference found". Ở sơ đồ ≤ 48 quan hệ, V0 không sót quan hệ đúng nào (89/89) | **Có**: agent đơn không đọc hết khi sơ đồ lớn, và đoán thay vì mở file |
| 4 | Quy ước | (a) Chấm lại cùng output: theo Spoon 118/125; theo "trực tiếp" 122/125; theo "trực tiếp + gián tiếp" 125/125. Toàn bộ chỗ lệch là do quy ước. (b) Ghi quy ước "chỉ trực tiếp" vào prompt: 125/125, loại đúng 3/3 quan hệ gián tiếp (prompt gốc loại 0/3) | **Không**: ghi quy ước vào prompt là V0 theo đúng |

## Đọc kết quả thế nào

- Ổn định và quy ước sửa được bằng prompt, nên không phải phần khó.
- Bản build mặc định sửa được một phần bằng prompt. Cần thêm trường hợp có điều kiện (mới có Eureka ở apollo và Logstash ở mall) trước khi kết luận.
- **Sơ đồ lớn là chỗ gãy thật**: với 263 quan hệ, agent đơn bắt đầu trả lời mà không mở file, sót quan hệ hiển nhiên. Đây là chỗ một bước deterministic (build_gt quét hết trong dưới 1 giây) hoặc chia sơ đồ cho nhiều agent có lý do để tồn tại, và là chỗ đo được đa tác tử có hơn đơn tác tử không.

## Giới hạn

- TN2, TN3, TN4b mỗi cấu hình chạy 1 lần. TN2 chỉ có 1 quan hệ có điều kiện thay đổi theo commit.
- TN3 dùng 1 sơ đồ gộp từ sơ đồ của người khác, nên phân bố quan hệ không giống một sơ đồ người vẽ. Nhãn Spoon là phân tích tĩnh.
- Mới kiểm tay 4 trong 9 quan hệ V0 sót ở TN3 (đều có tham chiếu trực tiếp trong code).
