# Thăm dò mức component (module Maven) trên sơ đồ DeepWiki

Ngày 2026-12-25 · $0 (không dùng LLM, chỉ script) · Trạng thái: thăm dò, không có luật chốt trước

## Câu hỏi

Ở mức component, quan hệ trong sơ đồ do công cụ thật (DeepWiki) vẽ có kiểm được bằng cách gom quan hệ class lên module không, và có giống tình huống F6 (lệch quy ước) ở mức service không?

## Cách làm

- [dem.py](dem.py): tách quan hệ trong khối `flowchart`/`graph` của wiki DeepWiki (hàm tách chép nguyên từ so-do-deepwiki), giữ quan hệ mà hai đầu khớp chặt tên module Maven (hoặc tên bỏ tiền tố dự án). 6 repo: apollo, spring-boot-admin, mall, eladmin, PowerJob, novel. novel chỉ có 1 module nên không có quan hệ loại này.
- [dap_an.py](dap_an.py): đáp án bằng máy, không dùng Claude: A → B có nếu có class trong A phụ thuộc class trong B theo Spoon (file → thư mục `pom.xml` gần nhất). Kèm: A có khai báo dependency B trong `pom.xml` không.
- [phan_loai.py](phan_loai.py): xếp mỗi quan hệ theo bằng chứng dò được bằng máy: code > pom > chứa (B nằm trong `<modules>` của A) > ngược chiều > không thấy.

## Kết quả

89 quan hệ module → module ở 5 repo (apollo 32, spring-boot-admin 13, mall 11, eladmin 7, PowerJob 26).

| Loại bằng chứng (dò bằng máy) | Số quan hệ | Ví dụ |
|---|---|---|
| Code: có class của A dùng class của B | 27 (30%) | mall `mall-admin → mall-mbg` |
| Pom: A khai báo dependency B, không có class nào dùng (module "starter", "assembly") | 16 (18%) | `spring-boot-admin-starter-server → spring-boot-admin-server` |
| Chứa: B là module con của A (pom cha) | 7 (8%) | `spring-boot-admin-samples → spring-boot-admin-sample-eureka` |
| Ngược chiều: B dùng A (theo code hoặc pom) | 24 (27%) | PowerJob `powerjob-server-persistence → powerjob-server-core` (core dùng persistence) |
| Không thấy bằng máy | 15 (17%) | apollo `apollo-portal → apollo-adminservice` (gọi HTTP), `apollo-biz → apollo-audit` (audit là pom cha của audit-api) |

## Đọc kết quả thế nào

- 📝 **Chỉ kiểm theo code thì 70% quan hệ module của DeepWiki bị coi là không có căn cứ, và kết luận đó phần lớn sai.** Sơ đồ module trộn ít nhất 5 kiểu quan hệ: phụ thuộc code, phụ thuộc build (pom), quan hệ chứa, chiều ngược (mũi tên vẽ theo nghĩa "cung cấp cho"), và quan hệ lúc chạy (HTTP giữa service).
- 📝 **Đây là cùng bài toán với F6:** khó nhất không phải tìm bằng chứng mà là chốt quy ước. Ở cả ba mức đã thử (class: 19% quan hệ DeepWiki ngược chiều; component: 27%; service: GT là luồng dữ liệu), chiều và nghĩa của quan hệ không thống nhất giữa các nguồn.
- ✅ **Gom bằng máy đã có bằng chứng cho 50/89 quan hệ (56%)** (code, pom, chứa), không cần agent. Phần còn lại (ngược chiều, không thấy) là chỗ cần agent phân loại và luật quy ước, đúng thiết kế "agent tìm và phân loại, luật quyết định".

## Giới hạn

- Thăm dò, không có luật chốt trước; 89 quan hệ, 5 repo; chỉ khớp tên module chặt (bỏ node khái niệm).
- Đáp án code dựa vào Spoon; Spoon có thể sót quan hệ qua generic, reflection.
- Chưa đọc tay từng quan hệ "không thấy".
