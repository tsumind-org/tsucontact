# Mô hình đe dọa - TsuContact

- **Phạm vi**: tệp CSV đưa vào, tệp vCard và báo cáo xuất ra, cài đặt trên máy, đường mạng kiểm phiên bản, chuỗi cung ứng.
- **Cập nhật**: 25/12/2026. Tách từ mục 5 của `docs/ARCHITECTURE.md`.

## 1. Tài sản và ranh giới tin cậy

| Tài sản | Ở đâu | Ghi chú |
| --- | --- | --- |
| Danh bạ đang mở | Bộ nhớ của ứng dụng | Không ghi xuống đĩa cho tới khi người dùng bấm xuất |
| Tệp vCard, báo cáo lỗi | Nơi người dùng chọn | Từ lúc này do người dùng giữ |
| Cài đặt giao diện | `%LOCALAPPDATA%\tsucontact\settings.json` | Không chứa dữ liệu danh bạ |
| Bản kê phiên bản đã đệm | `%LOCALAPPDATA%\tsucontact\versions.json` | Có chữ ký, không chứa dữ liệu người dùng |

Ranh giới: (A) tệp CSV không tin cậy đi vào ứng dụng; (B) ứng dụng với `tsumind.com` qua HTTPS; (C) ứng dụng với trình duyệt.

## 2. Mối đe dọa và biện pháp

| Mối đe dọa | Biện pháp | Test chặn |
| --- | --- | --- |
| Chèn vCard: ô chứa xuống dòng sinh liên hệ giả (đã khai thác được ở bản cũ) | `escapeValue` thoát `\ ; ,` và xuống dòng mọi trường, gập dòng không cắt UTF-8 | `test_core_vcard.py` (gồm test tính chất Hypothesis 300 mẫu) |
| Giả mạo tên bằng ký tự vô hình / đảo chiều chữ (Trojan Source) | `sanitizeField`: NFC, bỏ C0/C1, bỏ U+200B..U+202E, U+2066..U+2069... | `test_core_input.py` |
| Tệp độc làm cạn RAM / treo | Trần kích thước, số dòng, số cột, độ dài ô, độ dài từng trường | `test_tu_choi_*` |
| Tệp nhị phân / `.xlsx` đổi đuôi | Phát hiện byte NUL, báo rõ | `test_tu_choi_file_nhi_phan` |
| Mất dữ liệu lặng lẽ do bảng mã | Không còn `errors='ignore'`; báo bảng mã đã dùng | `test_nhan_bang_ma` |
| Chèn công thức khi mở báo cáo bằng Excel (CSV injection) | `csvSafe` thêm `'` trước `= + - @` (kể cả dạng full-width) | `test_xuat_bao_cao_vo_hieu_cong_thuc` |
| Dữ liệu cá nhân còn trên đĩa | Chỉ giữ trong RAM; xóa `contacts_data.db` bản cũ để lại khi khởi động | `test_xoa_csdl_tam_cua_ban_cu` |
| Ghi hỏng / ghi đè tệp nguồn | Ghi nguyên tử; chặn đích trùng tệp CSV nguồn; hộp thoại hỏi trước khi ghi đè | `test_loi_giua_chung_*`, `test_khong_ghi_de_tep_nguon` |
| settings.json bị sửa tay / hỏng | Chỉ nhận khóa biết trước, kiểm từng giá trị, trần 64 KB | `test_gia_tri_hong_*` |
| Mở URL lạ | Chỉ mở 2 URL cố định trong `app_info.py` (`openTrustedUrl`), hỏi trước khi mở, mặc định Huỷ | `test_mo_trinh_duyet_phai_qua_xac_nhan` |
| Dữ liệu CSV hiển thị như HTML | Nhãn hiển thị dữ liệu đặt `PlainText`; bảng dùng model, không render HTML | - |
| Chuỗi cung ứng | Khóa hash, `--require-hashes`, pip-audit, SBOM CycloneDX, action ghim SHA (PR CI) | CI |
| Đa luồng Qt | Thread nền chỉ phát Signal; kết quả tác vụ cũ bị bỏ nhờ `generation` | `test_ui.py` |

## 3. Rủi ro còn lại

1. Mã độc chạy cùng tài khoản Windows đọc được mọi thứ người dùng đọc được, kể cả tệp CSV nguồn và tệp đã xuất. Ứng dụng không chống được
   trường hợp này.
2. Bộ cài chưa có chứng thư Authenticode nên SmartScreen có thể cảnh báo. Người dùng đối chiếu SHA-256 trước khi chạy.

## 4. Lý do các cảnh báo của OpenSSF Scorecard còn mở

| Cảnh báo | Lý do còn mở | Khi nào xem lại |
| --- | --- | --- |
| Code-Review, Branch-Protection | Dự án do một chủ sở hữu vận hành. `main` có ruleset, CI bắt buộc xanh. Không phải rủi ro chấp nhận vĩnh viễn, nên không đóng | Khi bộ quy ước đổi mức duyệt |
| Fuzzing | Bộ đọc CSV và ghi vCard có test tính chất Hypothesis trong CI, nhưng Scorecard không tính loại này | Khi làm mục GH1 trong `logs/STATE.md` (atheris) |
| Vulnerabilities | Có phụ thuộc mà thượng nguồn chưa phát hành bản vá. Dependabot và `pip-audit` theo dõi | Khi có bản vá: nâng ngay |
