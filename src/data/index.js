// Danh sách truyện của web. Thêm truyện mới: tạo file dữ liệu cùng dạng gio-nguoc.js rồi thêm vào mảng này.
import { existsSync } from 'node:fs';
import * as gioNguoc from './gio-nguoc.js';
import ANH from './anh.json';

const GAP = { short: 8, mid: 40, long: 150 }; // khoảng nghỉ trước khung, px ở bề rộng 800
const BB = { say: 'say', shout: 'shout', yell: 'yell', inner: 'inner', narr: 'narr', sms: 'sms' };
// Chuyển khung từ script.json sang dạng trang đọc dùng: c = id nhân vật, b = [loại, x, y, chữ], sfx, gap, reuse
const toPanel = (p) => ({ c: p.cast.map((x) => x.id), b: p.dialogue.map((d) => [BB[d.type], d.x, d.y, d.text]), sfx: p.sfx[0] ? [p.sfx[0].text, p.sfx[0].x, p.sfx[0].y, p.sfx[0].rotate, p.sfx[0].size] : null, gap: GAP[p.gap_after] ?? 40, mood: p.mood, reuse: p.reuse ? { from: +p.reuse.from.slice(-2), crop: p.reuse.crop } : null });
export const STORIES = [gioNguoc].map(({ STORY, CAST, CHAPTERS }) => ({ ...STORY, cast: CAST, chapters: CHAPTERS.map((c) => ({ ...c, panels: c.panels.map(toPanel) })) }));
export const story = (slug) => STORIES.find((s) => s.slug === slug);
const pad = (n) => String(n).padStart(2, '0');
// Đường dẫn ảnh của một khung; null nếu ảnh chưa vẽ (web hiện khung tạm). anh.json do tools/ve-anh/nen-anh.mjs ghi: { "<đường dẫn>": [rộng, cao] }.
export const panelImg = (slug, ch, i) => { const src = `/truyen/${slug}/${pad(ch)}/${pad(i + 1)}.webp`; return ANH[src] ? { src, w: ANH[src][0], h: ANH[src][1], bg: ANH[src][2] } : null; };
export const asset = (src) => (ANH[src] || existsSync('public' + src) ? src : null);
export const chapUrl = (slug, n) => `/truyen/${slug}/chuong-${n}/`;
