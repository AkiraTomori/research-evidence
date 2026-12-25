# Quy ước quan hệ mức component (chốt 2026-12-25, trước khi xem dữ liệu repo mới)

Mục đích của sơ đồ: **sơ đồ phụ thuộc giữa các module cho lập trình viên đọc code**. Quy ước chọn theo mục đích này, không theo nguồn sơ đồ nào.

- Component = một module Maven (thư mục có `pom.xml`, khác thư mục gốc repo).
- **A → B đúng** khi module A dùng module B, theo một trong các đường:
  1. `code`: có class trong A phụ thuộc class trong B (Spoon).
  2. `pom`: `pom.xml` của A khai báo dependency `artifactId` = B.
  3. `qua_con`: B là module cha (có `<modules>`), và A dùng (theo 1 hoặc 2) ít nhất một module con cháu của B.
  4. `goi_luc_chay`: A gọi B lúc chạy (HTTP, RPC, message) và code hoặc cấu hình của A nêu B (tên service, URL, topic). Đường này không dò được bằng máy; xác định bằng nhãn gán mù.
- **A → B sai** khi không có đường nào ở trên. Gồm các trường hợp: chỉ có chiều B → A (`nguoc`); A chỉ là module cha chứa B (`chua`); không thấy quan hệ (`khong`).
- Chiều: A → B nghĩa là A dùng B. Mũi tên vẽ theo nghĩa "B cung cấp cho A" là sai chiều.
