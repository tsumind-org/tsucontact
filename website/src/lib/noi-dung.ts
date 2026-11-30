// Nội dung trang lấy trực tiếp từ các tệp .md của repo (một nguồn duy nhất cho tài liệu) và từ GitHub Releases lúc build.
import { readFileSync } from 'node:fs';
import { dirname, join, normalize } from 'node:path';
import { Marked } from 'marked';
import { SITE, TEN_MIEN, TRANG_CHU_HE } from '../../ten-mien.mjs';

export const SAN_PHAM = 'TsuContact';
export const REPO = 'tsumind-org/tsucontact';
export const REPO_URL = `https://github.com/${REPO}`;
export const RELEASES_URL = `${REPO_URL}/releases/latest`;
export { SITE, TRANG_CHU_HE };

// Gốc repo: build chạy trong thư mục website/ (npm run build), nên gốc là thư mục cha.
const GOC = normalize(join(process.cwd(), '..'));

/** Tệp .md của repo -> đường dẫn trên website. Tệp khác của repo trỏ về GitHub. */
export const TRANG_MD: Record<string, string> = {
  'README.md': '/',
  'SECURITY.md': '/bao-mat/',
  'docs/ARCHITECTURE.md': '/bao-mat/kien-truc/',
  'docs/CODE_SIGNING_POLICY.md': '/code-signing-policy/',
  'CHANGELOG.md': '/nhat-ky/',
  'THIRD-PARTY-NOTICES.md': '/ban-quyen/#thanh-phan-ben-thu-ba',
  'LICENSE': '/ban-quyen/',
};

export function docTep(duongDan: string): string {
  return readFileSync(join(GOC, duongDan), 'utf8').replace(/^﻿/, '');
}

