# V0 (nhờ agent kiểm) trên sơ đồ cấp class của Dokovic & Rakocevic

[← Thí nghiệm mức service](../README.md) · Chạy ngày 2026-12-23 · Trạng thái: thăm dò, n = 1, 125 quan hệ

## Câu hỏi

Ở mức service, V0 (Claude Code tự đọc code để kiểm sơ đồ) đúng 27/28. Lên cấp class, với sơ đồ nhiều quan hệ hơn, agent còn kiểm đúng không, và có thua bộ kiểm deterministic không?

## Cách làm

- **Sơ đồ** ([make_inputs.py](make_inputs.py), [diagrams_class.json](diagrams_class.json)): 4 sơ đồ C3 "chỉ code" của luận văn A28, chọn trước khi chạy (sơ đồ lớn, có lẫn quan hệ đúng và sai, bỏ gpt-4.1-nano). Chỉ lấy quan hệ có hai đầu là class trong package, bỏ self-loop và trùng lặp. Tổng 125 quan hệ (34–48 mỗi sơ đồ maven, 6 ở spring-boot-admin).
- **Nhãn** ([labels_class.json](labels_class.json)): Spoon của nhóm Dokovic (trường `depends_on_internal`). Có 89 quan hệ có (T), 36 không có (F). Không dùng công cụ của nhóm để gán nhãn.
- **V0** ([run_v0_class.sh](run_v0_class.sh)): cùng prompt và cờ với thí nghiệm mức service, sonnet, chỉ Read/Grep/Glob.
- **Baseline deterministic**: `build_gt.py` của nhóm, lấy kết quả có sẵn từ [ngoai-dokovic-c3](../../ngoai-dokovic-c3/README.md) ([det_class.json](det_class.json)). Chỉ "verified" mới tính là có quan hệ; quan hệ chỉ qua exception (`weak_exception_only`) tính là không có.
- Đóng băng: [prereg_sha256.txt](prereg_sha256.txt) ghi trước khi chạy V0. [score_class.py](score_class.py) viết trong lúc V0 chạy, trước khi có kết quả.

## Kết quả

| | Đúng theo nhãn Spoon | T (89) | F (36) | Chi phí, thời gian |
|---|---|---|---|---|
| V0 nhờ agent | 118/125 | 89 | 29 | $0.61 quy đổi cho 4 sơ đồ, 11–63 giây mỗi sơ đồ |
| build_gt.py | 118/125 | 83 | 35 | 0, dưới 1 giây |

V0 trả lời đủ 125/125 quan hệ; 183/185 trích dẫn là file:dòng có thật.

**Kiểm tay 7 quan hệ V0 nói "có" mà Spoon nói "không":** cả 7 đều có cơ sở trong code.
- 5 quan hệ qua exception hoặc kiểu lồng nhau mà Spoon không đếm, ví dụ `ProjectSorter.java:90` `throw new DuplicateProjectException(`, `ProjectDependenciesResolver.java:35` `throws DependencyResolutionException`, `DefaultModelBuilder` dùng `ModelProblem.Severity`.
- 2 quan hệ gián tiếp qua một interface trung gian (`FileModelSource implements ModelSource2`, `DefaultModelProblemCollector implements ModelProblemCollectorExt`). V0 tự ghi là "indirectly".

**6 quan hệ build_gt bỏ qua** đều là quan hệ chỉ qua exception, mà quy ước của nhóm xếp vào loại yếu. Spoon tính chúng là có.

Vậy 7 "lỗi" của V0 là lệch quy ước so với Spoon, không phải V0 bịa. Trong mẫu này không thấy V0 nhận một quan hệ không có cơ sở trong code.

## Đọc kết quả thế nào

- Ở cấp class, với sơ đồ đến 48 quan hệ, V0 kiểm ngang bộ kiểm deterministic và ngang Spoon, rẻ (khoảng $0.15 mỗi sơ đồ) và nhanh (dưới 1 phút).
- Cùng với thí nghiệm mức service (V0 27/28), giả thuyết "agent không đọc kịp nên cần bộ kiểm deterministic" **chưa thấy đúng** ở cả hai mức với cỡ sơ đồ đã thử.
- Chỗ khác nhau giữa các bộ kiểm chủ yếu là **quy ước**: exception có tính là phụ thuộc không, quan hệ gián tiếp có tính không. Không phải chỗ công cụ nào đó đọc sai code.

## Giới hạn

- n = 1 cho mỗi sơ đồ; chưa đo V0 chạy lại có ra cùng kết luận không.
- Sơ đồ lớn nhất 48 quan hệ, 29 class; chưa thử sơ đồ hàng trăm quan hệ hay toàn bộ repo lớn.
- Nhãn Spoon là phân tích tĩnh, có cách đếm exception riêng; kiểm tay mới làm cho 7 quan hệ V0 lệch nhãn, chưa kiểm các quan hệ V0 và Spoon cùng đồng ý.
- Code jhipster, spring-boot-admin là bản hiện tại, có thể khác bản nhóm Dokovic dùng (xem README ngoai-dokovic-c3).
