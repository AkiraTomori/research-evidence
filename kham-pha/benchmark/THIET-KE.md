# Thiết kế benchmark chung cho chuỗi kiểm chứng (bản nháp, chưa chạy)

Ngày: 2026-12-25 · Trạng thái: bản thiết kế, chưa chốt, chưa chạy · Chi phí ước tính: khoảng $90–120

## 1. Mục đích

Đến nay mỗi failure case được đo trên một tập riêng: F3 có 6 quan hệ ngầm định, TN17 có 24 quan hệ K/M/I2, F4 ngoài Java có 1 quan hệ. Vì vậy kết quả rời rạc và số liệu nhỏ. Benchmark này gom mọi quan hệ về **một tập**, chạy **một pipeline**, rồi đo ba thứ trên cùng dữ liệu:

1. **Lỗi theo từng bước** của chuỗi kiểm chứng (RQ1).
2. **Kết quả cuối**, so với baseline (RQ2).
3. **Ablation**: tắt cơ chế của từng bước thì kết quả tụt bao nhiêu (RQ2). Đây cũng là phép so một agent với hệ chia vai.

Chuỗi kiểm chứng một quan hệ A → B:

| Bước | Câu hỏi | Lỗi đã thấy | Cơ chế |
|---|---|---|---|
| ① | Agent có tìm thật không? | F1: bỏ dở, trả lời mà không đọc code | Phát hiện lần chạy hỏng + chạy lại |
| ② | Có tìm đúng nguồn không? | F2: dựa vào import, sót quan hệ cùng package | Quét trước bằng script |
| ③ | Có vị trí `file:dòng` không? | F5: khẳng định quan hệ không có bằng chứng | Bắt buộc có bằng chứng, không có thì bỏ |
| ④ | Có ghi đúng phạm vi không? | F4: bỏ qua `@Profile`, `@Conditional` | Quét điều kiện |
| ⑤ | Có hiểu đúng nghĩa không? | K/M/I2: cùng bằng chứng, mỗi lượt một kết luận | Agent trả loại kết nối, luật quyết định (TN17) |
| Giới hạn | Bằng chứng có nằm trong repo không? | F3: route mặc định của gateway | Ghi "ngầm định", không claim kiểm được |

## 2. Đơn vị dữ liệu

Mỗi dòng là một quan hệ, lưu chung một file (`benchmark.jsonl`):

| Trường | Ý nghĩa |
|---|---|
| `repo`, `commit` | Repo và bản code cố định |
| `tang` | `class` hoặc `service` |
| `nguon` | Quan hệ đến từ đâu: `cai-loi` (sơ đồ cài lỗi), `deepwiki` (sơ đồ do công cụ thật sinh), `gt` (đáp án dataset) |
| `A`, `B` | Hai thành phần |
| `dung` | Quan hệ có thật không (theo quy ước runtime) |
| `loai` | `direct`, `via_abstraction`, `via_registration`, `via_implementation`, `via_intermediate`, `reverse`, `other_level`, `none`, `implicit` |
| `dieu_kien` | Rỗng nếu có ở cấu hình mặc định; nếu không thì ghi điều kiện |
| `bang_chung` | Danh sách `file:dòng` |
| `nguoi_gan`, `nguoi_kiem_2` | Nhãn tự động, nháp Claude, hay đã có người kiểm |

## 3. Dữ liệu

### 3.1. Dùng lại (đã có nhãn)

| Nguồn | Tầng | Số quan hệ | Nhãn `dung` | Nhãn `loai` |
|---|---|---|---|---|
| 8 sơ đồ cài lỗi (maven, apollo, mall, JabRef: dev; apollo, JabRef, maven, spring-boot-admin vùng code mới: test) | class | 2013 | Có (Spoon) | **Tự động, $0**: quan hệ thật trong Spoon → `direct`; cặp không liên quan → `none`; đảo chiều → `reverse` |
| DeepWiki apollo, spring-boot-admin, mall | class | 243 | Có (Spoon + 101 nhãn tay nháp) | Có: nhãn D/I/K/M/I2/G/L/N/W ánh xạ sang `loai` |
| F4: apollo, spring-boot-admin | class | 214 (70 có điều kiện không mặc định, 16 mặc định bật, 86 không điều kiện, 42 giả) | Có | `dieu_kien` có; `loai` gán tự động phần lớn |
| microSecEnD, 5 app có repo config (dev) | service | 124 quan hệ app + 13 quan hệ chỉ có trong repo config + 20 giả | Có (GT dataset) | **Chưa có** |
| microSecEnD, 8 app (tập test F3) | service | 87 quan hệ app + 111 quan hệ config + 28 giả | Có | **Chưa có** |
| Gateway, 11 app | service | 43 (28 khai báo, 6 ngầm định, 9 bị chặn) | Có | Có một phần (`implicit`) |

