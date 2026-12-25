# PLAN - tsucontact (TsuContact)

Kế hoạch theo Phase (`.standards/docs/AGENT_PROTOCOL.md` mục 4.1-4.3). Nguồn sự thật cho phiên sau; hàng đợi việc nhỏ
ở `logs/STATE.md`.

## Phase TM7 - Đổi tên TsuDEV → TsuMIND (phiếu `logs/handover/20261130-TM7_doi-ten-tsudev-tsumind.md`)

- [x] B0 Bộ quy ước v10.7.0 (`tsumind-org/tsumind-standards`) - PR #49
- [x] B11 URL GitHub `tsudev-org` → `tsumind-org` (9 dòng gãy + 74 dòng khác) - PR #49
- [x] B1 Kiểm kê, B2 `allowlist-legacy.txt`
- [x] B3 Văn bản hiển thị: TsuContact, TsuMIND, khối "Thuộc hệ sinh thái TsuMIND" (web + Giới thiệu), `© TsuMIND`
- [x] B4 Định danh code: bình luận/khoá `tsudev-standards` → `tsumind-standards`; khoá giao diện web `tsudev-theme`
      GIỮ (hợp đồng chung `ECOSYSTEM_IDENTITY.md` mục 3, đổi ở bộ quy ước trước)
- [x] B5 Logo TsuMIND (`horizontal/tsumind-logo-horizontal{,-light}-240w`) thay logo tsudev ở chân trang web + app
- [x] B6 Không có `/home/devtsuitstmy` (đo 30/11/2026: 0 dòng)
- [x] B7 CI: bước `NAMING_LEGACY=full NAMING_STRICT=1 .standards/scripts/check-naming.sh` trong `standards.yml`
- [x] B8 Định danh app: `PUBLISHER` `tsudev` → `tsumind` (QSettings org + AppUserModelID; app không lưu gì theo
      PUBLISHER nên không cần bước chuyển), thư mục cài/lối tắt `TsuContact` (+ xoá lối tắt cũ, giữ thư mục cài cũ),
      Inno AppId KHÔNG đổi, chưa có khoá ký nào đổi
- [x] B9 (phần làm ngay) Tên miền gom một chỗ: app `src/app_info.py` `DOMAIN_ROOT`; bộ cài nhận từ `app_info` qua
      `scripts/build-win.ps1`; website `website/ten-mien.mjs`
- [ ] B13 Báo về phiên điều phối (mục 7 phiếu)

Tiêu chí nghiệm thu: mục 6 của phiếu.

## Phase TM7b - Phần chờ của TM7 (làm ngay khi điều kiện đạt, không chờ phiếu mới)

> Kiểm 30/11/2026 tối: `contact.tsumind.com` chưa phân giải; winget #486443 OPEN (Validation-Completed, chờ moderator).

- [x] **B9 bật tên miền mới** (đã triển khai 25/12/2026, trang trả 200: chính route này tạo bản ghi DNS và chứng chỉ, không có gì khác để chờ). Việc: `DOMAIN_ROOT = "tsumind.com"` (`src/app_info.py`), mặc định `website/ten-mien.mjs`, thêm
      route `contact.tsumind.com` vào `website/wrangler.jsonc` (GIỮ route cũ tới TM11), sửa `public/robots.txt`,
      `public/.well-known/security.txt`, `assets/brand/brand.json` `domain` (chạy `brand-assets.mjs`), liên kết trong
      README/README.en/CODE_SIGNING_POLICY/ADR-0002/best-practices/`tools/signpath/don.json`/`packaging/package.json`;
      bỏ mục 4 của `allowlist-legacy.txt`; deploy website.
