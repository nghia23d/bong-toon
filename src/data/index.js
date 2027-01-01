// Danh sách truyện của web. Thêm truyện mới: tạo src/data/<slug>.json (cùng dạng gio-nguoc.json), web tự nhận.
// Kịch bản chương đọc từ chapters/ (truyện đầu, ở gốc repo) hoặc truyen/<slug>/chapters/ (các truyện sau).
import { existsSync, readdirSync, readFileSync } from 'node:fs';
import ANH from './anh.json';

const ROOT = 'gio-nguoc'; // truyện đầu để ở gốc repo (chapters/, characters/…)
const pad = (n) => String(n).padStart(2, '0');
const GAP = { short: 8, mid: 40, long: 150 }; // khoảng nghỉ trước khung, px ở bề rộng 800
const BB = { say: 'say', shout: 'shout', yell: 'shout', inner: 'inner', narr: 'narr', sms: 'sms', card: 'card', vong: 'vong' };
// Chuyển khung từ script.json sang dạng trang đọc dùng: c = id nhân vật, b = [loại, x, y, chữ], sfx, gap, reuse
const toPanel = (p, i) => ({ id: p.id, c: p.cast.map((x) => x.id), b: p.dialogue.map((d) => [BB[d.type] + (d.type === 'card' && !d.who ? '0' : '') + (d.type === 'narr' && d.ke ? ' bb-ke' : ''), d.x, d.y, d.text, d.off || (d.type === 'inner' && !p.cast.some((x) => x.id === d.who)), d.nhap ? 1 : d.nhoe ? 2 : 0, ...(d.than || d.ten || d.len ? [d.than || 0, ...(d.ten || d.len ? [d.ten || '', ...(d.len ? [1] : [])] : [])] : [])]), sfx: p.sfx[0] ? [p.sfx[0].text, p.sfx[0].x, p.sfx[0].y, p.sfx[0].rotate, p.sfx[0].size] : null, gap: GAP[p.gap_after] ?? 40, mood: p.mood, reuse: p.reuse?.from ? { ch: +(p.reuse.from.match(/ch(\d+)/)?.[1] || 0), id: p.reuse.from, crop: p.reuse.crop } : null,
  im: p.reuse ? null : p.image || pad(i + 1) }); // im = tên file ảnh của khung (trường image; chưa có thì theo số thứ tự). reuse.from = id khung nguồn (chương này hoặc chương khác)
const chaptersOf = (slug) => {
  const dir = slug === ROOT ? 'chapters' : `truyen/${slug}/chapters`;
  if (!existsSync(dir)) return [];
  return readdirSync(dir).filter((d) => /^ch\d+$/.test(d) && existsSync(`${dir}/${d}/script.json`))
    .map((d) => JSON.parse(readFileSync(`${dir}/${d}/script.json`, 'utf8'))).sort((a, b) => a.n - b.n);
};
// khung reuse trỏ tới khung nguồn theo id: gắn sẵn chương + tên ảnh của khung nguồn
const linkReuse = (chs) => { const byId = new Map(chs.flatMap((c) => c.panels.map((p) => [p.id, { ch: c.n, im: p.im }]))); chs.forEach((c) => c.panels.forEach((p) => { if (p.reuse) Object.assign(p.reuse, byId.get(p.reuse.id) || {}); })); return chs; };
// khung reuse có crop mà nen-anh.mjs đã cắt riêng thành <id>.webp: dùng như khung vẽ thường (nét hơn, dấu chìm đúng cỡ)
const cropRieng = (slug, chs) => { chs.forEach((c) => c.panels.forEach((p) => { if (p.reuse?.crop && ANH[`/truyen/${slug}/${pad(c.n)}/${p.id}.webp`]) { p.im = p.id; p.reuse = null; } })); return chs; };
export const asset = (src) => (ANH[src] || existsSync('public' + src) ? src : null);
// Ảnh nhỏ do tools/web/anh-nho.mjs làm (chạy trước build): <thư mục>/nho/<ảnh>.webp rộng 360px, bìa bia-nho.webp rộng 400px. Chưa có thì dùng ảnh gốc.
const nho = (img, w = 360) => { if (!img) return img; const src = img.src.replace(/\/([^/]+)\.webp$/, '/nho/$1.webp'); return existsSync('public' + src) ? { ...img, src, w, h: Math.round((w * img.h) / img.w) } : img; };
const biaNho = (cover) => (cover && [cover.replace(/\/bia\.webp$/, '/bia-nho.webp'), cover.replace(/\/([^/]+)\.webp$/, '/nho/$1.webp')].find((x) => x !== cover && existsSync('public' + x))) || cover;
// draft: true = chưa hiện lên web. ra: N = chỉ hiện chương 1..N (truyện đang vẽ dở). Truyện cập nhật gần nhất đứng trước.
const FILES = import.meta.glob('./*.json', { eager: true, import: 'default' });
export const STORIES = Object.entries(FILES).filter(([f]) => !f.endsWith('/anh.json')).map(([, d]) => d).filter((d) => d.slug && (!d.draft || process.env.DRAFT)) // DRAFT=1 npm run build: hiện cả truyện nháp để soát ở máy
  .map(({ cast = [], ...s }) => ({ genres: [], long: [], ...s, cast, cover: asset(`/truyen/${s.slug}/bia.webp`), chapters: cropRieng(s.slug, linkReuse(chaptersOf(s.slug).filter((c) => !s.ra || process.env.DRAFT || c.n <= s.ra).map((c) => ({ ...c, panels: c.panels.map(toPanel) })))) }))
  .map((s) => { if (!s.cover) { const im = s.chapters[0]?.panels.find((p) => p.im)?.im, src = im && `/truyen/${s.slug}/01/${im}.webp`; if (src && ANH[src]) s.cover = src; } s.coverSm = biaNho(s.cover); return s; }) // chưa có bìa: tạm dùng khung đầu chương 1. coverSm = bìa nhỏ cho thẻ truyện
  .sort((a, b) => (b.updated || '').localeCompare(a.updated || '') || a.title.localeCompare(b.title, 'vi'));
