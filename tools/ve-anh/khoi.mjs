// Khối dùng chung cho mọi script vẽ: chọn truyện, gói thể loại, dữ liệu thế giới và nhân vật.
// Truyện chọn bằng biến môi trường TRUYEN=<slug> (dữ liệu ở truyen/<slug>/); không đặt thì là truyện ở gốc repo (Gió Ngược).
// Gói thể loại (STYLE/MOOD/AVOID) ở tools/ve-anh/goi/<goi>.mjs, tên gói lấy từ <R>/truyen.json → goi.
import { readFileSync, readdirSync, existsSync } from 'node:fs';
export const R = process.env.TRUYEN ? `truyen/${process.env.TRUYEN}` : '.';
const META = existsSync(`${R}/truyen.json`) ? JSON.parse(readFileSync(`${R}/truyen.json`, 'utf8')) : { slug: 'gio-nguoc', goi: 'murim-han' };
export const SLUG = META.slug;
export const { ROLE, STYLE, MOOD, AVOID, MAU } = await import(`./goi/${META.goi}.mjs`);
export const WORLD = JSON.parse(readFileSync(`${R}/world.json`, 'utf8'));
export const BIBLE = Object.fromEntries(readdirSync(`${R}/characters`).filter((id) => existsSync(`${R}/characters/${id}/bible.json`)).map((id) => [id, JSON.parse(readFileSync(`${R}/characters/${id}/bible.json`, 'utf8'))]));
// Đồ vật xuyên suốt (docs/quy-trinh/3-ve-anh.md): <R>/props/<id>.json (+ <id>.png = bản mẫu). Khung có cụm từ trong "match" → chèn mô tả + gửi kèm bản mẫu.
export const PROPS = existsSync(`${R}/props`) ? readdirSync(`${R}/props`).filter((f) => f.endsWith('.json')).map((f) => JSON.parse(readFileSync(`${R}/props/${f}`, 'utf8'))) : [];
export const propsOf = (p) => { const t = `${p.action_en} ${p.background_en}`.toLowerCase(); return PROPS.filter((v) => (v.match || []).some((m) => t.includes(m.toLowerCase()))); };
