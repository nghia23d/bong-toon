// Ảnh nhỏ cho web: ảnh đại diện chương (danh sách chương, bức tường tranh ở trang chủ) rộng 360px và bìa rộng 400px.
// Thẻ truyện chỉ hiện cỡ ~200px, ảnh gốc 800px làm trang nặng gấp 4 lần. Ảnh nhỏ cắt từ ảnh đã có dấu chìm trong public/, nên vẫn có dấu.
// Chạy tự động trước build (package.json "prebuild", scripts/deploy.sh); chỉ làm ảnh còn thiếu hoặc cũ hơn ảnh gốc.
// Ra: public/truyen/<slug>/<chương>/nho/<ảnh>.webp, public/truyen/<slug>/bia-nho.webp. src/data/index.js tự dùng nếu có file.
import { existsSync, mkdirSync, readdirSync, readFileSync, statSync } from 'node:fs';
import sharp from 'sharp';
const pad = (n) => String(n).padStart(2, '0'), ROOT = 'gio-nguoc';
const cu = (src, dst) => !existsSync(dst) || statSync(dst).mtimeMs < statSync(src).mtimeMs;
const lam = async (src, dst, w) => { if (!existsSync(src) || !cu(src, dst)) return 0; mkdirSync(dst.replace(/\/[^/]+$/, ''), { recursive: true }); await sharp(src).resize({ width: w, withoutEnlargement: true }).webp({ quality: 72, effort: 5 }).toFile(dst); return 1; };
let n = 0;
for (const f of readdirSync('src/data').filter((f) => f.endsWith('.json') && f !== 'anh.json')) {
  const s = JSON.parse(readFileSync(`src/data/${f}`, 'utf8')); if (!s.slug || s.draft) continue;
  const P = `public/truyen/${s.slug}`, dir = s.slug === ROOT ? 'chapters' : `truyen/${s.slug}/chapters`;
  n += await lam(`${P}/bia.webp`, `${P}/bia-nho.webp`, 400);
  if (!existsSync(dir)) continue;
  for (const d of readdirSync(dir).filter((d) => /^ch\d+$/.test(d) && existsSync(`${dir}/${d}/script.json`))) {
    const c = JSON.parse(readFileSync(`${dir}/${d}/script.json`, 'utf8')); if (s.ra && c.n > s.ra) continue;
    const ims = c.panels.map((p, i) => (p.reuse ? null : p.image || pad(i + 1))).filter(Boolean); // cùng cách đặt tên ảnh với src/data/index.js
    for (const im of new Set([c.thumb, ims[0], ims[1]].filter(Boolean))) n += await lam(`${P}/${pad(c.n)}/${im}.webp`, `${P}/${pad(c.n)}/nho/${im}.webp`, 360);
  }
}
console.log(`anh-nho: ${n} ảnh nhỏ mới`);
