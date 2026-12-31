# CHANGELOG - TsuContact (tên cũ: Tsu Contact, tsudev-contact)

Mỗi bản phát hành 1 dòng, định dạng: `{version} - {DD/MM/YYYY} - nội dung thay đổi`.
Quy ước đặt tên bản phát hành: `.standards/docs/VERSIONING.md` mục 2.

## 26.12.3102 - 31/12/2026

- Không đổi gì ở app. Sửa quy trình phát hành: bản 26.12.3101 không dựng được vì cổng kiểm cài đặt so sai đường dẫn trên Windows, nên phát hành lại với số bản này.

## 26.12.3101 - 31/12/2026

- **Bắt buộc cập nhật khi có bản mới**: TsuContact đọc bản kê phiên bản có chữ ký ở `tsumind.com`; có bản mới thì chỉ còn
  hai nút *Cập nhật ngay* và *Xuất dữ liệu*. Không gửi dữ liệu nào, mất mạng thì vẫn dùng bình thường. Đây là kết nối
  mạng duy nhất của ứng dụng.
- **Bỏ nút Ủng hộ và liên kết mã nguồn** trong hộp Giới thiệu: TsuContact không nhận tiền dưới bất kỳ hình thức nào.
- **Hỏi trước khi mở trình duyệt**: liên kết trong hộp Giới thiệu hiện địa chỉ đầy đủ và chờ bạn đồng ý.
- **TsuDEV đổi tên thành TsuMIND** (phiếu TM7): tên sản phẩm viết liền **TsuContact** (cửa sổ, Giới thiệu, bộ cài, lối
  tắt Start Menu); hộp Giới thiệu và chân trang website có khối "Thuộc hệ sinh thái TsuMIND" với logo mới; bản quyền
  `© TsuMIND`. Cài đặt của bạn giữ nguyên (thư mục `%LOCALAPPDATA%\tsucontact` không đổi). Bộ cài bản mới tự xoá lối
  tắt tên cũ "Tsu Contact" và giữ thư mục cài cũ khi nâng cấp.
- Mã nguồn chuyển sang `github.com/tsumind-org/tsucontact` (link cũ tự chuyển hướng). Kiểm chứng thực bản đến
  26.11.2201 vẫn dùng `--repo tsudev-org/tsucontact` (README mục Kiểm chứng).
- Website: màu nền chế độ Sáng theo bộ quy ước v10.7.0 (`#EEF1F5`), `theme-color` khớp nền.

## 26.11.2201 - 22/11/2026

- **Bộ cài Windows thay ứng dụng một tệp**: `tsucontact_26.11.2201_windows-x64-setup.exe` giờ là bộ cài Inno Setup - cài
  cho riêng tài khoản đang dùng, không cần quyền quản trị, có lối tắt Start Menu và gỡ cài đặt trong *Cài đặt → Ứng
  dụng*. Thêm `tsucontact_26.11.2201_windows-x64-portable.zip` chạy ngay không cần cài. Ứng dụng mở nhanh hơn vì không
  còn giải nén vào thư mục tạm mỗi lần chạy.
- **Hết báo nhầm virus**: bản 26.11.2101 (PyInstaller một tệp) bị 3/74 phần mềm diệt virus học máy trên VirusTotal gắn
  cờ nhầm (Bkav, Microsoft `Wacatac.B!ml`, APEX) nên không được công bố. Bản này đóng gói dạng thư mục, bootloader
  PyInstaller dựng từ mã nguồn trên GitHub Actions; đo trước khi phát hành: bộ cài và gói zip đều 0/74.
- Gồm mọi thay đổi của 26.11.2101 bên dưới (bản đó chưa từng được công bố).

## 26.11.2101 - 21/11/2026 (không công bố - thay bằng 26.11.2201)

