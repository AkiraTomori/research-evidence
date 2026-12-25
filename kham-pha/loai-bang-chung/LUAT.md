# Luật chốt trước khi chạy (2026-12-25)

So với lượt cũ ở ../so-do-deepwiki/runs (prompt agent tự phán giữ/bỏ), trên 101 mũi tên có nhãn nháp (../nhan-tay-deepwiki/nhan.csv), chấm như cham.py (quy ước runtime: đúng = D,I,K,M; không đúng = G,L,N,W; I2 báo riêng; tính theo lượt, 5 lượt).

Đạt nếu cả ba:
1. Số mũi tên K+M+I2 đổi kết luận giữ/bỏ giữa 5 lượt ≤ 9/24 (cũ 19/24).
2. Giữ sai (G,L,N,W) ≤ 3/310 lượt (cũ 0/310).
3. Giữ đúng (D,I,K,M) ≥ 69% lượt (cũ 69%).

Giới hạn biết trước: luật loại kết nối bám theo hướng dẫn nhãn (chính là mục đích: làm quy ước thành luật tường minh); nhãn là nháp; đây là dữ liệu dev.
