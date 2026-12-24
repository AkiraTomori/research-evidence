# Đăng ký trước: tập test cho cơ chế chặn F1, F2, F5

Viết ngày 2026-12-24, trước khi chạy agent lần nào trên dữ liệu này. Mã băm mọi file: [prereg_sha256.txt](prereg_sha256.txt).

## Giữ nguyên từ tập dev (chép nguyên file, cùng SHA-256)

- Prompt V0: `f12/prompt_v0.txt`. Script chạy: `f12/run_v0p.sh`. Luật gắn cờ chạy lại: `f12/guard.py`.
- Prompt sinh sơ đồ cho tài liệu: `f5/prompt_arch.txt`. Script sinh: `f5/run_gen.sh`.
- G2: lọc quan hệ như `chan-f3-f5/make_f5_check.py`, rồi V0 prompt gốc kiểm lại.
- Model sonnet, chỉ Read/Grep/Glob, mỗi cấu hình 5 lần.

## Dữ liệu mới ([make_inputs.py](make_inputs.py))

- F1/F2: 4 sơ đồ cài lỗi, mỗi sơ đồ 250 quan hệ (150 thật, 60 không liên quan, 40 đảo chiều), seed 20261225, ở vùng code chưa dùng: apollo ngoài portal, JabRef `gui`, maven ngoài `model.building`/`project`, spring-boot-admin `server` (repo chưa dùng lần nào).
- F5: 4 package chưa dùng ở dev F5: JabRef `logic.integrity`, maven `lifecycle.internal`, apollo `portal.service`, spring-boot-admin `server.notify`.

## Luật quyết định (chấm bằng [score_test.py](score_test.py))

- **A**: có ít nhất 1 lần hỏng (sót rõ ≥ 3) và P2 cứu được mọi lần hỏng (P2 ≥ mức thấp nhất của các lần bình thường cùng sơ đồ, trừ 1).
- **A0**: không có lần hỏng nào trong 20 lần.
- **B**: F5 còn ≥ 3% quan hệ không tham chiếu, G2 gỡ ≥ 80% số đó, gỡ nhầm ≤ 2% quan hệ có tham chiếu.
- **B0**: F5 < 1%.

| Kết quả | Quyết định |
|---|---|
| A và B | Đi tiếp với claim độ tin cậy |
| Chỉ A hoặc chỉ B | Thu hẹp claim về phần còn đứng |
| A0 và B0 | Dừng claim độ tin cậy |
| Còn lại (có lần hỏng mà không cứu được, hoặc G2 không đạt) | Cơ chế không đứng trên test: viết lại claim |

A0 không có nghĩa cơ chế sai, chỉ có nghĩa F1 không tái lập trên test. Kết quả F2 (sót cùng package) chỉ báo, không thuộc luật.

Nếu một lần chạy lỗi hạ tầng (rc khác 0, không có output) thì chạy lại lần đó và ghi rõ. Không đổi luật sau khi thấy kết quả.
