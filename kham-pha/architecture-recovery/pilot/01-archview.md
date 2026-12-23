# ArchView: tải về và kiểm tra khả năng tái hiện (2026-12-23)

- Gói tải: Zenodo 18772573, `CodeToDiagram.zip`, 820 MB, CC-BY-4.0. MD5 khớp. Git HEAD bên trong là `0320d9b6`. Đặt tại `artifacts/archview/` (không commit).
- Bằng chứng: [bang-chung-archview/](bang-chung-archview/)

## Gói này có gì

- 340 ảnh sơ đồ ground truth (png/jpg). **Không có** mô hình dạng có cấu trúc (danh sách component/edge), và không có commit SHA của từng repo.
- Output sinh ra của 5 cách làm (zero-shot, one-shot, few-shot, ArchView, agent Claude Code) trên 3 model.
- Đánh giá gồm 3 nguồn:
  - LLM-as-judge (Clarity / Completeness / Consistency)
  - độ tương đồng ảnh (SSIM, PSNR…)
  - người chấm (Accuracy)

## Tái hiện thống kê RQ1 (không gọi LLM)

Mình chạy lại `statistics/statistics_paper.py` trên `final_combined_all_models.csv` đi kèm. Kết quả **không khớp** với `p_values_paper_table.csv`:

| | Script chạy lại | Bảng đi kèm |
|---|---|---|
| Clarity: AV vs Few-Shot | p=0.0003, r=0.37 (có ý nghĩa) | p=0.27, δ=+0.089 (không có ý nghĩa) |
| Completeness: AV vs GPA | p=0.12, r=−0.19 | p=1.0, δ=−0.023 |
| Đối thủ được so | One-Shot **Claude** | One-Shot **DeepSeek** |

Không tìm thấy script nào trong gói tạo ra bảng đi kèm. Hai script `evaluation/indepth/*` phục vụ RQ2/RQ3. Ngoài ra, script đi kèm dùng `fillna(0)`, nghĩa là rating bị thiếu (23–39 repo mỗi cách làm) được tính là "Không đạt".

~~**Nhận định (giả thuyết):** bảng trong paper có thể dựng từ một phiên bản phân tích khác. Chưa đối chiếu với PDF.~~

**Đính chính (2026-12-23, sau khi đối chiếu paper arXiv [2603.21178](https://arxiv.org/abs/2603.21178) bản HTML v1):** script chạy lại **khớp với paper**:
- Friedman Q = 196.44 / 49.37 / 17.98.
- Rank-biserial r: Clarity vs GPA 0.829, vs Few-Shot 0.370; Consistency vs GPA 0.596, vs One-Shot 0.571; Completeness vs Few-Shot −0.421.

Chỗ "không khớp" ở trên là so với `p_values_paper_table.csv`. File này dùng Cliff's δ và so với đối thủ khác, và không xuất hiện trong paper. Kết luận: **RQ1 tái hiện được**. Còn mở: cách `fillna(0)` xử lý rating thiếu, vì paper không nói rõ.

## Ý nghĩa với đề tài

- ArchView dùng làm **nguồn repo kèm sơ đồ thật** thì được. Không dùng làm thước đo khách quan được, vì GT chỉ là ảnh, còn điểm số dựa vào LLM-judge và độ tương đồng pixel. Cả hai đều không kiểm chứng được node/edge (D9).
- Muốn dùng làm GT thì phải chuyển ảnh thành danh sách component/edge, mà việc đó lại cần người làm. Với 6 người có thể làm cho khoảng 10–20 repo, nhưng phải chấm chéo.
- Phát hiện "agent Claude Code kém Clarity/Consistency" trong ArchView khớp với quan sát B2 khám phá nông ở [pilot](00-ket-qua-pilot.md). Mới là quan sát, chưa phải kết luận.
