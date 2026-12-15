// Danh sách truyện của web. Thêm truyện mới: tạo file dữ liệu cùng dạng gio-nguoc.js rồi thêm vào mảng này.
import { existsSync } from 'node:fs';
import * as gioNguoc from './gio-nguoc.js';
import ANH from './anh.json';

export const STORIES = [gioNguoc].map(({ STORY, CAST, CHAPTERS }) => ({ ...STORY, cast: CAST, chapters: CHAPTERS }));
export const story = (slug) => STORIES.find((s) => s.slug === slug);
const pad = (n) => String(n).padStart(2, '0');
// Đường dẫn ảnh của một khung; null nếu ảnh chưa vẽ (web hiện khung tạm). anh.json do tools/ve-anh/nen-anh.mjs ghi: { "<đường dẫn>": [rộng, cao] }.
export const panelImg = (slug, ch, i) => { const src = `/truyen/${slug}/${pad(ch)}/${pad(i + 1)}.webp`; return ANH[src] ? { src, w: ANH[src][0], h: ANH[src][1], bg: ANH[src][2] } : null; };
export const asset = (src) => (ANH[src] || existsSync('public' + src) ? src : null);
export const chapUrl = (slug, n) => `/truyen/${slug}/chuong-${n}/`;