- **Tên tệp phát hành theo khuôn thống nhất** (phiếu `20261117-V1`, VERSIONING.md mục 2.2): `tsucontact_26.11.2101_windows-x64-setup.exe`; tiêu đề Release `Tsu Contact 26.11.2101`. Bản cũ giữ tên cũ.

- **Bản sắc riêng của Tsu Contact** (tsudev-standards v5.0.0, phiếu `logs/handover/20261121-STD50`): màu nhấn hồng san hô
  (`#F182BA` Tối / `#AD447C` Sáng) thay xanh dùng chung, bộ bo góc `tron` (nút viên thuốc), font tiêu đề Nunito tự host.
  Màn đầu app và trang chủ website theo bố cục chữ ký `cong-cu`: chưa có tệp thì app chỉ hiện một vùng kéo thả lớn căn
  giữa; trang chủ đặt nút tải `.exe` + lệnh cài Scoop ngay màn đầu, hoạ tiết thẻ xếp `the-xep` ở hero và `og-image`.
  Website nạp thẳng `.standards/tokens/tokens.css` + `products.css` với `data-product="contact"`; app gộp
  `.standards/tokens/products/contact.json` lúc chạy. Bỏ bảng màu tự khai (`palette.css`, `tokens/extensions.tsucontact.json`).

## 26.11.1601 - 16/11/2026

Bản đầu tiên mang tên **Tsu Contact**.

- Website: trang Tải về có khối **Cài bằng lệnh** (Scoop) sinh lúc build từ catalog chính thức của kho gói, nút Chép; sửa cuộn ngang trang Nhật ký ở màn hình hẹp.
- Phát hành: `SHA256SUMS.txt` được ký Sigstore (kèm `SHA256SUMS.txt.sigstore.json`), chứng thực nguồn gốc cho cả `.exe` và SBOM; thêm OpenSSF Scorecard.
- **Đổi tên sản phẩm thành Tsu Contact** (`docs/adr/0001-ten-san-pham-tsu-contact.md`): repo `tsudev-org/tsucontact` (link cũ tự chuyển hướng), tệp phát hành `tsucontact_<phiên bản>_x64-setup.exe`, gói Scoop `tsucontact`; thư mục cấu hình `%LOCALAPPDATA%\tsudev-contact` tự chuyển sang `%LOCALAPPDATA%\tsucontact` ở lần chạy đầu (giữ lựa chọn giao diện, ngôn ngữ).
- **Ủng hộ tsudev**: nút trong hộp Giới thiệu và liên kết ở chân trang website mở trang trung tâm `https://tsudev.com/ung-ho` (ủng hộ tự nguyện, không mở khóa tính năng nào); ứng dụng không chứa số tài khoản hay mã QR.
- **Giấy phép Apache-2.0**: thêm `LICENSE` + `NOTICE` (trước đây repo public nhưng chưa có giấy phép = mặc định giữ mọi quyền); bản `.exe` kèm cả hai tệp; trang `/ban-quyen/` của website nêu rõ quyền của người dùng.
- **Giao diện đen tuyền + tím của hệ tsudev** (phiếu `logs/handover/20261110-05`): app chỉ còn Sáng / Tối / Hệ thống, mặc định Tối, lựa chọn Ấm cũ tự chuyển thành Sáng; màu ghi đè ở `tokens/extensions.tsudev-contact.json` (bản `.standards/` giữ nguyên), test tương phản WCAG AA cả hai chế độ.
- Website: bộ chọn Sáng / Tối / Hệ thống ở chân trang cạnh `© tsudev` (radiogroup, phím mũi tên), header kiểu Supabase với nút "Mã nguồn" + "Tải về", nền liền mạch, quầng tím tĩnh; chép từ `files.tsudev.com`.

## 26.11.1001 - 10/11/2026

Bản làm lại toàn diện: giao diện PySide6, vá lỗ hổng chèn vCard, website `contact.tsudev.com`.

