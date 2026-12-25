# Hướng dẫn gán nhãn quan hệ module (mức component)

Ngày 2026-12-25. Viết và đóng băng (SHA-256) trước khi gán. Quy ước: [../QUY-UOC.md](../QUY-UOC.md).

## Dữ liệu

28 quan hệ module → module trong sơ đồ DeepWiki của 4 repo (Sentinel, JeecgBoot, mall-swarm, xxl-job) mà bước dò bằng máy **không** thấy A dùng B qua code (Spoon), dependency trong `pom.xml`, hay qua module con của B; và module A có code. Danh sách: `danh_sach_<repo>.csv` (tên hai module và thư mục, tương đối với thư mục gốc repo).

## Câu hỏi cho mỗi quan hệ A → B

Module A có dùng module B không, theo đường nào?

## Nhãn (chọn một; khớp nhiều nhãn thì chọn nhãn đứng trước)

| Nhãn | Nghĩa |
|---|---|
| R | A gọi B lúc chạy (HTTP, RPC, Feign, message qua topic/queue, websocket), và code hoặc cấu hình của A nêu B (tên service, URL, topic, tên bean) |
| C | A dùng B qua code hoặc build mà bước máy bỏ sót (ví dụ dependency khai báo ở module cha, class nạp bằng tên, SPI `META-INF/services`) |
| N | Ngược chiều: B dùng A, A không dùng B |
| P | Chỉ là quan hệ chứa hoặc cùng nhóm: A và B cùng thuộc một module cha, hoặc A là ví dụ/tài liệu cho B, nhưng A không dùng B |
| W | Không có quan hệ nào giữa A và B |
| ? | Đọc xong vẫn không xác định được |

## Cách làm

- Người gán: agent Claude mới, không có ngữ cảnh các thí nghiệm trước; chỉ đọc file này, QUY-UOC.md, danh sách và code của repo được giao; chỉ đọc và grep. Chưa có output công cụ nào trên 4 repo này.
- Mỗi nhãn ghi bằng chứng `file:dòng` và một câu lý do.
- Kết quả: `nhan_<repo>.csv`, cột `canh,nhan,bang_chung,ly_do,nguoi_kiem_2,nhan_kiem_2,ghi_chu_kiem_2` (ba cột cuối để trống).
