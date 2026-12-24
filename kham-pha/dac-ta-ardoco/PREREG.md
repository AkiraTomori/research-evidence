# Đăng ký trước: pilot đặc tả ↔ code trên ArDoCo

Ngày: 2026-12-24. Viết sau khi đọc SAD một lần, trước khi chạy agent.

## Câu hỏi

Phần "đặc tả ngôn ngữ tự nhiên" của đề tài có đi tiếp được theo hướng bằng chứng không: (1) tài liệu kiến trúc có câu khẳng định quan hệ nào mâu thuẫn với code không; (2) agent có kiểm đúng các câu đó so với đáp án có bằng chứng không; (3) LLM có tự rút được các câu khẳng định không.

## Dữ liệu

- SAD của MediaStore (37 câu) và TeaStore (43 câu) trong benchmark ArDoCo; code ở `artifacts/ardoco_code/`.
- Component và thư mục code: bảng `goldstandard_sam-code` của benchmark (bỏ thư mục test).
- Đáp án quan hệ giữa component: `build_gt` đã dựng ngày 2026-12-23 (`luu-tru/architecture-recovery/pilot/gt/out/*/gt_edges.json`): `verified` = có, `no_evidence` = không; `no_code_owner`, `excluded_convention_sink`, `weak_exception_only` = không kiểm được.

## Rút câu khẳng định (tay, [claims_tay.json](claims_tay.json))

- Chỉ tính câu nêu rõ tên hai component trong danh sách, hoặc biến thể rõ ràng (khác khoảng trắng, hoa thường, hậu tố "service"/"provider"/"component"; "Database" = DB; "UI" = WebUI).
- Câu nói chung "service instances", "every running instance" được mở rộng ra 5 service, ghi là mở rộng.
- Chiều: bên gọi hoặc yêu cầu → bên được gọi. "X lấy từ Y", "Y giao cho X" đều là X → Y.
- Câu chỉ ngầm nói tới component (không nêu tên) ghi riêng ở `ngam`, không chấm.

## Chạy

- Agent kiểm: prompt V0 (`mvp-nho/prompt_verify.txt`), component kèm thư mục, mỗi dự án 5 lượt.
- LLM rút câu: [prompt_extract.txt](prompt_extract.txt), mỗi dự án 3 lượt.
- Sonnet, chỉ Read/Grep/Glob.

## Chỉ số và luật

| | Định nghĩa | Ngưỡng |
|---|---|---|
| R1 | Số câu khẳng định (tay) mà đáp án nói "không" | ≥ 1 |
| R2 | Lượt agent khớp đáp án (supported/conditional = có; not_supported = không) trên câu kiểm được | ≥ 80% |
| R3 | Recall của LLM rút câu so với danh sách tay (mỗi lượt, rồi lấy trung bình) | ≥ 80% |

Đi tiếp được khi R1, R2, R3 đều đạt. Chỉ báo cáo: precision của LLM rút câu; quan hệ code có (verified) mà SAD không nhắc; chi phí.
