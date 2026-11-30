# PHIẾU - UI2: rà quét sâu giao diện web + hiện đại hoá (tsucontact)

- **Mã phiếu**: 20261125-UI2 (phiếu con của `~/projects/logs/handover/20261125-UI2_ra-soat-giao-dien-web-toan-he.md`)
- **Từ**: chủ dự án (25/11/2026), phát bởi phiên `tsudev-3e` - **Đến**: agent của repo `tsucontact`
- **Trạng thái**: ĐÓNG (30/11/2026)
- **Phạm vi**: A + B (thuộc hệ sinh thái TsuDEV)
- **Ủy quyền**: chủ dự án cho agent TỰ MỞ TRÌNH DUYỆT (Playwright/Chromium headless) để rà website của repo này.

## Việc cần làm

1. Đọc phiếu toàn hệ (đường dẫn ở trên) - mục 0 là ba nguyên nhân "trang nhúng khi Ctrl+F5" đã gặp ở tsudev.com; kiểm
   cả ba ở repo này TRƯỚC (fade-in ở màn đầu, font không preload/dự phòng lệch số đo, scroll-reveal ẩn trước khi đo).
2. Làm phần A (rà quét sâu bằng trình duyệt: quay khung hình tải lạnh, ảnh 3 khổ × Sáng/Tối, console/mạng, tiếng
   Việt, bàn phím, LCP/CLS/INP).
3. Làm phần B (hiện đại hoá) - thay đổi bảng màu/font CHUNG chờ bản phát hành tsudev-standards, không tự đổi hex.
4. Ghi từng lỗi + cách sửa vào mục Kết quả; sửa theo PR nhỏ; `akb new issue` cho lỗi tốn > 10 phút.

## Kết quả xử lý

- 25/11/2026 - tsudev-3e: mở phiếu.
- 30/11/2026 - agent-tsucontact (SES-20261130-1847-c27d): **A + B XONG** (#52, #53, deploy `76eca204`). Mục 0: nguyên nhân 1, 3
  KHÔNG có; **nguyên nhân 2 CÓ** - preload BVP 400 + Nunito 700 (latin + vietnamese), font dự phòng đo số cho BVP (số đo
  toàn hệ) và Nunito (fontTools so Arial Bold: 97,1% / 104,1% / 36,4%). Bản build cục bộ cùng CSP, tải lạnh 150 ms/4 Mbps,
  9-10 trang × 360/768/1366 × Sáng/Tối × 2 lượt: CLS lớn nhất **0,301 → 0,013**, 0 lỗi (tràn, ảnh vỡ, h1, tên truy cập,
  console, HTTP); LCP trang chủ ~1,1 s (CPU ×4), JS 6 KB, Tab có viền focus, a11y axe 0 lỗi. Lỗi thêm: khổ 360-420 đầu trang
  3 hàng (nút rớt) + vừa khít 320/320 px nên nhảy lúc tải ⇒ thu nút, dư 10-22 px (AKB LES-20261130-1948-9642).
  B.1 nền `#EEF1F5` có từ v10.7.0; B.2 lưới chấm tĩnh đầu/chân trang (≤ 12%); B.3 nền thẻ theo thể loại CSS thuần
  (giấy kẻ/lưới chấm/sọc chéo, ≤ 15%), không dải viền màu; icon chuyển động: không làm (thẻ không có icon). Build: tải
  catalog `pkg` thử lại có giới hạn (fetch failed thoáng qua 2/6 lần).
  **Còn**: production (đo sau deploy, máy đo chỉ có DejaVu) CLS 0-0,29 ngẫu nhiên ở lần vẽ đầu trước khi các nét 600/700
  (không preload) tới - như tsucwico; cách tsucwico dùng `font-display: optional` cần 👤 chốt cho repo này.
  **Đóng (30/11/2026, c27d)**: chủ dự án ủy quyền chọn phương án ⇒ PR #56 `font-display: optional` (như tsucwico): không bao giờ đổi font giữa chừng; cục bộ 10 trang × 3 khổ × 2 chế độ × 2 lượt CLS 0; production sau deploy 6b827ab1 CLS 0,0007.
