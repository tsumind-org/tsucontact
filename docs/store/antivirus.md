# Hồ sơ báo nhầm antivirus - Tsu Contact

Theo `.standards/docs/DISTRIBUTION_TRUST.md` mục 3-3.1. Agent soạn; chủ dự án (👤) nộp ở cổng cần tài khoản/email.

## Nhật ký theo tệp (gộp từ `logs/store/antivirus.md` ngày 31/12/2026)

| Tệp | SHA-256 | Engine | Ngày phát hiện | Ngày nộp | Mã hồ sơ | Ngày gỡ |
| --- | --- | --- | --- | --- | --- | --- |
| `tsucontact_26.12.3102_windows-x64-setup.exe` | `914d46fac2fac5c4f32dcf66882fa3a4e0411f588497e2d072b977b2f7bb64e7` | Arctic Wolf (Cylance) `Unsafe`, Microsoft `Trojan:Win32/Wacatac.B!ml` | 31/12/2026 | Arctic Wolf, Microsoft: 01/01/2027 | Arctic Wolf: Resend `01a2cfec-5b6d-750c-981c-1811beeec751`; Microsoft: `084c376b-0e2c-403f-9d1c-f05379a23f4a` | |
| `tsucontact_26.11.2101_windows-x64-setup.exe` | `528e524195de8169f9511622cd43ecf38faee953bf0d40273fa27483c62a6125` | Bkav `W32.Malware.7FCDDA8B` | 21/11/2026 | không nộp - bản bỏ, thay bằng 26.11.2201 | | |
| `tsucontact_26.11.2101_windows-x64-setup.exe` | `528e524195de8169f9511622cd43ecf38faee953bf0d40273fa27483c62a6125` | APEX `Malicious` | 21/11/2026 | không nộp - bản bỏ | | |
| `tsucontact_26.11.2101_windows-x64-setup.exe` | `528e524195de8169f9511622cd43ecf38faee953bf0d40273fa27483c62a6125` | Microsoft `Trojan:Win32/Wacatac.B!ml` | 22/11/2026 | không nộp - bản bỏ | | |
| `tsucontact_26.11.2201_windows-x64-setup.exe` | `60bb7d1d6c5033361917df9619c45e6d09d4204f5fa0e55f968bcc6bea791823` | - (0/74) | 22/11/2026 | | | |
| `tsucontact_26.11.2201_windows-x64-portable.zip` | `be44286a4e4e2f70d9ee86beee5dd098e7cd311c9c311a00e7f72e7c5798678d` | - (0/74) | 22/11/2026 | | | |

## Bản 26.12.3102 (31/12/2026) - bộ cài bị 2 hãng gắn cờ, Release giữ NHÁP

| Trường | Giá trị |
| --- | --- |
| Tệp | `tsucontact_26.12.3102_windows-x64-setup.exe` (Inno Setup theo người dùng, chưa ký) |
| SHA-256 | `914d46fac2fac5c4f32dcf66882fa3a4e0411f588497e2d072b977b2f7bb64e7` |
| VirusTotal | https://www.virustotal.com/gui/file/914d46fac2fac5c4f32dcf66882fa3a4e0411f588497e2d072b977b2f7bb64e7 - **2/70**: Arctic Wolf (Cylance) `Unsafe`, Microsoft `Trojan:Win32/Wacatac.B!ml` |
| Gói zip portable | 0/74, sạch |
| Mã nguồn | thẻ `v26.12.3102`, commit `a495959`; chứng thực: `gh attestation verify <tệp> -R tsumind-org/tsucontact` |
| Phát hiện | 31/12/2026, job `virustotal` đỏ; Release `v26.12.3102` giữ nháp |

Cờ đều là học máy (`!ml`), cùng dạng đã gặp ở 26.11.2101/2201 (xem bảng dưới). Cách nộp:

- **Arctic Wolf (Cylance):** ĐÃ GỬI 13:25 01/01/2027 từ `security@tsumind.com`, máy chủ hãng đã nhận. Kênh: email `virustotal@arcticwolf.com`, gửi SHA-256, link VirusTotal, mã nguồn, mô tả "open-source offline CSV-to-vCard tool; only network use is a signed version-manifest check at tsumind.com; no user data sent; portable zip of the same release is 0/74".
- **Microsoft:** ĐÃ NỘP chiều 01/01/2027 qua biểu mẫu "Software developer", mã hồ sơ `084c376b-0e2c-403f-9d1c-f05379a23f4a`. Xem kết quả: https://www.microsoft.com/en-us/wdsi/submission/084c376b-0e2c-403f-9d1c-f05379a23f4a (cần đăng nhập tài khoản đã nộp). Phần mô tả ghi nhầm bộ cài là NSIS, đúng là Inno Setup.
- Hạn nội bộ 48 giờ (tới 02/01/2027). Đã nộp đủ hai hãng trong hạn. Đo lại từ 04/01 đến 08/01/2027. Nếu dựng lại ra tệp sạch thì công bố bản dựng lại, vẫn ghi sổ.

## Bản 26.11.2201 (22/11/2026) - SẠCH, đã công bố

