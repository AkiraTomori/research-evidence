# Ngách 3: cập nhật sơ đồ class theo commit

Chạy ngày 2026-12-24 · $1.89 theo giá API · n = 1 mỗi commit · Trạng thái: thăm dò

## Câu hỏi

Cho agent sơ đồ cũ cùng diff của một commit, agent có cập nhật đúng các quan hệ commit đó làm đổi không, và có giữ nguyên phần còn lại không?

## Cách làm

- Repo apollo, package `biz.service`. Nhãn là quan hệ nội bộ package theo Spoon, chạy trên `apollo-biz/src/main/java` ở commit cha và commit con. Chạy riêng module cho kết quả trùng 41/41 với chạy cả repo.
- Chọn commit ([find_commits.py](find_commits.py), [commits.json](commits.json)): đi từ HEAD `3e4d1524` về trước, lấy 10 commit gần nhất làm đổi quan hệ (tổng 37 thay đổi: 1 đến 14 mỗi commit, có thêm và xóa class) và 3 commit gần nhất không làm đổi quan hệ (đối chứng).
- Agent thấy repo sau commit (không có `.git`), file `CHANGE.diff` và sơ đồ cũ ([prompt_update.txt](prompt_update.txt), [run_update.sh](run_update.sh)). Claude Code sonnet, chỉ Read/Grep/Glob.
- Đóng băng trước khi chạy: [prereg_sha256.txt](prereg_sha256.txt).

## Kết quả ([score_update.py](score_update.py))

| | Thay đổi đúng | Thay đổi thừa | Chi phí |
|---|---|---|---|
| 10 commit có thay đổi | **37/37** | 0 | $1.53 |
| 3 commit đối chứng | (không có gì để đổi) | 0 | $0.36 |

Mỗi lượt mất 5–16 giây, kể cả commit có diff 14,773 dòng (`9ca8b170`, thêm 14 quan hệ).

**Quan sát phụ:** khoảng 90 commit có sửa file trong package, nhưng chỉ 10 commit làm đổi quan hệ nội bộ package. Phần lớn commit không làm sơ đồ class cũ đi.

## Đọc kết quả thế nào

- Agent cập nhật sơ đồ theo commit đúng hết, rẻ (khoảng $0.15 mỗi commit) và nhanh. Ngách này **chạm trần**.
- Cập nhật từng bước còn **ổn định hơn** sinh lại từ đầu: sinh lại (ngách 1, chế độ full) lệch nhãn Spoon khoảng 9% vì khác quy ước. Cập nhật theo diff thì không đổi nhầm quan hệ nào.

## Giới hạn

- n = 1; 1 repo, 1 package, 13 commit. Phần lớn commit có thay đổi là commit cũ (2016–2018).
- Thay đổi chỉ tính trong một package; chưa thử quan hệ giữa package hay mức service.
