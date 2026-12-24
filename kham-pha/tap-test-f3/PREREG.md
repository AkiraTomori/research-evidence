# Đăng ký trước: tập test F3

Viết ngày 2026-12-24, trước khi chạy agent trên dữ liệu này. Mã băm: [prereg_sha256.txt](prereg_sha256.txt).

## Dữ liệu ([make_inputs.py](make_inputs.py))

Năm app có repo config riêng đã dùng hết ở tập dev. Tập test dựng lại điều kiện "bằng chứng ở ngoài repo" trên 8 app microSecEnD chưa dùng cho F3: chuyển mọi file config Spring dưới `src/main/resources/` ra thư mục anh em, giữ đường dẫn gốc. Gồm 111 cạnh cfg (bằng chứng đã biết chỉ ở file đã chuyển), 87 cạnh app, 28 cạnh giả.

Khác tập dev: ở tập dev, file config trong repo app vẫn còn, chỉ repo config riêng vắng mặt. Ở đây mọi file config đều vắng mặt ở điều kiện nocfg, nên điều kiện khó hơn.

## Giữ nguyên từ tập dev

Prompt V0 gốc và prompt có `unknown` (cùng SHA-256), cờ chạy như `bang-chung-ngoai-repo/run_v0.sh`, sonnet, chỉ Read/Grep/Glob, mỗi điều kiện 5 lần.

## Điều kiện

- **nocfg** (baseline): chỉ có `app/`.
- **cfg**, cơ chế (a) tải repo config: thêm `<tên>-config/` cạnh `app/`, prompt không nhắc tới.
- **unk**, cơ chế (b): như nocfg, prompt có `unknown`.

## Luật ([score_f3.py](score_f3.py))

- **F** (F3 tái lập): ở nocfg có ít nhất 1 lần nhận cạnh giả, tính trên 40 lần chạy.
- **Ma** (cơ chế a đạt): cfg nhận cạnh giả ≤ một nửa số của nocfg (làm tròn xuống) và cạnh cfg được nói có ≥ 90%.
- **Mb** (cơ chế b đạt): unk nhận cạnh giả ≤ một nửa số của nocfg và cạnh app bị thành `unknown` ≤ 10%.

| Kết quả | Quyết định |
|---|---|
| F và Ma | F3 và cơ chế tải config giữ trong claim (đã qua tập test) |
| F, không Ma | Cơ chế tải config không đứng trên test: viết lại phần F3 |
| Không F | F3 không tái lập trên test: F3 chỉ còn là quan sát trên tập dev |

Mb báo riêng (đạt / không đạt). Lần chạy lỗi hạ tầng (rc khác 0, không có output) thì chạy lại và ghi rõ. Không đổi luật sau khi thấy kết quả.
