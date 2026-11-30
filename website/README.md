# Website TsuContact

Trang sản phẩm của TsuContact. Khung dùng chung với trang TsuFiles: [Astro](https://astro.build) dựng trang
tĩnh; JavaScript phía trình duyệt chỉ có `public/theme.js` (nút đổi giao diện Sáng/Tối/Hệ thống ở chân trang, mặc định Hệ thống, khóa
`tsudev-theme` như trang chủ hệ sinh thái - TMNC-EXCEPTION: khoá chung toàn hệ); host trên Cloudflare Workers Static Assets (Worker `tsucontact`, không có mã
chạy; tên miền con `contact.<tên miền gốc>`: route ở `wrangler.jsonc`, URL dựng trang ở `ten-mien.mjs`).

* Tài liệu lấy trực tiếp từ tệp của repo (`SECURITY.md`, `docs/ARCHITECTURE.md`, `CHANGELOG.md`,
  `THIRD-PARTY-NOTICES.md`) - sửa ở đó, không sửa trong `website/`. Trang Hướng dẫn, Chuẩn bị CSV, Tải về viết tay
  trong `src/pages/`.
* Bản phát hành (phiên bản, liên kết, SHA-256) lấy từ GitHub Releases lúc build.
* Ảnh chụp `public/anh/ung-dung-*.png` render từ chính ứng dụng (`QWidget.grab()`, dữ liệu giả của
  `tests/fixtures/make_samples.py`), không chụp màn hình thật.
* Tài sản thương hiệu (`favicon*`, `android-chrome-*`, `og-image.png`, `brand/`) sinh bằng `scripts/brand-assets.mjs` từ MỘT ảnh gốc `assets/brand/source/` (cấu hình `assets/brand/brand.json`); không sửa tay - đổi logo: thay ảnh gốc rồi `node website/scripts/brand-assets.mjs`, CI chạy `--check`.
  từ dây chuyền thương hiệu của repo `tsumind-org/tsumind`; không sửa tay.
* Header bảo mật (HSTS, CSP `default-src 'none'`, `X-Frame-Options: DENY`...) ở `public/_headers`; `security.txt` ở
  `public/.well-known/`. `scripts/check-dist.mjs` chạy sau mỗi lần build.

```bash
cd website
npm ci
npm run dev          # http://localhost:4321
npm run build        # dựng vào dist/ và kiểm tra
npm run check:a11y   # axe-core WCAG 2.2 AA, Sáng + Tối (lần đầu: npx playwright install chromium)
npm run check:theme  # nút đổi giao diện với CSP của production
npm run deploy       # build rồi `wrangler deploy` - TRƯỚC đó `set -a; . ~/.config/tsumind/cloudflare.env; set +a` (tài khoản sở hữu zone)
```

Sau mỗi lần phát hành bản mới, chạy lại `npm run deploy` để trang Tải về cập nhật phiên bản và mã SHA-256.

Lưu ý (30/11/2026): zone tên miền đã sang tài khoản Cloudflare của token `~/.config/tsumind/cloudflare.env`. `wrangler deploy`
bằng phiên `wrangler login` (OAuth) sẽ đẩy vào tài khoản khác và báo lỗi `code: 10082` (không suy ra được zone).