export const story = (slug) => STORIES.find((s) => s.slug === slug);
// Đường dẫn ảnh của một khung; null nếu ảnh chưa vẽ (web hiện khung tạm). anh.json do tools/ve-anh/nen-anh.mjs ghi: { "<đường dẫn>": [rộng, cao, màu] }.
export const panelImg = (slug, ch, im) => { if (!im) return null; const src = `/truyen/${slug}/${pad(ch)}/${im}.webp`; return ANH[src] ? { src, w: ANH[src][0], h: ANH[src][1], bg: ANH[src][2] } : null; };
// Ảnh đại diện của một chương: khung có ảnh thứ 2 (thường là cận cảnh), không có thì khung đầu
// ảnh nhỏ của chương: trường thumb (tên ảnh) trong script.json nếu có, không thì khung có ảnh thứ 2
// k = số thứ tự khung trong chương (link #k<số> mở trang đọc đúng khung đó)
export const chapThumb = (slug, c) => { const ps = c.panels.map((p, i) => ({ im: p.im, k: i + 1 })).filter((p) => p.im); const p = [ps.find((x) => x.im === c.thumb), ps[1], ps[0]].find((x) => x && panelImg(slug, c.n, x.im)); return p ? { ...nho(panelImg(slug, c.n, p.im)), k: p.k } : null; };
export const chapUrl = (slug, n) => `/truyen/${slug}/chuong-${n}/`;
export const storyUrl = (slug) => `/truyen/${slug}/`;
// Màu và kiểu chữ riêng của truyện, chỉ dùng trong trang của truyện đó (Base.astro gắn vào <body>)
const FONT = { serif: '"Noto Serif","Source Serif 4",Georgia,"Times New Roman",serif' };
export const storyStyle = (s) => [/^#[0-9a-f]{6}$/i.test(s.accent || '') ? `--story:${s.accent}` : '', /^#[0-9a-f]{6}$/i.test(s.khe || '') ? `--khe:${s.khe}` : '', FONT[s.font] ? `--story-font:${FONT[s.font]}` : ''].filter(Boolean).join(';') || undefined;
// Dữ liệu gọn cho JS phía trình duyệt: tủ truyện, đọc tiếp, ô tìm kiếm (/tim.json)
export const brief = (s) => ({ slug: s.slug, title: s.title, tagline: s.tagline, cover: s.coverSm, url: storyUrl(s.slug), total: s.chapters.length, chaps: s.chapters.map((c) => ({ n: c.n, title: c.title, url: chapUrl(s.slug, c.n) })) });
// Chữ để tìm: tên, tác giả, thể loại, từ khóa (tuKhoa: nhãn nhỏ như trinh thám, võ thuật), xuất xứ, tên nhân vật (app gỡ dấu khi so)
export const genreUrl = (g) => `/truyen/?the-loai=${encodeURIComponent(g)}`; // trang Khám phá đã lọc sẵn thể loại
export const haystack = (s) => [s.title, s.tagline, s.author, s.origin, ...s.genres, ...(s.tuKhoa || []), ...s.cast.map((c) => c.name)].filter(Boolean).join(' ');