Các nguồn trùng repo với nhau (apollo, spring-boot-admin xuất hiện ở nhiều nguồn; microSecEnD và gateway trùng app). Khi gom phải bỏ trùng theo (`repo`, `A`, `B`).

### 3.2. Cần thêm

- **3 repo Java/Spring mới cho tập test tầng class: đã chọn (2026-12-25).** Tiêu chí: Spring Boot; có interface + bản cài đặt, listener hoặc event, `@Profile`/`@Conditional`; có trang DeepWiki; chưa dùng ở thí nghiệm nào. Sơ đồ DeepWiki lấy qua MCP như [so-do-deepwiki](../so-do-deepwiki/README.md); quan hệ tách bằng [make_inputs.py](make_inputs.py) (bản sao, không đổi logic) ra [inputs.json](inputs.json); Spoon chạy được trên cả ba.

  | Repo | Commit | File Java | Interface | Quan hệ class → class trong sơ đồ DeepWiki | Spoon có (S) | Ngược chiều (R) | Script không thấy (U), cần nhãn tay |
  |---|---|---|---|---|---|---|---|
  | elunez/eladmin | `c267ece` | 310 | 62 | 77 | 52 | 7 | 16 |
  | PowerJob/PowerJob | `d92ad66` | 593 | 82 | 70 | 45 | 6 | 17 |
  | 201206030/novel | `7418b8f` | 188 | 41 | 70 | 44 | 4 | 21 |
  | **Tổng** | | | | **217** | 141 | 17 | **54** |

  Đã xét và loại: halo-dev/halo (chỉ tách được 21 quan hệ class → class), jhipster-sample-app và xuxueli/xxl-job (ít interface, không có listener). Bản code ở `artifacts/bench_candidates/` (không commit).
- **Nhãn `loai` cho tầng service** (khoảng 350 quan hệ sau khi bỏ trùng): Feign, RestTemplate, route gateway, message broker, datasource… Gán nháp bằng Claude, kèm bằng chứng.

### 3.3. Chia dev/test

| | Tầng class | Tầng service |
|---|---|---|
| Dev | Mọi repo đã dùng (maven, apollo, mall, JabRef, spring-boot-admin) | 5 app có repo config + gateway |
| Test | 3 repo mới | 8 app tập test F3 |

📝 Tầng service không còn app nào chưa dùng. Tập test service là 8 app đã dùng cho F3 nhưng chưa dùng cho pipeline mới; ghi rõ khi báo cáo.

## 4. Cấu hình chạy

Để giảm chi phí, mỗi lần chạy LLM phục vụ nhiều cấu hình; phần nào tính lại được từ log thì tính offline ($0).

| Cấu hình | Mô tả | Cách có |
|---|---|---|
| B1 | LLM sinh trực tiếp | Dùng lại số đã có (Dokovic + 3 app); không chạy thêm |
| B2 | Một agent, prompt cũ (V0), không quét | Dùng lại lượt có sẵn (TN04, TN07); chạy mới cho 3 repo mới |
| B3 | Chỉ import | Script, $0 |
| B4 | Import + cùng package | Script, $0 |
| **Full** | Quét trước + agent phân loại + luật + phát hiện hỏng + chạy lại + quét điều kiện | **Lần chạy A** |
| −① | Bỏ chạy lại | Từ log lần chạy A (lấy kết quả lượt đầu), $0 |
| −② | Bỏ quét trước | **Lần chạy B**: agent phân loại trên mọi quan hệ |
| −③ | Không bắt buộc bằng chứng | Từ log lần chạy A (giữ cả quan hệ không có `file:dòng`), $0 |
| −④ | Bỏ quét điều kiện | Từ log lần chạy A (bỏ trường điều kiện), $0 |
| −⑤ | Agent tự phán giữ/bỏ thay vì luật | Prompt cũ + quét trước; dùng lại TN14 cho 3 repo cũ, chạy mới cho repo mới |

