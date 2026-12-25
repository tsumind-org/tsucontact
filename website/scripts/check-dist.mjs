// Kiểm tra bản build (ECOSYSTEM_IDENTITY mục 2.2 và 4): mọi trang có title đúng khuôn, og:site_name = TsuMIND, canonical
// không www, description 120-160 ký tự, không CSS nội tuyến (CSP), script duy nhất là /theme.js nạp chặn trong <head> (+ /chep.js defer ở trang có khối Cài bằng lệnh)
// trước stylesheet và được CSP cho phép, liên kết mở tab mới có rel đủ,
// chỉ dùng gạch ngang ngắn trong chữ hiển thị (AGENTS.md mục 7), liên kết nội bộ không gãy.
import { existsSync, readdirSync, readFileSync } from 'node:fs';
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';
import { SITE } from '../ten-mien.mjs';

const dist = join(dirname(fileURLToPath(import.meta.url)), '../dist');
const loi = [];
const lienKet = [];
function duyet(thuMuc) {
  for (const e of readdirSync(thuMuc, { withFileTypes: true })) {
    const p = join(thuMuc, e.name);
    if (e.isDirectory()) duyet(p);
    else if (e.isFile() && e.name.endsWith('.html')) kiemTra(p, readFileSync(p, 'utf8'));
  }
}
function kiemTra(tep, html) {
  const ten = tep.slice(dist.length);
  const title = html.match(/<title>([^<]*)<\/title>/)?.[1] ?? '';
  if (!/^(.+ - )?TsuContact \| TsuMIND$/.test(title)) loi.push(`${ten}: title sai khuôn: ${title}`);
  if (!html.includes('<meta property="og:site_name" content="TsuMIND">')) loi.push(`${ten}: thiếu og:site_name TsuMIND`);
  if (!html.includes(`<link rel="canonical" href="${SITE}/`)) loi.push(`${ten}: thiếu canonical`);
  // Không dẫn hay nhắc tới kho mã nguồn của hệ, không kêu gọi góp tiền (PRODUCT_POLICY 3.7, 3.10; ADR-0046, ADR-0047).
  // Chính sách bảo mật, chính sách ký mã, nhật ký: giữ nguyên văn tài liệu, chỉ bỏ liên kết và địa chỉ kho.
  if (/github\.com\/(orgs\/)?tsu|(tsumind-org|tsudev-org|tsudev-tsudev)\/tsu/i.test(html)) loi.push(`${ten}: còn địa chỉ kho mã nguồn của hệ`);   // TMNC-EXCEPTION: regex chặn tên tổ chức cũ
  if (!/^\/(security|changelog|license|code-signing-policy)\//.test(ten) && /github/i.test(html)) loi.push(`${ten}: còn nhắc GitHub`);
  if (!/^\/changelog\//.test(ten) && /ủng hộ|donate/i.test(html)) loi.push(`${ten}: còn lời kêu gọi ủng hộ`);   // UNGHO-MAY: chính lớp chặn lời kêu gọi ủng hộ
  const mota = html.match(/<meta name="description" content="([^"]*)"/)?.[1] ?? '';
  const dai = [...mota.replace(/&[a-z#0-9]+;/g, 'x')].length;
  if (dai < 120 || dai > 160) loi.push(`${ten}: description ${dai} ký tự (cần 120-160)`);
  // Script: đúng một thẻ <script src="/theme.js"></script> (không defer/async/module: phải chặn để không nháy màu),
  // nằm trong <head> và trước stylesheet đầu tiên. Script nội tuyến bị CSP chặn im lặng ở production.
  const theScript = [...html.matchAll(/<script(?![^>]*type="application\/ld\+json")[^>]*>/g)].map((m) => m[0]);
  // Ngoại lệ duy nhất: /chep.js (nút Chép của khối Cài bằng lệnh) nạp defer, đúng một lần, chỉ ở trang có khối đó.
  const phu = theScript.filter((t) => t !== '<script src="/theme.js">');
  const chiChep = phu.length === 0 || (phu.length === 1 && phu[0] === '<script src="/chep.js" defer>' && html.includes('data-chep='));
  if (theScript.filter((t) => t === '<script src="/theme.js">').length !== 1 || !chiChep) loi.push(`${ten}: script phải đúng một <script src="/theme.js"> (+ /chep.js ở trang Cài bằng lệnh): ${theScript.join(' ')}`);
  const viTriScript = html.indexOf('<script src="/theme.js">');
  const viTriCss = html.search(/<link[^>]*rel="stylesheet"/);
  if (viTriScript < 0 || viTriScript > html.indexOf('</head>') || (viTriCss >= 0 && viTriScript > viTriCss)) loi.push(`${ten}: theme.js phải nằm trong <head>, trước stylesheet`);
  // Bộ chọn giao diện (phiếu 20261110-05): đúng ba lựa chọn, radiogroup, nằm ở chân trang; mặc định Hệ thống (PRODUCT_POLICY 1.2).
  const luaChon = [...html.matchAll(/data-chon-giao-dien="([a-z]+)"/g)].map((m) => m[1]).join(',');
  if (luaChon !== 'light,dark,system') loi.push(`${ten}: bộ chọn giao diện cần đúng light,dark,system: ${luaChon}`);
  const viTriChon = html.indexOf('id="giao-dien"');
  if (viTriChon < html.indexOf('<footer') || !/id="giao-dien" role="radiogroup" aria-label="Giao diện"/.test(html)) loi.push(`${ten}: bộ chọn giao diện phải là radiogroup trong <footer>`);
  if (!/<html lang="vi" data-product="contact" data-theme="dark">/.test(html)) loi.push(`${ten}: <html> phải có data-product="contact" (tsumind-standards v5.0.0) và mặc định data-theme="dark"`);
  if (/<style[\s>]/.test(html) || / style="/.test(html)) loi.push(`${ten}: có CSS nội tuyến (CSP chặn)`);
  for (const a of html.matchAll(/<a [^>]*target="_blank"[^>]*>/g)) {
    if (!a[0].includes('rel="noopener noreferrer"')) loi.push(`${ten}: thiếu rel noopener noreferrer: ${a[0]}`);
  }
  // Em-dash/en-dash trong phần chữ do trang này viết. Nhật ký thay đổi và giấy phép bên thứ ba sao nguyên văn
  // từ upstream (ngoại lệ đã ghi trong logs/STATE.md) nên được bỏ qua.
  if (!/^\/(changelog|license)\//.test(ten)) {
    const chu = html.replace(/<pre[\s\S]*?<\/pre>/g, '').replace(/<[^>]+>/g, ' ');
    if (/[\u2013\u2014]/.test(chu)) loi.push(`${ten}: có em-dash/en-dash trong chữ hiển thị`);
  }
  for (const m of html.matchAll(/(?:href|src)="(\/[^"#?]*)/g)) lienKet.push([ten, m[1]]);
}
duyet(dist);
// CSP của production (public/_headers -> dist/_headers): cho phép script cùng nguồn, không 'unsafe-inline'/'unsafe-eval'
const csp = readFileSync(join(dist, '_headers'), 'utf8').match(/Content-Security-Policy:\s*(.+)/)?.[1] ?? '';
const scriptSrc = csp.split(';').map((x) => x.trim()).find((x) => x.startsWith('script-src ')) ?? '';
if (!scriptSrc.split(/\s+/).includes("'self'")) loi.push(`_headers: CSP thiếu script-src 'self' (theme.js sẽ bị chặn): ${csp}`);
if (/'unsafe-(inline|eval)'/.test(csp)) loi.push(`_headers: CSP không được có 'unsafe-inline'/'unsafe-eval'`);
if (!existsSync(join(dist, 'theme.js'))) loi.push('thiếu dist/theme.js');
// Lớp chuyển tiếp nút tải (ADR-0046): phải có đúng dòng này, nếu không mọi nút Tải về ra 404.
const DONG_TAI = '/tai/:the/:tep https://github.com/tsumind-org/tsucontact/releases/download/:the/:tep 302';   // GHLINK-MAY: so khớp dòng chuyển tiếp của _redirects
if (!readFileSync(join(dist, '_redirects'), 'utf8').split(/\r?\n/).includes(DONG_TAI)) loi.push('_redirects: thiếu dòng chuyển tiếp /tai/:the/:tep');
for (const [ten, duong] of lienKet) {
  if (/^\/tai\/v[0-9][0-9A-Za-z.-]*\/[0-9A-Za-z._-]+$/.test(duong)) continue;   // chuyển tiếp qua _redirects
  const dich = join(dist, decodeURI(duong));
  if (!existsSync(dich) && !existsSync(join(dich, 'index.html'))) loi.push(`${ten}: liên kết nội bộ gãy: ${duong}`);
}
// Đường dẫn cũ phải chuyển 301 thẳng tới trang có thật (HD-0245).
{
  const cu = {'bao-mat': 'security', 'bao-mat/kien-truc': 'security/architecture', 'ban-quyen': 'license', 'huong-dan': 'docs', 'huong-dan/csv': 'docs/csv', 'nhat-ky': 'changelog', 'tai-ve': 'download'};
  const rd = readFileSync(join(dist, '_redirects'), 'utf8').split('\n');
  for (const [a, b] of Object.entries(cu)) {
    for (const d of [`/${a}/ /${b}/ 301`, `/${a} /${b}/ 301`]) if (!rd.includes(d)) loi.push(`_redirects: thiếu dòng "${d}"`);
    if (!existsSync(join(dist, b, 'index.html'))) loi.push(`301 trỏ tới trang không có: /${b}/`);
    if (existsSync(join(dist, a, 'index.html'))) loi.push(`còn trang ở đường dẫn cũ: /${a}/`);
  }
}
for (const l of loi) console.error('[check-dist] LỖI', l);
// security.txt (RFC 9116, phiếu 20261125-SEC2 E4): có mailto security@tsumind.com, Policy trỏ /security/, Canonical đúng
// tên miền đang dùng (SITE), Expires còn >= 30 ngày và không quá 1 năm tính từ lúc build - sắp hạn thì dừng build để gia hạn.
{
  const st = readFileSync(join(dist, '.well-known/security.txt'), 'utf8');
  const site = SITE.replace(/[.*+?^${}()|[\]\\]/g, '\\$&');   // thoát MỌI ký tự đặc biệt của RegExp
  if (!/^Contact: mailto:security@tsumind\.com$/m.test(st)) loi.push('security.txt: thiếu Contact: mailto:security@tsumind.com');
  if (!new RegExp(`^Policy: ${site}/security/$`, 'm').test(st)) loi.push(`security.txt: Policy phải là ${SITE}/security/`);
  if (!new RegExp(`^Canonical: ${site}/\\.well-known/security\\.txt$`, 'm').test(st)) loi.push('security.txt: Canonical sai tên miền');
  const het = Date.parse(st.match(/^Expires: (\S+)$/m)?.[1] ?? '');
  const conNgay = (het - Date.now()) / 86_400_000;
  if (!(conNgay >= 30 && conNgay <= 366)) loi.push(`security.txt: Expires còn ${Math.round(conNgay)} ngày (cần 30-366)`);
}
// Trang /security/ phải có nội dung thật (phiếu SEC2 mục 2): mục Báo lỗ hổng + ít nhất một liên kết "Kiểm chứng".
{
  const f = join(dist, 'security/index.html');
  const h = existsSync(f) ? readFileSync(f, 'utf8') : '';
  if (!h.includes('id="bao-lo-hong"') || !h.includes('mailto:security@tsumind.com') || !h.includes('Kiểm chứng ↗')) loi.push('security/: thiếu nội dung Báo lỗ hổng hoặc bảng bằng chứng');
}

console.log(`[check-dist] ${loi.length} lỗi`);
process.exit(loi.length ? 1 : 0);