Bộ cài `tsucontact_26.11.2201_windows-x64-setup.exe` **0/74**
([báo cáo](https://www.virustotal.com/gui/file/60bb7d1d6c5033361917df9619c45e6d09d4204f5fa0e55f968bcc6bea791823)),
gói `tsucontact_26.11.2201_windows-x64-portable.zip` **0/74**
([báo cáo](https://www.virustotal.com/gui/file/be44286a4e4e2f70d9ee86beee5dd098e7cd311c9c311a00e7f72e7c5798678d)).
Thay đổi: PyInstaller dạng thư mục (onedir) + bootloader dựng từ nguồn trên runner + bộ cài Inno Setup lzma2/max không
solid (PR #44). Không cần nộp báo nhầm.

### Số đo các cách đóng gói (CI 22/11/2026, lượt quét đầu của tệp mới)

| Cách đóng gói | VirusTotal |
| --- | --- |
| onefile, bootloader dựng sẵn (bản 26.11.2101) | 2/71 ngày 21/11, **3/74** ngày 22/11 (thêm Microsoft `Trojan:Win32/Wacatac.B!ml`) |
| onefile, bootloader tự dựng | 2/74 (Bkav, APEX) - đổi bootloader thôi KHÔNG đủ |
| onedir + Inno lzma2 solid, bootloader dựng sẵn | 2/74 (DeepInstinct, Cylance) |
| onedir + Inno lzma2 solid, bootloader tự dựng | 1/74 (Cylance) |
| onedir + Inno zip / lzma solid | 1/74 (Cylance / DeepInstinct) |
| onedir + Inno lzma2/max KHÔNG solid, bootloader tự dựng | 0/74 lượt thử; bản dựng thử trên nhánh 1/74 (DeepInstinct); bản tag 0/74 |
| zip portable (onedir) | 0/74 cả 3 lần |

Cờ học máy của DeepInstinct/Cylance với bộ cài Inno lúc có lúc không giữa các lần dựng cùng cấu hình: nếu một bản
sau bị gắn cờ, chạy lại job dựng (tệp mới) trước khi nộp báo nhầm; gói zip luôn sạch là phương án dự phòng cho Scoop.

## Bản 26.11.2101 (phát hiện 21/11/2026) - KHÔNG CÔNG BỐ, thay bằng 26.11.2201

Release `v26.11.2101` giữ nháp vĩnh viễn (không còn cần nộp Bkav/APEX/Microsoft vì tệp không được phát hành).

| Trường | Giá trị |
| --- | --- |
| Sản phẩm | Tsu Contact 26.11.2101 (TsuDEV) - chuyển danh bạ CSV sang vCard, chạy ngoại tuyến |
| Tệp | `tsucontact_26.11.2101_windows-x64-setup.exe` (PyInstaller một tệp, Python 3.11 + PySide6) |
| SHA-256 | `528e524195de8169f9511622cd43ecf38faee953bf0d40273fa27483c62a6125` |
| VirusTotal | https://www.virustotal.com/gui/file/528e524195de8169f9511622cd43ecf38faee953bf0d40273fa27483c62a6125 - **2/71**: Bkav Pro `W32.Malware.7FCDDA8B`, APEX `Malicious`; 69 engine sạch (gồm Microsoft, Kaspersky, ESET, Bitdefender, Avast) |
| Mã nguồn | https://github.com/tsudev-org/tsucontact - thẻ `v26.11.2101`, commit `8b6c8b2f8e9eea03e92c446e91cbbae0ee48e91b` |
| Build | GitHub Actions `build-release-win.yml`, run 44925260875 - chứng thực nguồn gốc SLSA: `gh attestation verify tsucontact_26.11.2101_windows-x64-setup.exe --repo tsudev-org/tsucontact` |
| SBOM | `tsucontact_26.11.2101_windows-x64-setup.cdx.json` (CycloneDX, đính cùng Release) |
| Hành vi | Không kết nối mạng (QtNetwork bị loại khỏi gói), không ghi registry, không tự khởi động, không tải mã. Chỉ đọc tệp CSV người dùng chọn và ghi tệp .vcf/.csv vào nơi người dùng chọn; cài đặt giao diện ở `%LOCALAPPDATA%\tsucontact\settings.json` |
| Chính sách | Quyền riêng tư: https://tsumind.com/privacy - Bảo mật: https://github.com/tsumind-org/tsucontact/blob/main/SECURITY.md - Kiến trúc: https://contact.tsumind.com/security/architecture/ |
| Chữ ký Authenticode | Chưa có (chưa có chứng chỉ; SignPath Foundation là hướng miễn phí) |

### Nơi nộp (chỉ hãng ĐANG gắn cờ)

1. **Bkav** - kênh báo nhầm trên trang chính thức bkav.com.vn (tra địa chỉ hiện hành lúc nộp, agent chưa xác minh): đính tệp `.exe` (nén zip, mật khẩu
   `infected`), dán bảng trên. Tiêu đề gợi ý: `False positive: W32.Malware.7FCDDA8B - Tsu Contact 26.11.2101`.
2. **APEX** (engine học máy trên VirusTotal) - qua nút đề nghị phân tích lại trên VirusTotal (Reanalyze)
   sau 24-48 giờ; nếu cờ còn, liên hệ nhà cung cấp theo trang engine trên VirusTotal.
3. Sau khi gỡ: chạy lại job `virustotal` (Actions → Build & Release → Re-run failed jobs) - xanh thì Release tự giữ
   nguyên ghi chú, bỏ nháp bằng tay: `gh release edit v26.11.2101 --draft=false -R tsumind-org/tsucontact`.

### Phòng lâu dài

ĐÃ LÀM ở 26.11.2201 (xem trên). Còn lại: ký Authenticode miễn phí qua SignPath Foundation.


PyInstaller `--onefile` là mẫu hay bị engine học máy gắn cờ (chuẩn khuyến nghị tránh). Hướng: dựng bootloader
PyInstaller từ nguồn trên runner (`PYINSTALLER_COMPILE_BOOTLOADER=1`, sdist có hash trong `requirements-dev.txt`) hoặc
chuyển `--onedir` + bộ cài; sau đó xin ký Authenticode miễn phí qua SignPath Foundation (đủ điều kiện: Apache-2.0).
