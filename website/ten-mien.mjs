// Tên miền của trang + hệ sinh thái (phiếu TM7 B9): MỘT chỗ cấu hình cho astro.config, nội dung trang và bước kiểm.
// Đổi sang 'tsumind.com' khi `curl -sI https://contact.tsumind.com` trả 200 (30/11/2026: tên miền mới chưa phân giải);
// thử trước bằng biến môi trường TSUCONTACT_DOMAIN_ROOT=tsumind.com npm run build.
export const TEN_MIEN = process.env.TSUCONTACT_DOMAIN_ROOT || 'tsudev.com'; // TMNC-EXCEPTION: tên miền cũ tới TM7 B9
export const SITE = `https://contact.${TEN_MIEN}`;
export const TRANG_CHU_HE = `https://${TEN_MIEN}`;
