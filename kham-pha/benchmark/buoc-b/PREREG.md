# Bước B: chuỗi kiểm chứng ở mức service (dev 5 app, test 8 app)

Ngày: 2026-12-25. Viết và đóng băng (SHA-256) trước khi chạy bất kỳ lượt nào của bước này.

## Câu hỏi

Cách "agent phân loại loại kết nối, luật cố định quyết định" (TN17, TN18 ở mức class) có dùng được ở mức service không, và có hơn cách cũ (agent tự phán, prompt V0) không?

## Dữ liệu ([make_inputs.py](make_inputs.py), [inputs.json](inputs.json))

- **Đáp án do người gán, không phải Claude:** quan hệ có thật = cạnh GT của microSecEnD (tác giả dataset gán tay); quan hệ giả = cặp service không có quan hệ ở cả hai chiều (đã dựng ở TN02, TN09).
- **Dev:** 5 app của [bang-chung-ngoai-repo](../../bang-chung-ngoai-repo/README.md); thư mục làm việc có app và repo config riêng ở thư mục anh em. 147 quan hệ (132 thật, 15 giả).
- **Test:** 8 app của [tap-test-f3](../../tap-test-f3/README.md); thư mục làm việc là bản code gốc nguyên vẹn. 215 quan hệ (189 thật, 26 giả).
- Loại trừ chốt trước: quan hệ có node `user` được gán thư mục (lỗi ánh xạ đã biết ở TN02, TN09). 18 quan hệ bị loại.

## Cấu hình ([run.py](run.py))

| | Prompt | Quyết định |
|---|---|---|
| Cũ | [prompt_cu.txt](prompt_cu.txt) (= prompt V0 của TN02, TN09) | Agent tự phán: `supported`/`conditional` là giữ |
| Mới | [prompt_moi.txt](prompt_moi.txt): agent trả loại kết nối mức service | Luật: giữ `service_call`, `gateway_route`, `infrastructure`, `datastore`, `messaging`, `external`; `implicit` là **ngầm định, không tính là đã kiểm chứng** (không giữ); còn lại bỏ |

Cả hai: một lần gọi agent + một lần hỏi lại cho quan hệ chưa được trả lời; sonnet; chỉ Read/Grep/Glob. Mỗi app 5 lượt mỗi cấu hình. Chạy thử 1 lượt trên 1 app dev để bắt lỗi pipeline; nếu phải sửa code chạy thì ghi lại, không sửa prompt hay luật.

## Luật (cho cấu hình mới; tập test quyết định kết luận, dev báo kèm)

1. Giữ sai (quan hệ giả) ≤ 5% số lượt.
2. Giữ đúng (quan hệ thật) ≥ 85% số lượt.
3. Số quan hệ thật đổi kết luận giữ/bỏ giữa 5 lượt ≤ 15%.
4. Hơn cách cũ: giữ sai ít hơn ≥ 3 lượt, hoặc ít hơn ≥ 5 quan hệ đổi kết luận, hoặc giữ đúng cao hơn ≥ 5 điểm; đồng thời giữ đúng không thấp hơn cũ quá 5 điểm.

Cách đọc, chốt trước: **Đạt** = 1–4 đúng. **Trung lập** = 1–3 đúng, 4 sai (tốt nhưng không phân biệt được với cách cũ). **Không đạt** = một trong 1–3 sai.

Báo thêm (không thuộc luật): số lượt `implicit` trên quan hệ thật và giả; trạng thái theo loại.

Không sửa prompt, luật hay dữ liệu sau khi thấy kết quả.

## Giới hạn biết trước

- Dev đã dùng ở TN02, TN05, TN06; test đã dùng ở TN09 (điều kiện khác: config bị tách). Prompt mới chưa chạy trên app nào.
- Quan hệ giả ít (15 và 26). Một model.
- Theo luật, quan hệ ngầm định có thật (F3) bị tính là không giữ, nên giữ đúng có thể thấp hơn cách cũ ở đúng nhóm này. Đây là lựa chọn chủ ý: không có bằng chứng thì không tính là đã kiểm chứng.
