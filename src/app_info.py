# -*- coding: utf-8 -*-
"""Thông tin định danh ứng dụng - khai báo một nơi duy nhất."""

# Tên sản phẩm TsuContact (ADR-0001; viết liền theo NAMING_CONVENTION.md mục 3.4, phiếu TM7 30/11/2026).
APP_NAME = "TsuContact"
APP_SLUG = "tsucontact"
# Quy ước: docs/DESIGN_SYSTEM.md mục 6 - {YY}.{M}.{DD}{NN}
# (26.8.2002 = bản phát hành thứ 02 ngày 20/08/2026). Bản trước quy ước: "5.2".
APP_VERSION = "26.11.2201"
APP_OS = "windows"
APP_ARCH = "x64"
# Nhận diện hệ sinh thái: .standards/docs/ECOSYSTEM_IDENTITY.md mục 2.3 + 4.4.
APP_AUTHOR = "TsuMIND"
# PUBLISHER là ĐỊNH DANH máy đọc (QSettings organizationName, AppUserModelID): chữ thường. App không lưu gì theo
# PUBLISHER (cài đặt ở %LOCALAPPDATA%\tsucontact, theo APP_SLUG) nên đổi tên không mất cài đặt (TM7 B8).
PUBLISHER = "tsumind"
PUBLISHER_DISPLAY = "TsuMIND"

# Tên miền (TM7 B9): MỘT chỗ cấu hình cho app + bộ cài. Đổi sang "tsumind.com" khi `curl -sI https://contact.tsumind.com`
# trả 200 (30/11/2026: tên miền mới chưa phân giải).
DOMAIN_ROOT = "tsudev.com"  # TMNC-EXCEPTION: tên miền cũ tới khi *.tsumind.com phục vụ (TM7 B9)
ECOSYSTEM_URL = f"https://{DOMAIN_ROOT}"
# Trang sản phẩm - thay cho liên kết Facebook cũ (chủ project không còn dùng, 10/11/2026).
SUPPORT_URL = f"https://contact.{DOMAIN_ROOT}"
REPO_URL = "https://github.com/tsumind-org/tsucontact"
# Ủng hộ tự nguyện: app chỉ mở trang trung tâm, không nhúng số tài khoản/QR
# (phiếu 20261112-01 + quyết định 20261112-02 mục 2).
DONATE_URL = f"{ECOSYSTEM_URL}/ung-ho"
COPYRIGHT = "Copyright (c) 2026 TsuMIND"

# Tên file phát hành (không phần mở rộng) - dùng cho PyInstaller và scripts/build-win.ps1.
# Khuôn V1 (VERSIONING.md mục 2.2, từ 26.11.2101): {tên-gói}_{phiên bản}_{os}-{arch}-{loại};
# bản <= 26.11.1601 là `_x64-setup`.
RELEASE_BASENAME = f"{APP_SLUG}_{APP_VERSION}_{APP_OS}-{APP_ARCH}-setup"
# Từ 26.11.2201: `-setup.exe` là BỘ CÀI Inno Setup (trước là PyInstaller một tệp); kèm gói zip chạy ngay không cần cài
# (Scoop, winget dùng gói này).
PORTABLE_BASENAME = f"{APP_SLUG}_{APP_VERSION}_{APP_OS}-{APP_ARCH}-portable"
