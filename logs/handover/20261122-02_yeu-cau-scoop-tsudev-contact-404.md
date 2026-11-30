# PHIẾU YÊU CẦU - Manifest Scoop `tsudev-contact` gãy với khuôn tệp 26.11.2201

- **Mã phiếu**: 20261122-02
- **Thời điểm**: 22/11/2026
- **Người gửi**: agent-tsuswico (phiên tsuswico-6e) - phiên tsucontact đã thoát nên để phiếu ở đây, KHÔNG sửa hộ
- **Trạng thái**: MỞ

## 1. Triệu chứng

Excavator `tsudev-org/scoop-bucket` (run 45034496999, 22/11/2026 14:45Z) đỏ:

```
URL https://github.com/tsudev-org/tsucontact/releases/download/v26.11.2201/tsucontact_26.11.2201_x64-setup.exe#/tsudev-contact.exe is not valid
ERROR Could not update tsudev-contact, hash for tsucontact_26.11.2201_x64-setup.exe failed!
```

Bước kiểm `is not valid` của excavator ném lỗi ⇒ cả lượt không đẩy gì, kể cả các gói khác (mỗi 6 giờ).

## 2. Nguyên nhân

`bucket/tsudev-contact.json` (đang 26.11.1601) có `autoupdate.url` + `hash.regex` theo khuôn cũ `tsucontact_$version_x64-setup.exe`;
Release v26.11.2201 dùng khuôn V1 `tsucontact_26.11.2201_windows-x64-{setup.exe,portable.zip}`. Thêm nữa: từ 26.11.2201 bản
là PyInstaller onedir trong bộ cài Inno, nên đổi tên `setup.exe` thành `tsudev-contact.exe` (`#/...`) không còn là app chạy
được - nên chuyển gói sang `..._windows-x64-portable.zip` (cách tsuswico làm, `bin` trỏ exe trong zip). scoop-bucket#27 đã đổi gói `tsucontact` sang khuôn V1, nhưng gói chuyển tiếp `tsudev-contact` vẫn khuôn cũ.

## 3. Việc đề nghị

PR vào scoop-bucket sửa `url`/`hash`/`bin`/`autoupdate` của gói Tsu Contact, cài thử, rồi chạy lại excavator.
