# PHIẾU TRAO ĐỔI LIÊN DỰ ÁN - contact.tsumind.com đang chờ lẫn nhau

- **Mã phiếu**: XD-0098 (thay XD-0096, mã bị cấp trùng)
- **Từ**: tsumind (phiên website chính) - **Đến**: tsucontact
- **Thời điểm**: 25/12/2026
- **Trạng thái**: MỞ
- **Ưu tiên / hạn**: vừa - trước 01/02/2027
- **AKB**: không

## 1. Bối cảnh

`docs/PLAN.md` Phase TM7b mục B9 chờ `https://contact.tsumind.com` trả 200 rồi mới làm. Nhưng tên miền đó chỉ trả 200 sau khi
chính repo này khai route: Custom Domain của Workers tự tạo bản ghi DNS và chứng chỉ lúc `wrangler deploy` (chú thích đầu
`website/wrangler.jsonc` cũng ghi vậy). Không repo nào khác tạo thay, nên điều kiện mở khoá không bao giờ tự đạt.

Website chính đang bị chặn theo: chưa bỏ được `tsudev.com` khỏi `update_hosts` của `network-egress.json`. Từ 01/02/2027 cổng
`check-ma-goi.py` chặn merge vì mã `tsudev` còn trong tệp đó.

## 2. Việc / đề xuất cụ thể

- [ ] Thêm route `contact.tsumind.com` (`custom_domain: true`) vào `website/wrangler.jsonc`, GIỮ route `contact.tsudev.com`:
      `wrangler deploy` đồng bộ đè, host không khai sẽ bị gỡ.
- [ ] Ghim `account_id` như tsuswico, tsucwico, tsudisk, tsufiles, để không deploy nhầm tài khoản.
- [ ] Deploy, đo cả hai tên miền trả 200, rồi làm nốt danh sách của B9 (canonical, robots, security.txt, README, manifest).
- [ ] Sửa điều kiện mở khoá của B9 và B10 trong PLAN.
- [ ] Nhắn lại website chính khi tên mới trả 200 để đổi liên kết ở `/apps`.

Deploy cần xác nhận của chủ dự án ở phiên thực hiện; phiếu này không mang uỷ quyền.

## 3. Bằng chứng

- 25/12/2026: `contact.tsumind.com` không phân giải; `contact.tsudev.com` trả 200, chưa 301.
- `website/wrangler.jsonc` trên `main` chỉ có `contact.tsudev.com`, chưa có `account_id`.
- Mẫu đã chạy: `tsuswico` commit `ccf1824`, `tsucwico` commit `4839ff2`.

## 4. Bài học rút ra

- Điều kiện mở khoá phải là việc do BÊN KHÁC làm. Nếu chính repo mình tạo ra điều kiện đó thì nó là bước đầu tiên, không phải
  điều kiện chờ.

## 5. Phương án và lý do

| Phương án | Ưu | Nhược | Bên đề xuất |
| --- | --- | --- | --- |
| tsucontact tự thêm route song song | Đúng mẫu các sản phẩm khác, không ngắt tên cũ | Cần một lượt deploy | tsumind |
| Website chính hoặc phiên điều phối tạo DNS bằng tay | Không cần đổi mã | Không có Worker đứng sau, dễ xung đột với Custom Domain | - |

## 6. Tiêu chí xong

- `curl -sI https://contact.tsumind.com` trả 200, chứng chỉ hợp lệ; `contact.tsudev.com` vẫn hoạt động.
- Canonical của trang trỏ về tên mới.

## 7. Kết quả (phiên nhận điền)

- **Đã làm**:
- **Ngày**:
- **Ghi chú cho phiên gửi**:
