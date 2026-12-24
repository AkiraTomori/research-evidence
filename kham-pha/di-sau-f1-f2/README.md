# Đi sâu F1 (đi tắt ở sơ đồ lớn) và F2 (sót quan hệ cùng package)

Chạy ngày 2026-12-24 · $15.30 theo giá API · 4 sơ đồ × 5 lần = 20 lần chạy · Trạng thái: thăm dò

## Câu hỏi

- F1: agent (V0) đi tắt ở sơ đồ lớn bao nhiêu phần trăm số lần chạy? Trước đây mới thấy 1/3 lần ở maven.
- F2: agent có sót quan hệ cùng package nhiều hơn khác package không? Trước đây mới thấy 3 trường hợp.

## Cách làm

- 4 sơ đồ lớn đã có nhãn Spoon, không sửa ([make_inputs.py](make_inputs.py)): maven 263 quan hệ; apollo, mall, JabRef mỗi sơ đồ 250 quan hệ cài lỗi.
- Prompt V0 gốc ([prompt_v0.txt](prompt_v0.txt)), sonnet, chỉ Read/Grep/Glob, mỗi sơ đồ 5 lần.
- Đóng băng trước khi chạy: [prereg_sha256.txt](prereg_sha256.txt). Luật: một lần chạy là **đi tắt** nếu sót ≥ 3 quan hệ có thật mà build_gt xác nhận ("sót rõ", tức có tham chiếu trực tiếp trong code).
- Bảng quyết định đã chốt: ≥ 1/5 lần chạy đi tắt thì là failure case mạnh; có nhưng hiếm thì là failure case về độ tin cậy; 0 lần thì không có.

## Kết quả ([score.py](score.py))

### F1: 2/20 lần chạy đi tắt (10%), theo hai kiểu khác nhau

| Sơ đồ | Lần đi tắt | Ghi chú |
|---|---|---|
| apollo | 1/5 (r4) | Trả lời đủ 250 quan hệ, nhưng 16 quan hệ có thật bị ghi "not_supported" với lý do kiểu *"not verified; the imports do not show it"* |
| mall | 1/5 (r5) | **Chỉ trả lời 10/250 quan hệ** rồi dừng (5 lượt, 23 giây, $0.16). 240 quan hệ không có kết luận |
| JabRef | 0/5 | |
| maven | 0/5 | |

- Kiểu 1, **kết luận theo import mà không đọc**: agent tự biết mình chưa kiểm ("not verified") nhưng vẫn ghi "not_supported" thay vì "chưa kiểm được". Đây là cùng một gốc với F3 (thiếu trạng thái "không kiểm được").
- Kiểu 2, **bỏ dở mà không báo**: output vẫn là JSON hợp lệ, nhưng chỉ có 4% số quan hệ.
- Cả hai lần đi tắt đều **rẻ bất thường**: $0.63 và $0.16, so với $0.68–1.13 ở các lần bình thường.
- Theo bảng quyết định (tính trên tổng 20 lần): **failure case về độ tin cậy**, hiếm nhưng có thật. Riêng apollo và mall đều là 1/5.

### F2: sót cùng package lặp lại ở apollo, không ở JabRef

| Sơ đồ | Sót quan hệ cùng package | Sót quan hệ khác package |
|---|---|---|
| apollo | **19/135 (14.1%)**, cả 19 đều là sót rõ; 13 lần lý do nhắc tới import | 14/615 (2.3%), 1 sót rõ |
| JabRef | 8/165 (4.8%) | 25/585 (4.3%) |
| mall | 2/10 | 146/740 (do lần r5 bỏ dở) |
| maven | 5/770 (0.6%) | (không có quan hệ khác package) |

- Ở apollo, sót cùng package gấp khoảng 6 lần khác package, và **lặp lại trên đúng một số quan hệ**. Ví dụ `SystemRoleManagerService->RoleInitializationService` bị sót 4/5 lần. Đây là điểm mù có hệ thống, không phải ngẫu nhiên.
- Ở JabRef và maven không thấy khác biệt. F2 **phụ thuộc repo**.

### Quan sát khác

- maven: mỗi lần nhận 12–15 quan hệ mà Spoon nói không có. Đây là lệch quy ước đã biết (exception, kiểu lồng nhau; xem [class](../../luu-tru/architecture-recovery/pilot/kiem-so-do/class/README.md)), không phải failure case mới.
- Ở 18 lần không đi tắt, độ đúng là 97–99%, khớp các thí nghiệm trước.

