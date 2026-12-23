# Phiếu DL1 - Bẫy thư mục dữ liệu khi đổi định danh app (tsucontact)

- **Từ**: phiên điều phối tsumind-standards, 01/12/2026 (phát hiện gốc: qulythuchi PR #100/#111) - **Trạng thái**: MỞ
- **Phiếu gốc**: `~/projects/tsudev-standards/tsudev-standards/logs/handover/20261201-DL1_bay-thu-muc-du-lieu-khi-doi-dinh-danh.md`

## 1. Vấn đề

Đổi định danh tưởng chỉ là chữ thương hiệu (Tauri `identifier`, Flutter Windows `CompanyName`/`ProductName` trong `Runner.rc`, Linux `APPLICATION_ID`,
bundle ID macOS, tên thư mục `%AppData%` tự đặt) làm đổi thư mục dữ liệu ⇒ bản kế tiếp mất cấu hình/khoá/CSDL của người dùng. CI không bắt (test chạy thư mục tạm).


## 2. Việc cần làm

- [ ] Liệt kê mọi định danh quyết định nơi lưu dữ liệu/khoá của app (theo bảng mục 2 phiếu gốc) và so với bản phát hành cuối.
- [ ] Nếu PR TM7 đã/sẽ đổi định danh đó: thêm bước chép lần chạy đầu + test nâng cấp, HOẶC giữ định danh cũ. KHÔNG gộp vào PR "đổi chữ thương hiệu".
- [ ] Ghi kết quả mục 3, báo phiên điều phối.

## 3. Kết quả (agent repo điền)

-
