# Tập test: cơ chế chặn F1, F2, F5 trên dữ liệu mới

Chạy ngày 2026-12-24 · $22.89 theo giá API · Đóng băng trước khi chạy: [PREREG.md](PREREG.md), [prereg_sha256.txt](prereg_sha256.txt)

**Kết quả theo luật đã chốt: THU HẸP claim.** F5 đạt (B). F1/F2: cơ chế cứu 9/10 lần hỏng; lần thứ 10 thiếu 3 quan hệ so với mức bình thường, nên luật A ("cứu hết") không đạt.

## Cách làm

- Dữ liệu mới, chưa dùng ở tập dev ([make_inputs.py](make_inputs.py)):
  - F1/F2: 4 sơ đồ cài lỗi 250 quan hệ (150 thật, 60 không liên quan, 40 đảo chiều) ở apollo ngoài portal, JabRef `gui`, maven ngoài `model.building`/`project`, spring-boot-admin `server` (repo mới).
  - F5: 4 package mới: JabRef `logic.integrity`, maven `lifecycle.internal`, apollo `portal.service`, spring-boot-admin `server.notify`.
- Prompt, script và cơ chế chép nguyên từ tập dev (cùng SHA-256). Mỗi cấu hình 5 lần. Chấm bằng [score_test.py](score_test.py).

## F1/F2: baseline và cơ chế ([f12/](f12/))

| Sơ đồ | Lần hỏng (P0) | P0 lần bình thường | P0 lần hỏng | P2 lần hỏng |
|---|---|---|---|---|
| apollo | 4/5 | 241 | 164–239 | 243–245 ✅ |
| JabRef | 4/5 | 239 | 113–234 | 241–246 ✅ |
| maven | 2/5 | 240–245 | 119, 145 | 241 ✅, **237** ❌ |
| spring-boot-admin | 0/5 | 242–246 | — | — |

- ✅ **F1 tái lập trên dữ liệu mới và xảy ra nhiều hơn:** 10/20 lần hỏng (tập dev: 2/20). Hai kiểu như tập dev: bỏ dở (trả lời 24, 76, 85, 116/250 quan hệ) và trả lời đủ mà không đọc (jabref r4, r5 sai hơn 100 quan hệ). Mọi lần hỏng nặng đều rẻ bất thường ($0.20–0.52 so với $0.8–1.3).
- ✅ **Cơ chế đóng băng kéo độ đúng tổng từ 83.58% lên 97.20%** (P1 quét trước: 96.30%), chi phí thêm $2.52 (+15.7%).
- ❌ **maven r3 chưa về mức bình thường:** P0 145 → P2 237, mức bình thường 240–245. Lý do: **lần chạy lại cũng đi tắt**. Trong 97 quan hệ có cờ, V0 vẫn bác 12 quan hệ có thật với lý do *"I did not open any file for this edge"* ($0.22 cho 97 quan hệ). Tập dev đã ghi rủi ro này là "chưa đo".
- 📝 F2 (sót cùng package nhiều hơn) không lặp lại rõ trên tập test: apollo 37.0% so với 16.9%, nhưng chủ yếu do các lần hỏng; JabRef, maven không khác biệt. Sau P1 gần như hết sót cùng package (apollo còn 1, JabRef 4, maven 15).
- 📝 Một số quan hệ maven Spoon tính nhưng V0 bác đúng lý: code dùng `org.eclipse.aether.artifact.Artifact`, không phải `org.apache.maven.artifact.Artifact` (Spoon khớp theo tên class). Đây là lệch nhãn đã biết, không đổi kết luận.

## F5: sinh sơ đồ cho tài liệu, rồi G2 kiểm lại ([f5/](f5/))

| | Tập dev | Tập test | Luật |
|---|---|---|---|
| Quan hệ không tham chiếu | 74/1205 (6.1%) | **85/864 (9.8%)** | ≥ 3% ✅ |
| G2 gỡ được | 73/74 | **81/85 (95.3%)** | ≥ 80% ✅ |
| G2 gỡ nhầm | 0/1131 | **2/779 (0.3%)** | ≤ 2% ✅ |

- Phụ thuộc package: apollo 0, JabRef 3, maven 52, spring-boot-admin 30. Cùng quan hệ lặp lại ≥ 3/5 lần (ví dụ `MojoExecutor->ExecutionPlanItem` 4/5).
- 📝 Phần lớn 30 quan hệ ở spring-boot-admin là mũi tên gộp hai tầng kế thừa (`DingTalkNotifier` → `AbstractContentNotifier` (package khác, không có trong danh sách) → `AbstractStatusChangeNotifier`). Khi viết báo cáo nên tách riêng. Bỏ hẳn package này: 55/770 = 7.1%, vẫn đạt.

## Chi phí

V0 20 lần $16.01 · chạy lại $2.52 · sinh $1.27 · G2 $3.10 · tổng $22.89.

## Giới hạn

- 5 lần mỗi sơ đồ; tỉ lệ hỏng khác nhau mạnh theo repo (0/5 đến 4/5).
- Cách sửa hiển nhiên cho maven r3 (áp lại luật gắn cờ lên lần chạy lại, tối đa 2 vòng) **chưa được đo**: nếu thử trên dữ liệu này thì nó thành tập dev.