Mỗi cấu hình có LLM chạy 5 lượt, chỉ dùng sonnet.

## 5. Chỉ số

| Mức | Chỉ số |
|---|---|
| Bước ① | Tỉ lệ lượt hỏng (bỏ dở, trả lời không đọc); số lượt cứu được |
| Bước ② | Quan hệ thật bị sót do sai nguồn (cùng package, ngoài import) |
| Bước ③ | Tỉ lệ quan hệ bị giữ mà không có bằng chứng; tỉ lệ bịa |
| Bước ④ | Độ đúng của trường điều kiện |
| Bước ⑤ | Độ đúng của `loai`; số quan hệ đổi kết luận giữa 5 lượt |
| Cuối | Giữ đúng, giữ sai, độ đúng; chi phí, thời gian mỗi repo |

**Cách tính khoảng tin cậy:** theo repo, không theo lượt (các lượt trên cùng repo không độc lập). Dùng bootstrap theo repo; báo thêm Wilson cho tỉ lệ gộp.

**Luật đạt/không đạt:** chốt trong PREREG trước khi chạy tập test, như các thí nghiệm trước.

## 6. Chi phí ước tính

Dựa trên chi phí đã đo: kiểm một sơ đồ 250 quan hệ khoảng $0.8–1.3 mỗi lượt; TN17 3 repo × 5 lượt $5.56; tập test F3 120 lượt $17.82.

| Phần | Ước tính |
|---|---|
| Tầng class, 8 sơ đồ cài lỗi: lần chạy A (chỉ quan hệ quét trước không thấy) + B (mọi quan hệ), 5 lượt | khoảng $10 + $40 |
| Tầng class, DeepWiki 3 repo cũ: A + B | khoảng $10 |
| Tầng class, 3 repo mới (217 quan hệ): A + B + B2 + −⑤ | khoảng $10–15 |
| Tầng service, 13 app: A + B | khoảng $20 |
| Dự phòng chạy hỏng, chạy thử | khoảng $10–20 |
| **Tổng** | **khoảng $90–120** |

Gán nhãn nháp bằng Claude đọc code không tính vào đây (chạy trong phiên, không qua API).

## 7. Các bước

1. ✅ Chọn 3 repo mới; lấy sơ đồ DeepWiki và chạy Spoon (2026-12-25).
2. Gom nhãn có sẵn về `benchmark.jsonl`, bỏ trùng; gán `loai` tự động cho phần làm được.
3. Gán nháp `loai` cho phần còn lại (54 quan hệ script không thấy ở 3 repo mới, quan hệ tầng service).
4. Viết PREREG: cấu hình, chỉ số, luật đạt; đóng băng SHA-256.
5. Chạy trên dev trước để sửa lỗi pipeline; rồi chạy test một lần. ✅ Bước A (mức class, 3 repo mới, cũ so với TN17) đã chạy 2026-12-25: đạt ([buoc-a](buoc-a/README.md)); REPORT TN18. ❌ Bước B (mức service) đã chạy 2026-12-25: không đạt ([buoc-b](buoc-b/README.md)); REPORT TN19.
6. Khi có người: một thành viên kiểm mẫu nhãn (ưu tiên nhãn nháp Claude), tính Cohen's kappa.

## 8. Rủi ro và giới hạn

- **Nhãn nháp do Claude**, cùng họ với agent: có thể vòng tròn ở bước ⑤. Bước 6 là cách duy nhất loại trừ.
- **Một model** (sonnet).
- **Quan hệ ngầm định (F3) vẫn rất ít** (6 quan hệ). Benchmark không làm mạnh thêm kết luận về F3; F3 nằm ở phần giới hạn.
- Sơ đồ cài lỗi là dữ liệu nhân tạo; phần DeepWiki là sơ đồ thật nhưng chỉ ở mức class → class.
- Chi phí là ước tính từ các lần chạy trước; repo mới có thể lớn hơn.