## Đọc kết quả thế nào

- F1 và F2 là **failure case thật, tái lập được**. Công cụ dựa hoàn toàn vào một lần chạy agent sẽ thỉnh thoảng trả kết quả sai mà không báo.
- Cả hai đều **phát hiện được bằng máy**:
  - Thiếu kết luận cho một quan hệ: đếm số quan hệ đã trả lời.
  - Lý do kiểu "not verified" đi kèm kết luận "not_supported": đọc output.
  - Chi phí thấp bất thường.
  - Quan hệ cùng package mà build_gt xác nhận: quét deterministic trước. Cả 19 lần sót cùng package ở apollo đều là quan hệ build_gt xác nhận được.
- Đây là chất liệu cho cơ chế "kiểm độ phủ + quét trước + chạy lại có chọn lọc", đo ở mục sau.

## Đo cơ chế chặn ([guard.py](guard.py))

Cơ chế được thiết kế **sau khi thấy** 20 output trên, nên đây là kết quả trên tập dev. Đóng băng trước khi chạy lại: [prereg_guard_sha256.txt](prereg_guard_sha256.txt).

- **P0**, agent một mình: output gốc.
- **P1**, quét trước + agent: quan hệ build_gt xác nhận thì nhận luôn, còn lại lấy kết luận agent. Không tốn thêm.
- **P2**, P1 + chạy lại có chọn lọc: quan hệ build_gt không xác nhận mà agent không trả lời, hoặc bác với lý do yếu ("not verified", "no import", "not found"...), được gửi lại cho V0 (prompt gốc) một lần. 300 quan hệ bị gắn cờ, nằm trong 13/20 lần chạy.

| | Đúng (20 lần, 5065 kết luận) | Sót quan hệ có thật | Nhận sai quan hệ không có | Lần tệ nhất | Chi phí |
|---|---|---|---|---|---|
| P0 agent một mình | 94.39% | 219 | 65 | mall r5: 110/250 | $15.30 |
| P1 quét trước + agent | 97.22% | 74 | 67 | mall r5: 231/250 | $15.30 |
| **P2 + chạy lại có chọn lọc** | **97.61%** | **54** | 67 | maven: 247/263 (lệch quy ước) | **$16.76 (+9.5%)** |

Hai lần đi tắt:

| Lần | P0 | P1 | P2 | Các lần bình thường cùng sơ đồ |
|---|---|---|---|---|
| apollo r4 | 231/250 | 247/250 | 247/250 | 245–248 |
| mall r5 | 110/250 | 231/250 | 249/250 | 247–249 |

- P1 chặn hết F2 và phần lớn F1 mà không tốn thêm. P2 chặn nốt lần bỏ dở của mall với $1.46 chạy lại.
- Sau P2, **không còn lần chạy nào tệ hơn các lần bình thường**. Lỗi còn lại là lệch quy ước với Spoon đã biết: maven nhận 12–15 quan hệ qua exception hoặc kiểu lồng nhau; JabRef sót 6 quan hệ gián tiếp hoặc chỉ nhắc trong javadoc, ở mọi lần chạy.
- Quét trước làm tăng 2 lần nhận sai ở maven: build_gt xác nhận quan hệ mà Spoon không tính (lệch quy ước).
- Chi phí P1 ở đây vẫn tính một lần agent kiểm cả sơ đồ. Nếu agent chỉ kiểm phần build_gt không xác nhận (cách A ở [so-do-lon](../../luu-tru/architecture-recovery/pilot/kiem-so-do/so-do-lon/README.md)), chi phí còn khoảng một nửa.

**Giới hạn của phần này:** cơ chế và regex lý do yếu được viết sau khi xem output (tập dev). Cần một đợt chạy mới làm tập test để khẳng định. Lần chạy lại mới chạy một lần, chưa đo trường hợp lần chạy lại cũng hỏng.

## Giới hạn

- 5 lần mỗi sơ đồ: tỉ lệ 2/20 có khoảng tin cậy rộng.
- Bộ đếm "chưa mở" ([score.py](score.py)) không bắt được cách viết "not verified", nên số "chưa mở" thấp hơn thực tế. Luật đi tắt không dùng bộ đếm này.
- Sơ đồ apollo, mall, JabRef là sơ đồ cài lỗi, không phải sơ đồ người hay AI vẽ.
