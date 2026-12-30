// Khối dùng chung cho mọi script vẽ: chọn truyện, gói thể loại, dữ liệu thế giới và nhân vật.
// Truyện chọn bằng biến môi trường TRUYEN=<slug> (dữ liệu ở truyen/<slug>/); không đặt thì là truyện ở gốc repo (Ai Nhốt Gió?).
// Gói thể loại (STYLE/MOOD/AVOID) ở tools/ve-anh/goi/<goi>.mjs, tên gói lấy từ <R>/truyen.json → goi.
import { readFileSync, readdirSync, existsSync } from 'node:fs';
const T = process.env.TRUYEN;
export const R = T && T !== 'gio-nguoc' ? `truyen/${T}` : '.';
const META = existsSync(`${R}/truyen.json`) ? JSON.parse(readFileSync(`${R}/truyen.json`, 'utf8')) : { slug: 'gio-nguoc', goi: 'murim-han' };
export const SLUG = META.slug;
export const { ROLE, STYLE, MOOD, AVOID, MAU } = await import(`./goi/${META.goi}.mjs`);
export const WORLD = JSON.parse(readFileSync(`${R}/world.json`, 'utf8'));
export const BIBLE = Object.fromEntries(readdirSync(`${R}/characters`).filter((id) => existsSync(`${R}/characters/${id}/bible.json`)).map((id) => [id, JSON.parse(readFileSync(`${R}/characters/${id}/bible.json`, 'utf8'))]));
// Đồ vật xuyên suốt (docs/quy-trinh/3-ve-anh.md): <R>/props/<id>.json (+ <id>.png = bản mẫu). Khung có cụm từ trong "match" → chèn mô tả + gửi kèm bản mẫu.
export const PROPS = existsSync(`${R}/props`) ? readdirSync(`${R}/props`).filter((f) => f.endsWith('.json')).map((f) => JSON.parse(readFileSync(`${R}/props/${f}`, 'utf8'))) : [];
export const propsOf = (p) => { const t = `${p.action_en} ${p.background_en}`.toLowerCase(); return PROPS.filter((v) => (v.match || []).some((m) => t.includes(m.toLowerCase())) && !(v.khong || []).some((m) => t.includes(m.toLowerCase()))); };
// Ảnh mẫu bối cảnh: <R>/places/<id>.png cho địa điểm world.places có ≥ 2 chương và ≥ 4 khung; cảnh đêm (<id>-dem) dùng chung ảnh cảnh ngày nếu có.
const PL = WORLD.places || [];
export const placeOf = (p) => PL.find((x) => x.visual_en && (p.background_en || '').startsWith(x.visual_en.slice(0, 50))) || PL.find((x) => x.visual_en && x.id === p.place); // khung cận tự tả nền riêng vẫn được kèm ảnh mẫu nơi chốn theo trường place
// theo_chuong trong world.json: {"3:1-14": "cong-xanh-c3a", "1": "cong-xanh-la", "2-6": "cong-xanh-tro"} = chương đó (hoặc chỉ khung 1 tới 14 của chương 3) dùng ảnh nơi chốn khác: cây đổi mùa, cổng mở rộng dần
const trong = (so, k) => { const [a, z = a] = k.split('-').map(Number); return so >= a && so <= z; };
const theoChuong = (x, n, p) => { const b = PL.find((y) => y.id === x.id.replace(/-dem$/, '')), t = x.theo_chuong || b?.theo_chuong || {}; for (const [k, v] of Object.entries(t)) { const [c, kh] = k.split(':'); if (trong(n, c) && (!kh || trong(+(p?.id?.match(/-p(\d+)/)?.[1] || 0), kh)) && existsSync(`${R}/places/${v}.png`)) return `places/${v}.png`; } return null; };
export const placeImg = (x, p) => { const c = theoChuong(x, +process.argv[2], p); if (c) return c; const base = x.id.replace(/-dem$/, ''); return existsSync(`${R}/places/${base}.png`) ? `places/${base}.png` : existsSync(`${R}/places/${x.id}.png`) ? `places/${x.id}.png` : null; };