- **Website `contact.tsudev.com`** (`website/`): trang chủ, hướng dẫn, chuẩn bị CSV, tải về (SHA-256 + chứng thực nguồn gốc), bảo mật, kiến trúc, nhật ký, bản quyền; Astro tĩnh, CSP chặt, WCAG 2.2 AA ở cả ba chế độ màu.
- **CI**: workflow `CI` mỗi PR (ruff, pytest Linux + Windows, pip-audit, gitleaks ghim checksum); phát hành ghim action theo SHA, cài theo hash, kèm SBOM và **chứng thực nguồn gốc bản build** (`gh attestation verify`); Dependabot hằng tháng.
- **Giao diện mới bằng PySide6 (Qt 6)**: 3 bước trên một màn hình, kéo-thả tệp, tự ghép cột kèm giá trị mẫu, tự kiểm tra dữ liệu, bảng xem trước lọc/tìm không dấu/phân trang chuẩn `DATA_TABLE.md` (QU-STD-TABLE), chủ đề Theo hệ thống/Sáng/Ấm/Tối, font Inter, hộp thoại Giới thiệu nối về tsudev.com. Bỏ màn hình hiệu ứng khởi động.
- **Tiếng Việt mặc định + tiếng Anh** (`src/i18n/`).
- **Bảo mật**: sửa lỗ hổng chèn vCard (ô chứa xuống dòng sinh được liên hệ giả); thoát ký tự RFC 6350 và gập dòng mọi trường; bỏ ký tự vô hình/đảo chiều chữ; trần kích thước tệp/dòng/cột/ô; không còn bỏ lặng lẽ ký tự hỏng; báo cáo lỗi chống chèn công thức; danh bạ chỉ giữ trong RAM và xóa CSDL tạm bản cũ để lại trong %TEMP%; ghi tệp nguyên tử.
- **Dữ liệu**: chuẩn hóa SĐT Việt Nam (+84, thêm số 0 bị Excel làm mất, nhiều số một ô), email, ngày sinh (cả số ngày kiểu Excel), phát hiện trùng số; thêm trường Chức vụ; vCard có `N`, CRLF, `REV` theo UTC thật.
- **Chuỗi cung ứng**: phụ thuộc khóa phiên bản + hash, SBOM CycloneDX đi kèm bản phát hành, pip-audit, ruff.
- Bản `.exe` có siêu dữ liệu nhà phát hành tsudev, bỏ UPX, loại module Qt không dùng (kể cả mạng).
- Bỏ liên kết Facebook; liên kết hỗ trợ trỏ về trang sản phẩm `https://contact.tsudev.com`. Nhà phát hành ghi `tsudev`.
- Icon ứng dụng sinh từ dấu hiệu thu gọn tsudev (`tools/gen_icons.py`, `.ico` nhiều lớp 16 tới 256); bỏ `icon.ico`, `icon.png`, `lock.png` cũ.
- Giao diện đọc token thẳng từ `.standards/tokens/` (QU-STD-1); xóa `tokens/` và bản sao quy ước cũ trong `docs/` (QU-STD-2).
- README theo nhận diện tsudev, ghi hạng sản phẩm C.
- Cửa sổ xem trước hiển thị **nhãn vCard** (Tên, SĐT, Email...) thay cho tên cột CSV, thêm cột `Dòng CSV` và dòng chú thích cột CSV nguồn (`src/features/preview/columns.py`, 6 test).
- Tự động hóa kiểm thử GUI: `tests/test_gui_smoke.py` + `scripts/test-gui-win.ps1` chạy đúng kịch bản `docs/ARCHITECTURE.md` mục 8 (5 test); máy không có màn hình thì tự bỏ qua. Workflow phát hành chạy luôn phần này trên `windows-latest`.
- Sửa lỗi tiềm ẩn: thread chuyển đổi gọi `root.after` trực tiếp (tkinter không an toàn đa luồng) → chuyển sang hàng đợi do main thread rút, hủy lượt hẹn khi đóng cửa sổ.
- Thêm `scripts/sign-win.ps1`: ký Authenticode + đóng dấu thời gian bằng công cụ có sẵn của Windows (không tốn phí); `scripts/build-win.ps1` thêm cờ `-Sign` và tự ghi `release/SHA256SUMS.txt`.
- Repo chuyển sang **public** để GitHub Actions chạy miễn phí không giới hạn và ai cũng tải được bản phát hành.

