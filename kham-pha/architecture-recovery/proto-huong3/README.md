# Prototype thăm dò hướng 3: agent đề xuất cạnh, bộ kiểm deterministic làm trọng tài

> Ngày: 2026-12-23. Trạng thái: **thăm dò rẻ trên tập DEV (MediaStore, TeaStore), n=1 mỗi cấu hình**. Hướng 3 **chưa được chọn**; thư mục này không phải quyết định.
> Không chạy trên tập test (TEAMMATES, JabRef, BigBlueButton). Không sửa `build_gt.py` hay file GT nào.

## Cảnh báo đọc trước: điểm ở đây là TỰ CHẤM

GT so sánh (`pilot/gt/out/<dự án>/gt_edges.json`, status `verified`) do `build_gt.py` dựng. Verdict trong vòng lặp cũng đến từ `build_gt.py` (qua `verifier.py`). Vì vậy:
- P của "output cuối" gần như bằng 1 theo cấu tạo: cạnh nào bộ kiểm accept thì cũng là cạnh `verified` trong GT.
- Bản thân bộ kiểm quét được toàn bộ 11/21 cạnh GT mà không cần agent, nên R=1 nếu chỉ dùng bộ kiểm.

Các bảng điểm dưới đây chỉ là **smoke test** cho thấy vòng lặp chạy được, **không phải kết quả**. Muốn có kết quả cần GT độc lập (xem [labeling-guide.md](labeling-guide.md) cho 48 cạnh MediaStore do người gán mù).

## File

| File | Nội dung |
|---|---|
| `verifier.py` | Bộ kiểm dạng gọi được cho MỘT cạnh A→B + evidence. CLI và class `Verifier` |
| `loop.py` | Vòng lặp một agent ↔ bộ kiểm (vòng 0 + tối đa N vòng sửa), có đếm ngân sách |
| `score.py` | Chấm smoke test cho một lượt chạy; `--replay` chấm lại raw.json B2 cũ bằng bộ kiểm |
| `runs/<lượt>/` | `rK_prompt.txt`, `rK_raw.json` (output JSON của `claude -p`), `rK_verdicts.json` (đề xuất + verdict đầy đủ, có hits), `final.json`, `meta.json` (thời gian, usage token), `score.txt` |
| `runs/budget.json` | Bộ đếm lượt `claude -p` (trần 6) |
| `runs/replay-B2-code-*.txt` | Chấm lại B2-code cũ (pilot) bằng bộ kiểm, không tốn lượt LLM |
| `labeling-guide.md` | Hướng dẫn cho người gán nhãn 48 cạnh MediaStore |

## Cách chạy

```bash
cd kham-pha/architecture-recovery/proto-huong3
# một cạnh
python3 verifier.py mediastore --edge "Facade->MediaManagement" --ev <file>:<line> [--ev ...] [--no-hits]
# nhiều cạnh: {"edges":[{"source","target","evidence":[{"file","line"}]}]}
python3 verifier.py mediastore --batch proposals.json
# vòng lặp (tốn lượt claude -p, xem runs/budget.json)
python3 loop.py mediastore runs/<tên> --repairs 2 [--names-only] [--dry]
python3 score.py mediastore runs/<tên>
```

## Bộ kiểm (`verifier.py`)

- **Không sửa `build_gt.py`.** `verifier.py` chạy `build_gt.py` bằng `runpy` trên config dẫn xuất (chỉ giữ repo, goldstandard, pcm, channels, ejbconfig, sink_components, ownership_extra; bỏ các lượt LLM, answer key, luật SAD), ghi output tạm vào scratchpad, rồi lấy chỉ mục hit từ namespace. Hàm status và kiểm evidence sao chép đúng logic của `build_gt.py`. Kiểm hồi quy: chạy lại `build_gt.py config.json mediastore`, `report.txt` và `gt_edges.json` giống hệt bản đã commit.
- **Output** mỗi cạnh: `verdict` (accept/reject), `reasons`, `edge_status` (status như `build_gt.py`), `evidence` (mỗi evidence: `ok` / `no_marker` / `wrong_subject` / `wrong_location`, kèm `file_owner`), `hits` (các dòng bộ kiểm tìm thấy), `warnings` (evidence hỏng trên cạnh đã accept; trường này thêm sau khi các lượt trong `runs/` đã chạy, nên verdict cũ không có nó, nhưng kiểm từng evidence vẫn có đủ).
- **Luật accept**: `edge_status == verified` VÀ có ít nhất một evidence `ok` (file thuộc A, cửa sổ ±3 dòng có hit tới B, hoặc trích đúng dòng nối trong `ejbconfig.xml`). Evidence hỏng còn lại không làm reject.
- **Lý do reject** (máy đọc được): `unknown_component`, `self_edge`, `convention_sink` (A là DB), `no_code_owner`, `reverse_only` (không có A→B nhưng có B→A verified; lý do này mới so với `build_gt.py`), `exception_only`, `test_only`, `no_evidence`, `evidence_missing`, và khi cạnh có thật nhưng mọi evidence hỏng: `wrong_subject`, `no_marker`, `wrong_location`.
- **Phản hồi cho agent** (`feedback()`): chỉ verdict, lý do và chẩn đoán từng evidence. **Không gửi hits**, để agent không chép đáp án của bộ kiểm.

