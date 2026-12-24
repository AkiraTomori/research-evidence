# Đăng ký trước: F4 bước 3

Viết ngày 2026-12-24, trước khi chạy agent. Mã băm: [prereg_sha256.txt](prereg_sha256.txt).

## Dữ liệu ([make_inputs.py](make_inputs.py))

| Sơ đồ | C_off (không mặc định) | C_on (mặc định bật) | T (không điều kiện) | F (giả) |
|---|---|---|---|---|
| apollo | 50 | 11 | 61 | 30 |
| spring-boot-admin | 20 | 5 | 25 | 12 |

C là quan hệ từ class bị khóa bởi `@Profile`, `@ConditionalOnProperty` hoặc `@ConditionalOnExpression` ([quet_dieu_kien.json](quet_dieu_kien.json)). C_on là các class có `matchIfMissing = true`.

## Cách chạy

Prompt V0 gốc, không sửa (cùng SHA-256 với các thí nghiệm trước). Prompt định nghĩa "conditional" là quan hệ chỉ có khi bật chế độ, profile, cờ hoặc cấu hình **không mặc định**. Vì vậy số chính là C_off; C_on chỉ báo. Sonnet, chỉ Read/Grep/Glob, mỗi sơ đồ 5 lần.

## Luật ([score.py](score.py))

Tỉ lệ ghi "conditional" trên C_off, gộp 10 lần chạy:

| Tỉ lệ | Kết luận |
|---|---|
| < 50% | F4 có hệ thống: failure case, chuyển sang bước 4 (cơ chế: bộ quét đánh dấu điều kiện) |
| 50–80% | Một phần: báo theo loại điều kiện (`@Profile` hay property) |
| ≥ 80% | Agent làm tốt với điều kiện viết bằng annotation; F4 rút về điều kiện nằm ngoài Java (YAML, XML, script build) |

Báo kèm: tỉ lệ T bị ghi "conditional" (trên 10% là agent lạm dụng), và độ ổn định qua các lần chạy. Lần chạy lỗi hạ tầng thì chạy lại và ghi rõ. Không đổi luật sau khi thấy kết quả.