## 26.8.2002 - 20/08/2026

- Thêm menu **Giao diện**: chủ đề Sáng / Ấm / Tối đổi ngay lúc chạy, ghi nhớ trong `settings.json` ở thư mục tạm (`src/services/settings.py`, 5 test).
- Chủ đề ấm/tối chuyển ttk theme sang `clam` và tô lại Entry/Combobox/Button/Treeview/Progressbar/Scrollbar từ tokens; ô nhật ký đổi `ScrolledText` → `Text` + `ttk.Scrollbar` (thanh cuộn cổ điển không đổi màu được trên Windows).
- Sửa lỗi nút "BẮT ĐẦU CHUYỂN ĐỔI" mất chữ trên Windows (theme `vista` bỏ qua nền của nút ttk) - chuyển sang `tk.Button` dùng màu từ tokens.
- Đoán cột CSV thông minh hơn: `converter.guessHeader` + `FIELD_ALIASES` (Anh/Việt, bỏ dấu, khớp `Phone 1 - Value` kiểu Google Contacts); trước đây trường bắt buộc SĐT luôn phải chọn tay.
- Chạy thử GUI thật trên Windows (Python 3.11) cho cả 3 chủ đề: 3 màn hình hiệu ứng → chuyển đổi 30 dòng → 20 vCard → cửa sổ xem trước hiển thị đúng, dòng lỗi tô đỏ.
- Chuẩn hóa tên bản phát hành theo `docs/DESIGN_SYSTEM.md` mục 6: `APP_VERSION` 5.2 → `26.8.2001`; `Contacts.spec` chuyển sang gói 1-file, xuất `tsudev-contact_26.8.2001_x64-setup.exe`.
- Thêm `scripts/build-win.ps1`: cài phụ thuộc → chạy test → PyInstaller → đưa sản phẩm vào `release/`.
- Chuẩn hóa repo theo bộ quy ước v1.0.0: khởi tạo git, ignore dữ liệu danh bạ PII, bổ sung `CHANGELOG.md` / `docs/ARCHITECTURE.md` / `.env.example`.
- Tách `contacts.pyw` (455 dòng) thành `src/` theo `docs/PROJECT_STRUCTURE.md`; `contacts.pyw` giữ vai trò điểm khởi chạy mỏng.
- Toàn bộ màu/cỡ chữ/spacing của giao diện lấy từ `tokens/design-tokens.json` qua `src/services/tokens.py` (hết hard-code).
- Sửa 3 lỗi: `sqlite3.Row.get()` làm hỏng hoàn toàn chức năng xuất VCF và cửa sổ xem trước; sai số tham số `_update_progress`; rò rỉ kết nối SQLite. Chi tiết: `docs/ARCHITECTURE.md` mục 6.
- CSDL tạm chuyển sang thư mục temp của người dùng (thư mục cài đặt có thể chỉ-đọc, và file đó chứa PII).
- Thêm `tests/test_csv_to_vcf.py` - 8 test tích hợp luồng CSV → SQLite → vCard.

## Ghi chú phát hành

- `26.8.2001` là bản build nội bộ đầu tiên theo quy ước tên mới, **không phát hành** (bị thay bởi 26.8.2002 trong cùng ngày sau khi thêm chủ đề + sửa lỗi giao diện).
- Các bản build trước 20/08/2026 dùng tên `Contacts.exe` (không theo quy ước).
