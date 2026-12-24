# Đăng ký trước: chạy công cụ trên sơ đồ DeepWiki

Ngày: 2026-12-24. Viết trước khi xem nhãn Spoon của các mũi tên và trước khi chạy agent.

## Câu hỏi

1. Sơ đồ DeepWiki (loại sơ đồ người dùng phàn nàn) có bao nhiêu mũi tên class → class không có căn cứ trong code?
2. MVP (`archcheck.py`, chế độ đánh giá) có gỡ được các mũi tên đó mà không gỡ nhầm mũi tên có thật không?

## Dữ liệu

- Sơ đồ: toàn bộ khối Mermaid `flowchart`/`graph`/`classDiagram` trong wiki DeepWiki của apollo, spring-boot-admin, mall, lấy qua MCP chính thức `mcp.deepwiki.com` (`read_wiki_contents`) ngày 2026-12-24.
- Chỉ chấm mũi tên mà cả hai đầu là tên một class Java có đúng 1 file trong bản code mới nhất (không tính test). Node khái niệm, module, database bị loại, không đoán ([make_inputs.py](make_inputs.py)). Mỗi mũi tên khác nhau tính một lần.
- Bản code: shallow clone nhánh mặc định ngày 2026-12-24 (apollo `3e4d152`, spring-boot-admin `d59da03`, mall `dcaa93b`).
- Nhãn: Spoon (extractor nhóm Dokovic, bản gốc) chạy trên đúng bản code đó.
- maven, jabref: Spoon không chạy được trên bản code mới nhất, nên chỉ báo số liệu mô tả, không chấm.

## Phân loại mũi tên A → B (không dùng agent)

| Nhóm | Định nghĩa |
|---|---|
| S | Spoon: B nằm trong `depends_on_internal` của A |
| R | Không S, nhưng A nằm trong `depends_on_internal` của B (ngược chiều) |
| N | Không có theo Spoon ở cả hai chiều |
| ref | Tên B có trong code của A, bỏ import, package, comment (`archcheck.prescan`) |
| ind | A kế thừa tới class nhắc B, tối đa 3 tầng (`archcheck.indirect`) |
| U (không căn cứ) | N, không ref, không ind |

## Chạy công cụ

`run_eval.py` dùng nguyên các hàm của `mvp-nho/archcheck.py` (quét trước, quét kế thừa, agent kiểm + chạy lại một lần, lọc bằng chứng, luật getter). Khác MVP duy nhất ở chỗ: danh sách class lấy từ hai đầu mũi tên (có thể khác package), không lấy theo một package. Mỗi repo 5 lần, Sonnet.

## Chỉ số và luật

| Chỉ số | Định nghĩa | Ngưỡng |
|---|---|---|
| F (có lỗi thật để đo) | U / tổng mũi tên chấm được, gộp 3 repo | ≥ 3% |
| M1 bỏ nhầm | Số lượt mũi tên S bị bỏ / (số mũi tên S × số lượt) | ≤ 2% |
| M2 gỡ được | Số lượt mũi tên U không nằm ở nhóm trực tiếp / (số mũi tên U × số lượt) | ≥ 80% |
| Lượt lỗi | Lượt không ra `result.json` | ≤ 2/15 |

- Nếu F không đạt: kết luận "sơ đồ class của DeepWiki gần sạch trên 3 repo này", M2 chỉ báo cáo.
- ĐẠT khi F, M1, M2 và lượt lỗi đều đạt. Không đổi luật sau khi thấy kết quả.
- Chỉ báo cáo, không có ngưỡng: số mũi tên R và cách công cụ xử lý; mũi tên N có ref (nghi Spoon sót); tỉ lệ mũi tên chấm được trên tổng mũi tên trong sơ đồ; chi phí.

## Ghi chú biết trước

- M1 phần lớn được bảo đảm bởi thiết kế: mũi tên S thường có ref nên quét trước giữ luôn. Phần có thông tin là mũi tên S mà không có ref.
- U dùng cùng phép tìm tên với bước quét trước, nên quét trước không bao giờ giữ U; M2 đo agent và bước lọc. Phần độc lập với công cụ là Spoon.
- Mũi tên DeepWiki có thể mang nghĩa luồng dữ liệu hoặc sự kiện, không phải "A dùng B". Mũi tên ngược chiều được báo riêng, không tính vào U.
- Mũi tên chấm được chỉ là phần nhỏ của sơ đồ DeepWiki; kết luận chỉ nói về phần này.