- [ ] **B10 updater + gói** - mở khoá khi kênh `*.tsumind.com` phục vụ được. App không có updater (ngoại tuyến 100%).
      Gói: manifest winget `tsumind.TsuContact` đã soạn (17/12/2026, DP-0006); chủ dự án duyệt G8 ngày 25/12/2026, đã nộp
      winget-pkgs #517278 và đóng #486443; chờ kiểm định, người duyệt của Microsoft. Scoop `tsucontact` (đã đúng tên).
      [OWNER] không cần tạo listing cửa hàng (chưa có app trên cửa hàng).
- [ ] **Email `@tsumind.com`** - mở khoá khi TM10 báo xong (repo hiện không ghi email nào).
- [ ] **Scoop bucket alias `tsudev`** - đổi khi `.standards/docs/PACKAGING.md` đổi lệnh mẫu (mục 6 allowlist).
- [ ] **Khoá giao diện web `tsudev-theme`** - đổi khi `ECOSYSTEM_IDENTITY.md` mục 3 đổi khoá (đọc khoá cũ nếu mới trống).
- [ ] **Bản phát hành kế** (sau TM7): bản đầu tiên ký chứng thực dưới `tsumind-org`; kiểm `gh attestation verify --repo
      tsumind-org/tsucontact` trên tệp thật.

## Phase CN1 - Cổng bắt buộc cập nhật (APP_INTEGRITY 2, 6, 8.1; HD-0261)

> App chưa có cổng phiên bản, nên `app-integrity.json` khai trống `update_gate`. `MUST NOT` phát hành bản kế tiếp khi Phase này chưa xong.

- [x] Đọc bản kê có chữ ký của `tsumind.com` khi mở app (chỉ đường E1, không gửi dữ liệu danh bạ), khai `network-egress.json`; sửa câu "ngoại tuyến 100%" ở app và website cho đúng
- [x] Modal khoá hai nút: Cập nhật, Xuất dữ liệu
- [x] Test: bản cũ thấy yêu cầu cập nhật; có bản mới mà chưa dưới mức tối thiểu vẫn khoá, không có nút bỏ qua; mất mạng thì không khoá
- [ ] Khai đủ `update_gate`, `silent_update`, `version_raise`; bước `nang-ban-ke.py --kiem-da-noi` trong workflow phát hành; mục sản phẩm trong bản kê chung. Đã khai và nối workflow; còn chờ website chính cấp bí mật `versions` (phiếu HD-0266)
- [ ] Bộ cài đúng `INSTALL_LOCATIONS.md`, thử trên Windows thật. Gồm ca bản cũ cài cho mọi người dùng ở Program Files: bản mới cài song song, nên nhật ký phát hành phải hướng dẫn gỡ bản cũ trước

## Phase CN2 - Cập nhật một chạm và huy hiệu (APP_INTEGRITY 2.6, 2.7)

- [ ] `Cập nhật ngay` tải bộ cài đã ký, kiểm SHA-256 và chữ ký, cài im lặng rồi tự mở lại app; bản Scoop, winget chạy lệnh của kênh
- [x] Huy hiệu bản cũ ở thanh tiêu đề, nút thanh tác vụ và logo của màn khoá (25/12/2026). Biểu tượng đổi qua biểu tượng cửa sổ
- [ ] Nhãn trợ năng cho nút thanh tác vụ bằng `ITaskbarList3::SetOverlayIcon`, làm cùng lượt thử trên Windows thật
- [ ] Thử trên Windows thật: bản cũ bị khoá, xuất được tệp, cập nhật xong mở lại được

## Phase NN1 - Phần website và tài liệu còn thiếu (phiếu NN1)

**Nghiệm thu**: các trang trả 200 trên bản thật; `check-standards.sh` đạt.

- [x] Trang chủ có khối câu hỏi thường gặp.
- [x] Trang `/privacy/` và `/terms/` riêng của sản phẩm; chân trang trỏ về trang riêng (chủ dự án duyệt nội dung 25/12/2026).
- [x] `docs/THREAT_MODEL.md`: tách từ mục 5 của `docs/ARCHITECTURE.md`, thêm lý do cho cảnh báo còn mở.
