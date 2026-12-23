# Tóm tắt nhanh (cập nhật 2026-12-23)

Đọc trang này trước. Các file khác là chi tiết và bằng chứng, chỉ mở khi cần.

Đề tài: hệ multi-agent sinh và kiểm chứng sơ đồ kiến trúc phần mềm từ mã nguồn và đặc tả NL, mỗi cạnh dựa trên bằng chứng trong code.

## Đang có gì trong tay

| Thứ | Làm được gì | Giới hạn |
|---|---|---|
| Bộ kiểm cạnh kiến trúc | Nhận sơ đồ và code, trả về từng cạnh có bằng chứng hay không, kèm file:dòng. Chạy dưới 1 giây, không tốn token | Chạy cho Java/EJB và Spring; Scala, Groovy, JS mới một phần. Precision cao (mẫu 15/15 đúng), recall thấp (sót 5/10 mẫu) |
| Prototype agent kết hợp bộ kiểm | Agent đề xuất cạnh, bộ kiểm trả lý do sai, agent sửa. Sửa được 5/5 cạnh bằng chứng sai | Chưa tìm được cạnh thiếu (TeaStore đứng ở R 0.76). Mới có một agent, tự chấm, n = 1 |
| Baseline chạy được | B1, B2, CIAO, Code2DFD; thêm ArchView, Code of Theseus, Code2UML | Chạy trên repo nhỏ thì CIAO và B1 gần trần (P/R 1.00). Chưa chạy repo lớn |
| Dữ liệu và GT | 5 dự án ArDoCo có GT; microSecEnD đã làm sạch (385 cặp); G-R2A (65 cạnh); phiếu gán nhãn mù 48 cạnh MediaStore | Phiếu chưa có người gán. Ba tập test vượt 1M token |
| Phát hiện về GT công bố sẵn | PCM của ArDoCo lệch code ở 4/4 dự án; microSecEnD phải đảo chiều 42% cặp; Code2UML gắn nhầm ít nhất 63% cạnh "not_found"; R2ABench đổi judge thì Edge F1 đổi hơn 3 lần | Chưa có người thứ hai duyệt |

## Dùng cho thực tập (sản phẩm)

Lõi sản phẩm đã có: bộ kiểm và prototype agent. Sản phẩm hình dung là công cụ chọn repo, ra sơ đồ, bấm vào một cạnh để mở đúng dòng code làm bằng chứng, và báo khi sơ đồ trong tài liệu lệch với code.

Chưa có: giao diện (CLI, extension VS Code hoặc web), đóng gói, tích hợp CI, kiểm thử.

## Dùng cho khóa luận (đóng góp)

Đóng góp kỹ thuật, chưa làm:
- C1. Kiểm chứng từng cạnh ngay trong vòng sinh (giải lỗi bằng chứng sai).
- C2. Cơ chế tìm cạnh thiếu trên repo lớn (giải lỗi thiếu cạnh). Đây là phần rủi ro nhất.
- C3. Bộ kiểm có recall cao hơn (đọc config ngoài repo, lần theo chuỗi URL).

Đóng góp về dữ liệu và đánh giá, phần lớn đã có:
- C4. GT kiểm chứng với code và quy ước chấm R1 đến R8.
- C5. Kiểm định các GT và benchmark công bố sẵn (bảng trên).
- C6. Phân loại lỗi của các công cụ khôi phục kiến trúc.

## Đã chốt

- Chiều mũi tên: A → B nghĩa là A gọi hoặc phụ thuộc B; DB chỉ tính X → DB.
- Baseline chính thức: B1, B2, CIAO; thêm Code2DFD trên microSecEnD.
- Chấm hai điểm: chặt và theo quy ước R1 đến R8.
- Chạy LLM bằng subscription; không có chuyên gia đánh giá.

## Chưa chốt

- Trọng tâm: agent, bộ kiểm hay kết hợp.
- Thực tập và khóa luận có dùng chung đề tài không (cần hỏi thầy hoặc giáo vụ).

## Ba việc tiếp theo

1. Gửi thầy tin ngắn: baseline đạt trần trên repo nhỏ, GT công bố sẵn lệch code, nhóm định chạy repo lớn để tìm chỗ gãy, hỏi về trọng tâm.
2. Hai người trong nhóm gán nhãn phiếu 48 cạnh MediaStore.
3. Chọn 1 đến 2 repo lớn ngoài tập test, lập bảng chi phí, rồi chạy CIAO và B2 để xem baseline có gãy không.

## Khi cần chi tiết

| Cần gì | Mở file |
|---|---|
| Số liệu đầy đủ của mọi lượt chạy | `bao-cao-baseline-architecture-recovery-2026-12-23.md` |
| Các quyết định và ngày chốt | `07-nhat-ky-quyet-dinh.md` |
| Prototype agent kết hợp bộ kiểm | `kham-pha/architecture-recovery/proto-huong3/README.md` |
| Bộ kiểm Spring | `kham-pha/architecture-recovery/spring-verifier/README.md` |
| Hướng dẫn gán nhãn | `kham-pha/architecture-recovery/proto-huong3/labeling-guide.md` |
