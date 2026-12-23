# Kiểm mù bộ kiểm chứng trên JabRef

[← Tóm tắt domain](../00-tom-tat.md) · Trước đó: [04-gt-kiem-chung](04-gt-kiem-chung.md) · Ngày: 2026-12-23 · Trạng thái: `Exploring`, do agent làm, **chưa có người duyệt**

## Vì sao làm

Ở [04](04-gt-kiem-chung.md), bộ kiểm được chỉnh *sau khi* xem evidence của LLM. JabRef dùng để đo xem thiên lệch đó lớn đến đâu: chốt cấu hình trước, rồi mới chạy.

## Thiết lập

**Dữ liệu.** Code lấy từ ArDoCo/jabref, commit `6269698` (commit của benchmark), sparse checkout gồm 1984 file Java. PCM và UML của benchmark chỉ có **6 component và không có quan hệ nào**. Thứ duy nhất nói về quan hệ là SAD (13 câu).

**Chốt trước.** Hai thứ được chốt trước khi chạy:
- **Quy tắc rút chỉ từ SAD:** [gt/jabref_rules.json](gt/jabref_rules.json).
  - Cấm: `model→*` (dòng 9: *"model should have no dependencies to other classes"*) và `logic→{gui, cli, preferences, globals}` (dòng 9: *"logic should only depend on model"*).
  - Cho phép: `logic→model`, `gui→logic`, `gui→model`.
- **Cấu hình:** không có marker kênh vì JabRef là ứng dụng nguyên khối; chỉ dùng import/use/var_use.

SHA-256 của script, cấu hình và quy tắc được ghi ở [gt/jabref_prereg_sha256.txt](gt/jabref_prereg_sha256.txt). Thay đổi duy nhất sau đó là thêm đường dẫn 2 lượt chạy LLM vào `config.json`. Script và quy tắc giữ nguyên hash.

**LLM.** Chạy B2 ×2 với đúng prompt drift của [03](03-phat-hien-lech.md). "Mô hình" đưa vào gồm 6 component, SAD nguyên văn và 3 quan hệ SAD cho phép. Mỗi lượt mất khoảng 20 giây, 9 lượt tool, tương đương ~$0.07 (chạy bằng gói subscription).

## Kết quả 1: code vi phạm 6/9 quy tắc cấm của SAD

| Quy tắc cấm | Hit | Ghi chú |
|---|---|---|
| `model→logic` | 78 (13 file) | 9 file có `@AllowedToUseLogic` (ngoại lệ ghi trong code). 3 file chỉ dùng hằng `FieldWriter.BIBTEX_STRING_START_END_SYMBOL`. 1 file chỉ import để viết `{@link}` trong javadoc |
| `model→gui` | 3 | `BibDatabaseContext → LibraryTab`, `StandardField → FieldNameLabel` |
| `model→preferences` | 8 | `FilePreferences` |
| `model→globals` | 4 | 2 search rule, đúng là ngoại lệ ghi trong test ArchUnit (*"Until we switch to Lucene..."*) |
| `logic→gui` | 28 (9 file) | `JabRefExecutorService`, `LibraryTab`, `TaskExecutor`... |
| `logic→preferences` | 104 (25 file) | `FilePreferences`, `PreferencesService` |
| `model→cli`, `logic→cli`, `logic→globals` | 0 | Không vi phạm |

- Mọi vi phạm được xác nhận lại bằng grep độc lập.
- **Đối chứng độc lập: test kiến trúc của chính JabRef** (`MainArchitectureTest`, mà SAD dòng 4 có nhắc tới):
  - Test phân tầng đang bị tắt: `@ArchIgnore // Fails currently`.
  - Test đó còn **cho phép** `Model→Logic` và `Logic→Preferences` (kèm `TODO: Remove logic here`).

  Như vậy **SAD (2021), luật ArchUnit và code (2023) mâu thuẫn nhau theo cả ba chiều**.
- 3 file chỉ dùng hằng số có lẽ lọt qua ArchUnit vì ArchUnit kiểm bytecode, nơi hằng bị inline. Đây là suy luận, chưa kiểm.

## Kết quả 2: bộ kiểm khi chưa được chỉnh

- **25 quan hệ verified**, 3 quan hệ không có bằng chứng.
- 6 quan hệ chỉ bước quét code tìm ra (LLM không đề xuất). Kiểm tay cả 6: đều là import hoặc lời gọi thật, ví dụ `gui→cli` ở `CLIMessageHandler.java:7`.
- 1 dương tính giả ở mức file: import chỉ để viết javadoc (`Study.java`). Không làm sai mức quan hệ.
- Không phải thêm marker nào. Với ứng dụng Java nguyên khối, import/use đã đủ.

## Kết quả 3: LLM (B2 ×2)

| | r1 | r2 |
|---|---|---|
| P/R so với GT verified | 1.00 / 0.72 | 1.00 / 0.64 |
| Vi phạm SAD tìm ra | 5/6 | 5/6 |
| Bỏ sót | `model→globals` | `model→globals` |
| Evidence: đúng nội dung / sai chủ thể / không có marker | 27 / 2 / 1 (n = 30) | 27 / 0 / 1 (n = 28) |

- Cả hai lượt đều sót đúng vi phạm khó nhất: `Globals.java` nằm *trong* package `gui` nhưng là một component riêng, và đây là ngoại lệ có ghi trong test.
- Hai lượt trích sai chủ thể (r1) đều đặt `Globals.java` làm evidence cho `gui→logic`.
- Hai lượt trích dòng 1 của file (`TypedBibEntry.java:1`, `Launcher.java:1`), giống lỗi `RecommenderStartup.java:1` ở TeaStore. Có vẻ đây là một kiểu lỗi lặp lại.
- r2 tự ghi trong note: *"I only counted imports in the cli package ... and didn't open them"*. Đây là bằng chứng B2 khám phá nông.

## Ý nghĩa

1. Bộ kiểm chạy được trên một dự án **chưa nhìn dữ liệu** mà không cần chỉnh. Điều này làm cảnh báo 1 ở [04](04-gt-kiem-chung.md) nhẹ đi, ít nhất với Java nguyên khối. Với hệ phân tán, marker kênh vẫn phải viết tay.
2. Tình huống "đặc tả NL ↔ code" trong đề tài có thật trên benchmark: quy tắc NL kiểm được deterministic, và code vi phạm 6/9. LLM bắt phần lớn nhưng sót trường hợp tinh vi và trích dẫn có lỗi. Đây là chỗ một bước kiểm chứng deterministic có giá trị.
3. Có một bước chưa được kiểm: **diễn giải SAD thành quy tắc** (agent tự làm). Test ArchUnit cho thấy chính nhóm JabRef diễn giải khác SAD. Đây là ứng viên cho phần "đặc tả NL" của đề tài, và cũng là rủi ro cho đánh giá.

**Giới hạn:** 1 dự án, 2 lượt; chỉ phụ thuộc tĩnh ở mức import; quy tắc do agent đọc từ SAD.

## Chạy lại

```bash
cd kham-pha/architecture-recovery/pilot/gt && python3 -I build_gt.py config.json jabref out/jabref
# LLM: bash ../drift/run_drift.sh <jabref_dir> ../drift/model_jabref.txt ../drift/runs/jabref/B2-r1 B2
```
