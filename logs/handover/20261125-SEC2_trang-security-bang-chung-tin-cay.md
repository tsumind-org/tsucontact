# PHIẾU YÊU CẦU SEC2 - Trang `/security` với bằng chứng tin cậy TỰ KIỂM CHỨNG ĐƯỢC

- **Mã phiếu**: 20261125-SEC2 (bản sao cho repo) - **Từ**: phiên `tsudev-8d`, 25/11/2026, theo yêu cầu chủ dự án - **Trạng thái**: ĐÓNG (30/11/2026)
- **Phiếu gốc (ĐỌC mục 0-2 TRƯỚC)**: `~/projects/logs/handover/20261125-SEC2_trang-security-bang-chung-tin-cay-toan-he.md`
- **Website của repo**: contact.tsudev.com

## Việc của repo này

E4 security.txt (Contact security@tsudev.com, test Expires) · E5 SSL Labs · E6 Observatory · trang /security thật (mục 2 phiếu gốc) · E8 SignPath (app Windows).

## Ràng buộc (tóm tắt phiếu gốc mục 0)

- TUYỆT ĐỐI không nhãn trang trí: mỗi mục có liên kết tới trang kết quả của bên thứ ba + ngày đo; không có ⇒ không hiện.
- Chỉ khai sự thật; điểm thấp hiện đúng số; không áp dụng ⇒ ghi lý do.
- Số liệu lấy từ tệp trong repo lúc build (không gọi API ngoài khi người xem mở trang).
- Biểu mẫu (Best Practices, SignPath, SSL Labs, Observatory, HSTS preload): mở Edge hồ sơ `tsudev-bp` theo phiếu gốc mục 0.4;
  đăng nhập/OTP/giấy tờ ⇒ 👤 tự nhập. Mỗi lúc một phiên dùng hồ sơ; đóng Edge khi xong.
- Làm trong PR kế tiếp của repo nếu nhỏ; xong ghi một dòng dưới đây + cập nhật hàng của repo ở bảng mục 3 phiếu gốc; `akb` theo chuẩn.

## Kết quả xử lý

- 25/11/2026 - tsudev-8d: mở phiếu.
- 30/11/2026 - agent-tsucontact (SES-20261130-1847-c27d): **XONG** (#54, deploy `76eca204`; production kiểm bằng nội dung
  `Báo lỗ hổng`). Đo bằng API: SSL Labs A+ ×4, Observatory A+ 140 (12/12), HSTS `tsudev.com` preloaded, BP 16836 passing,
  Scorecard 7.3, PVR bật, VirusTotal 26.11.2201 0/74 (đo 22/11). `docs/security/trust.json` + `tin-cay.ts` (dừng build:
  thiếu trường, trỏ về chính site, đo > 120 ngày); security.txt mailto + Policy `/security/`, cổng Expires/Canonical
  theo `SITE`. E8 SignPath: mục Chưa có (hoãn - chưa đạt ngưỡng). Bẫy: CodeQL `js/incomplete-sanitization` khi ghép
  `SITE` vào RegExp chỉ thoát `.` ⇒ thoát mọi ký tự đặc biệt.