### Những gì bộ kiểm KHÔNG thấy
- Chỉ quét file nguồn theo `languages` (mặc định Java). XML, YAML, properties, docker-compose không được quét, trừ `ejbconfig.xml` của MediaStore và các regex kênh khai báo tay trong `config.json`.
- Config ở repo ngoài (vd. Spring Cloud Config, nguyên nhân 33 cạnh Code2DFD bỏ sót) hoàn toàn vô hình.
- Gọi qua chuỗi: JNDI lookup, URL REST ghép chuỗi, reflection, DI qua annotation. Chỉ thấy nếu có regex kênh viết tay theo dự án (TeaStore: `Service.PERSISTENCE`, `RegistryClient`...). Đây là tri thức riêng từng dự án nằm trong config, chưa tổng quát.
- Dòng `import` của marker kênh không được tính (chỉ tính dòng gọi). Ở TeaStore điều này làm 3 evidence `import ...registryclient.RegistryClient` bị chấm `no_marker` (xem dưới), có thể là bộ kiểm quá chặt chứ không phải agent sai.
- File ngoài ánh xạ gold standard (vd. `Main.java`, `mediastore.web`, interface trong `mediastore.basic/interfaces`) không thuộc component nào. Cạnh qua interface chỉ thấy được nhờ wiring trong `ejbconfig.xml`.
- Cửa sổ ±3 dòng là heuristic; không suy cạnh bắc cầu; comment chỉ bỏ theo tiền tố dòng.

## Vòng lặp (`loop.py`)

Agent: `claude -p --model sonnet`, tool Read/Grep/Glob, chạy trong bản copy repo ở scratchpad (cờ giống `pilot/scripts/run_ardoco.sh`, B2). Vòng 0: đưa 14 (MediaStore) / 11 (TeaStore) component của `runs-ardoco/<dự án>/gt_pcm.json` và quy ước A→B = bên gọi → bên bị gọi, chỉ tính X→DB; agent trả cạnh + evidence. Vòng k≥1: chỉ gửi lại cạnh bị reject (kèm lý do + bảng giải nghĩa mã lý do); agent đưa evidence mới, đảo chiều hoặc rút. Vòng sửa **không** xin thêm cạnh mới. Mỗi lượt là một lời gọi độc lập (không giữ session).

Hai điều kiện:
- **mapping**: prompt có vị trí code của từng component (tiền tố từ gold standard ArDoCo). Lệch khỏi B2 gốc (B2 tự đặt tên component).
- **names-only** (`--names-only`): chỉ có tên component, gần B2 hơn; `file_owner` trong phản hồi tiết lộ dần ánh xạ.

Ghi chú: sau lượt `mediastore-r1`, câu mô tả ánh xạ trong prompt vòng 0 được sửa chữ (thêm hỗ trợ names-only); nghĩa không đổi, prompt thật của từng lượt lưu ở `runs/*/r0_prompt.txt`.

## Kết quả smoke test (TỰ CHẤM, n=1 mỗi dòng)

| Lượt | Vòng 0 không lọc (≈B2) | Vòng 0, chỉ cạnh accept | Cuối | Reject vòng 0 (lý do) | Sửa được | Evidence sai chủ thể trước → sau |
|---|---|---|---|---|---|---|
| MediaStore, mapping | P 1.00 R 1.00 (11) | P 1.00 R 1.00 | P 1.00 R 1.00 | 0 | – | 0/15 → (không có vòng sửa) |
| MediaStore, names-only | P 1.00 R 1.00 (11) | P 1.00 R 0.82 | P 1.00 R 1.00 (sau 1 vòng) | 2 (`wrong_subject` ×2) | 2/2 | 2/19 → 0/2 |
| TeaStore, mapping | P 1.00 R 0.76 (16) | P 1.00 R 0.76 | P 1.00 R 0.76 | 0 | – | 0/25 |
| TeaStore, names-only | P 1.00 R 0.76 (16) | P 1.00 R 0.62 | P 1.00 R 0.76 (sau 1 vòng, trần ngân sách) | 3 (`no_marker` ×3) | 3/3 | 0/21 (`no_marker` 4/21 → 0/5) |
| Đối chứng: B2-code cũ chấm lại | MediaStore P 1.00 R 0.82, TeaStore P 1.00 R 0.33 | như cột trái | – | 0 | – | MediaStore 9/19 (đều nằm trên cạnh đã có evidence `ok` khác) |

Chi tiết từng cạnh: `runs/*/score.txt`.

- MediaStore names-only: hai cạnh `UserDBAdapter->DB`, `MediaAccess->DB` trích `DbManager.java:37`, file mà gold standard gán cho DB, nên sai chủ thể. Sau phản hồi, agent trích `UserDBAdapterImpl.java:43` và `MediaAccessImpl.java:66`, cả hai `ok`.
- TeaStore names-only: ba cạnh `X->Registry` trích dòng import `RegistryClient` trong các lớp `*Startup`. Sau phản hồi, agent trích dòng gọi `RegistryClient.getClient().register(...)`, `ok`.
- TeaStore: FN của hai lượt **khác nhau hoàn toàn**. Lượt mapping thiếu 5 cạnh `X->Registry`, còn lượt names-only thiếu 5 cạnh giữa các thuật toán recommender. Gộp hai lượt thì đủ 21/21.

## Ngân sách đã dùng

6/6 lượt `claude -p` (Sonnet, subscription, `claude` 2.1.348). Tổng thời gian 189 giây. Token: input 56, cache_creation 96 870, cache_read 354 064, output 15 639. Theo `total_cost_usd` (giá niêm yết, không phải số tiền thật phải trả) khoảng 0.58 USD. Chi tiết từng lượt: `runs/*/meta.json`.

| Lượt | Lời gọi | Giây | num_turns |
|---|---|---|---|
| mediastore-r1 | r0 | 29.4 | 8 |
| teastore-r1 | r0 | 47.8 | 6 |
| mediastore-namesonly-r1 | r0, r1 | 36.3 + 18.3 | 7 + 3 |
| teastore-namesonly-r1 | r0, r1 | 38.0 + 19.1 | 8 + 3 (dừng ở 1 vòng sửa vì hết ngân sách) |

## Nhận xét (giả thuyết, chưa phải kết luận)

1. **Vòng lặp chạy được và sửa đúng nhóm lỗi "bằng chứng sai"**: 5/5 cạnh bị reject đều được sửa trong 1 vòng, mỗi vòng sửa tốn khoảng 1/5 đến 1/7 token (input + cache + output) của vòng 0. Nhưng cả 5 đều là cạnh có thật, chỉ trích sai dòng. Prototype chưa gặp trường hợp agent đề xuất cạnh **không có thật** (FP = 0 ở mọi lượt), nên chưa đo được bộ kiểm chặn FP ra sao.
2. **Đưa ánh xạ file→component vào prompt làm lỗi sai chủ thể biến mất** (0/15, 0/25), trong khi B2 cũ tự đặt tên có 9/19. Một phần điểm gãy "sai chủ thể" của B2 có thể đến từ việc component chưa được định nghĩa, không chỉ do LLM.
3. **Reject-feedback không chạm được nhóm "thiếu cạnh"**: R của TeaStore dừng ở 0.76 vì vòng sửa chỉ xem lại cạnh bị reject. FN thay đổi giữa hai lượt (n=1 mỗi lượt), khớp điểm gãy "khám phá nông" đã biết. Muốn tăng R cần cơ chế khác: nhiều lượt rồi hợp nhất, hoặc phản hồi về độ phủ. Phản hồi độ phủ dễ lộ đáp án vì bộ kiểm đã thấy mọi hit.
4. **Vấn đề tự chấm là cấu trúc, không chỉ là đo lường**: trên MediaStore/TeaStore, bộ kiểm một mình đã ra đúng GT (vì GT do nó dựng). Agent chỉ có giá trị thêm ở chỗ bộ kiểm không thấy (repo ngoài, gọi qua chuỗi, dự án chưa viết regex kênh), mà đó lại là chỗ bộ kiểm không chấm được. Cần GT độc lập và dự án không có regex kênh viết sẵn để đo phần này.
5. Có dấu hiệu bộ kiểm quá chặt (import của client library bị `no_marker`). Chưa quyết định đây là lỗi bộ kiểm hay quy ước.

## Chưa làm
- Bản multi-agent (chỉ có bản một agent).
- Lặp lại (n=1 mỗi cấu hình). Chưa thử vòng sửa thứ 2 vì không cạnh nào cần.
- Đo trên GT độc lập: đang chờ người gán nhãn 48 cạnh MediaStore.
- Thử trên dự án không có regex kênh viết sẵn (nơi agent có thể thêm giá trị). Không làm trên tập test theo ràng buộc.
- Trường hợp cạnh sai thật (FP) để xem agent rút cạnh hay cố bịa evidence.