/** Slug kiểu GitHub: chữ thường, bỏ dấu câu, khoảng trắng -> "-" (giữ chữ có dấu tiếng Việt). */
export function slug(text: string): string {
  // Bỏ thẻ HTML lặp tới khi hết (một lượt có thể để lại thẻ ghép lồng như "<scr<b>ipt>")
  let s = text.toLowerCase().trim();
  for (let truoc = ''; truoc !== s; ) {
    truoc = s;
    s = s.replace(/<[^<>]*>/g, '');
  }
  return s.replace(/&[a-z#0-9]+;/g, '').replace(/[^\p{L}\p{N}\s_-]/gu, '').replace(/\s/g, '-');
}

function viTriLienKet(href: string, tepMd: string): string {
  if (/^(https?:|mailto:|#)/.test(href)) return href;
  const [duong, neo] = href.split('#', 2);
  const tuyetDoi = normalize(join(dirname(tepMd), decodeURI(duong))).replace(/\\/g, '/').replace(/\/$/, '');
  const trang = TRANG_MD[tuyetDoi];
  if (trang) return neo ? `${trang.split('#')[0]}#${neo}` : trang;
  const loai = /\.[A-Za-z0-9_-]+$/.test(tuyetDoi) ? 'blob' : 'tree';
  return `${REPO_URL}/${loai}/main/${encodeURI(tuyetDoi)}${neo ? '#' + neo : ''}`;
}

/** Liên kết ngoài = http(s) tới host khác trang này (so hostname, không so chuỗi đầu: "contact.<tên miền>.evil.example" là ngoài). */
export function laNgoai(href: string): boolean {
  if (!/^https?:/i.test(href)) return false;
  try {
    return new URL(href).hostname.toLowerCase() !== new URL(SITE).hostname;
  } catch {
    return true;   // URL hỏng: coi là ngoài (thêm rel="noopener noreferrer")
  }
}

const thoat = (s: string) => s.replace(/&/g, '&amp;').replace(/"/g, '&quot;').replace(/</g, '&lt;');

/** Chuyển Markdown của repo sang HTML: sửa liên kết tương đối, thêm id cho tiêu đề, rel cho liên kết ngoài. */
export function renderMd(tepMd: string, opts: { boTieuDeDau?: boolean; md?: string; haCap?: number } = {}): { html: string; tieuDe: string } {
  let md = opts.md ?? docTep(tepMd);
  // Bỏ chú thích HTML (khối <!-- update ... --> của CHANGELOG, ghi chú nội bộ): không hiển thị, không cần gửi đi.
  md = md.replace(/<!--[\s\S]*?-->/g, '');
  const tieuDe = md.match(/^#\s+(.+)$/m)?.[1]?.trim() ?? '';
  if (opts.boTieuDeDau) md = md.replace(/^#\s+.+\n/m, '');
  const haCap = opts.haCap ?? 0;   // hạ cấp tiêu đề khi ghép tài liệu vào giữa trang
  const marked = new Marked({ gfm: true });
  marked.use({
    renderer: {
      heading({ tokens, depth }) {
        const text = this.parser.parseInline(tokens);
        const d = Math.min(depth + haCap, 6);
        return `<h${d} id="${slug(text)}">${text}</h${d}>\n`;
      },
      link({ href, title, tokens }) {
        const text = this.parser.parseInline(tokens);
        const dich = viTriLienKet(href, tepMd);
        const ngoai = laNgoai(dich) ? ' target="_blank" rel="noopener noreferrer"' : '';
        return `<a href="${thoat(dich)}"${title ? ` title="${thoat(title)}"` : ''}${ngoai}>${text}</a>`;
      },
      image({ href, title, text }) {
        return `<img src="${thoat(viTriLienKet(href, tepMd))}" alt="${thoat(text)}"${title ? ` title="${thoat(title)}"` : ''} loading="lazy">`;
      },
    },
  });
  const html = (marked.parse(md, { async: false }) as string)
    .replace(/<table>/g, '<div class="bang" tabindex="0" role="region" aria-label="Bảng, cuộn ngang được"><table>')
    .replace(/<\/table>/g, '</table></div>')
    // Khối mã có thể cuộn ngang: cho nhận focus để cuộn bằng bàn phím (WCAG 2.1.1, axe scrollable-region-focusable)
    .replace(/<pre>/g, '<pre tabindex="0">')
    // Danh sách việc "- [ ]" của GFM ra ô chọn không nhãn (axe: label). Trang chỉ đọc: thay bằng ký hiệu + chữ ẩn.
    .replace(/<input checked="" disabled="" type="checkbox">/g, '<span aria-hidden="true">☑</span><span class="an-di">Đã xong:</span>')
    .replace(/<input disabled="" type="checkbox">/g, '<span aria-hidden="true">☐</span><span class="an-di">Chưa làm:</span>');
  return { html, tieuDe };
}

/** `soMuc` mục `## ...` đầu tiên của CHANGELOG (gồm cả mục "Chưa phát hành"). */
export function changelogMoiNhat(soMuc: number): string {
  const md = docTep('CHANGELOG.md');
  const dau = md.search(/^## /m);
  if (dau < 0) return '';
  return md.slice(dau).split(/^(?=## )/m).slice(0, soMuc).join('');
}

// ---------------------------------------------------------------------------------------------------------------
// Bản phát hành

export interface GoiTai { nenTang: string; ten: string; url: string; sha256: string; kichThuoc: number; loai: string }
export interface BanPhatHanh { tag: string; phienBan: string; ngay: string; url: string; goi: GoiTai[]; tepSums: { ten: string; url: string }[] }

/** Nền tảng theo hậu tố tên tệp (scripts/build-win.ps1). Thứ tự = thứ tự hiển thị. */
export const NEN_TANG: { ma: string; ten: string; mau: RegExp }[] = [
  { ma: 'win-x64', ten: 'Windows 10/11 (x64)', mau: /_(windows-)?x64-(setup\.exe|portable\.zip)$/ },
];

/** Từ 26.11.2201 `-setup.exe` là bộ cài; bản <= 26.11.2101 là ứng dụng một tệp. */
function loaiGoi(ten: string): string {
  if (ten.endsWith('-portable.zip')) return 'Bản chạy ngay (giải nén, không cần cài)';
  if (ten.endsWith('.exe')) return soPhienBan(ten) >= 26112201 ? 'Bộ cài (khuyên dùng)' : 'Ứng dụng một tệp (không cần cài)';
  return 'Tệp';
}

function soPhienBan(ten: string): number {
  const m = ten.match(/_(\d{2})\.(\d{1,2})\.(\d{4})_/);
  return m ? Number(m[1]) * 1e6 + Number(m[2]) * 1e4 + Number(m[3]) : 0;
}

let boNho: Promise<BanPhatHanh | null> | undefined;

/**
 * Bản phát hành mới nhất, lấy lúc build từ GitHub (SHA-256 từ các tệp *SHA256SUMS.txt).
 * Trả null khi repo chưa có bản phát hành nào (API trả 404): trang vẫn build và chỉ tới trang phát hành.
 * Lỗi mạng/API khác: dừng build, đừng đưa lên trang một danh sách tải sai.
 */
export function banMoiNhat(): Promise<BanPhatHanh | null> {
  boNho ??= (async () => {
    const headers: Record<string, string> = { Accept: 'application/vnd.github+json', 'User-Agent': 'tsucontact-website' };
    if (process.env.GITHUB_TOKEN) headers.Authorization = `Bearer ${process.env.GITHUB_TOKEN}`;
    const res = await fetch(`https://api.github.com/repos/${REPO}/releases/latest`, { headers });
    if (res.status === 404) return null;
    if (!res.ok) throw new Error(`GitHub API ${res.status}`);
    const r = await res.json() as { tag_name: string; published_at: string; html_url: string; assets: { name: string; browser_download_url: string; size: number }[] };
    const bang = new Map<string, string>();
    const tepSums = r.assets.filter((a) => a.name.endsWith('SHA256SUMS.txt'));
    for (const s of tepSums) {
      const res2 = await fetch(s.browser_download_url);
      if (!res2.ok) throw new Error(`Tải ${s.name}: ${res2.status}`);
      for (const dong of (await res2.text()).split('\n')) {
        const m = dong.trim().match(/^([0-9a-fA-F]{64})\s+\*?(.+)$/);
        if (m) bang.set(m[2].trim(), m[1].toLowerCase());
      }
    }
    const goi: GoiTai[] = [];
    for (const nt of NEN_TANG) {
      // Bộ cài .exe trước, zip portable sau.
      const hop = r.assets.filter((x) => nt.mau.test(x.name)).sort((x, y) => Number(y.name.endsWith('.exe')) - Number(x.name.endsWith('.exe')));
      for (const a of hop) {
        goi.push({ nenTang: nt.ma, ten: a.name, url: a.browser_download_url, sha256: bang.get(a.name) ?? '', kichThuoc: a.size, loai: loaiGoi(a.name) });
      }
    }
    return {
      tag: r.tag_name,
      phienBan: r.tag_name.replace(/^v/, ''),
      ngay: r.published_at.slice(0, 10).split('-').reverse().join('/'),
      url: r.html_url,
      goi,
      tepSums: tepSums.map((s) => ({ ten: s.name, url: s.browser_download_url })),
    };
  })();
  return boNho;
}

// ---------------------------------------------------------------------------------------------------------------
// Khối "Cài bằng lệnh" (phiếu logs/handover/20261114-02): sinh LÚC BUILD từ catalog chính thức của các kho gói,
// lọc theo homepage = SITE, bỏ gói chuyển tiếp (replacedBy). Không chép tay tên gói: kho đổi tên thì lần build sau
// trang tự đúng. Tải catalog lỗi => build THẤT BẠI (không lặng lẽ ra khối rỗng). Trình duyệt không gọi mạng.
// Mã winget nằm ở packaging/package.json (manifest ở microsoft/winget-pkgs), chỉ hiện khi "winget" đã vào channels.
export interface LenhCai { kenh: string; lenh: string; lenhDu: string }
export interface NhomCai { heDieuHanh: string; lenh: LenhCai[] }

export const NGUON_CATALOG = {
  pkg: `https://pkg.${TEN_MIEN}/catalog.json`,
  scoop: 'https://raw.githubusercontent.com/tsumind-org/scoop-bucket/main/catalog.json',
  brew: 'https://raw.githubusercontent.com/tsumind-org/homebrew-tap/main/catalog.json',
} as const;

type GoiCatalog = { name: string; homepage?: string; replacedBy?: string | null; install?: unknown; installFull?: unknown };

async function taiCatalog(ten: keyof typeof NGUON_CATALOG): Promise<GoiCatalog[]> {
  const url = NGUON_CATALOG[ten];
  // Thử lại có giới hạn (3 lần, nghỉ 1 s rồi 2 s) CHỈ cho lỗi mạng/5xx: 30/11/2026 đo được "fetch failed" thoáng qua
  // 2/6 lần build cục bộ. Hết lượt vẫn ném lỗi như cũ - không bao giờ ra khối rỗng.
  let res: Response | undefined;
  for (let lan = 1; ; lan++) {
    try {
      res = await fetch(url, { signal: AbortSignal.timeout(20000) });
      if (res.status < 500 || lan === 3) break;
    } catch (e) {
      if (lan === 3) throw new Error(`Cài bằng lệnh: không tải được catalog ${ten} (${url}) sau ${lan} lần: ${(e as Error).message}`);
    }
    await new Promise((r) => setTimeout(r, 1000 * lan));
  }
  if (!res) throw new Error(`Cài bằng lệnh: không tải được catalog ${ten} (${url})`);
  if (!res.ok) throw new Error(`Cài bằng lệnh: catalog ${ten} (${url}) trả HTTP ${res.status}`);
  const cat = await res.json() as { schema?: number; packages?: GoiCatalog[] };
  if (cat.schema !== 1 || !Array.isArray(cat.packages)) throw new Error(`Cài bằng lệnh: catalog ${ten} sai hợp đồng (schema ${cat.schema})`);
  return cat.packages;
}

const cuaSite = (g: GoiCatalog) => !g.replacedBy && (g.homepage ?? '').replace(/\/$/, '') === SITE;
const chuoi = (v: unknown) => (typeof v === 'string' && v.trim() ? v.trim() : '');

let boNhoCai: Promise<NhomCai[]> | undefined;

export function kenhCai(): Promise<NhomCai[]> {
  boNhoCai ??= (async () => {
    const [pkg, scoop, brew] = await Promise.all([taiCatalog('pkg'), taiCatalog('scoop'), taiCatalog('brew')]);
    const khai = JSON.parse(docTep('packaging/package.json')) as { winget?: string; channels?: string[] };
    const win: LenhCai[] = [];
    if (khai.winget && khai.channels?.includes('winget')) {
      const lenh = `winget install --id ${khai.winget} -e`;
      win.push({ kenh: 'winget', lenh, lenhDu: lenh });
    }
    for (const g of scoop.filter(cuaSite)) win.push({ kenh: 'Scoop', lenh: chuoi(g.install), lenhDu: chuoi(g.installFull) || chuoi(g.install) });
    const mac: LenhCai[] = brew.filter(cuaSite).map((g) => ({ kenh: 'Homebrew', lenh: chuoi(g.install), lenhDu: chuoi(g.installFull) || chuoi(g.install) }));
    const linux: LenhCai[] = [];
    for (const g of pkg.filter(cuaSite)) {
      const ngan = (g.install ?? {}) as Record<string, unknown>;
      const du = (g.installFull ?? {}) as Record<string, unknown>;
      for (const [k, nhan] of [['apt', 'APT (Debian, Ubuntu)'], ['dnf', 'DNF (Fedora, RHEL)']] as const) {
        if (chuoi(ngan[k])) linux.push({ kenh: nhan, lenh: chuoi(ngan[k]), lenhDu: chuoi(du[k]) || chuoi(ngan[k]) });
      }
    }
    const nhom: NhomCai[] = [
      { heDieuHanh: 'Windows', lenh: win },
      { heDieuHanh: 'macOS', lenh: mac },
      { heDieuHanh: 'Linux', lenh: linux },
    ];
    return nhom.map((n) => ({ ...n, lenh: n.lenh.filter((l) => l.lenh) })).filter((n) => n.lenh.length > 0);
  })();
  return boNhoCai;
}
