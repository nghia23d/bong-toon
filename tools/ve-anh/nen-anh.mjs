// Nén ảnh Codex vẽ (PNG trong tools/ve-anh/out/) sang WebP trong public/ và ghi kích thước vào src/data/anh.json.
// Chạy: node tools/ve-anh/nen-anh.mjs            → nén mọi khung đã có + ảnh chung (bìa, logo, nhân vật)
// Khung: out/<chương 2 số>/<khung 2 số>.png → public/truyen/gio-nguoc/<chương>/<khung>.webp (rộng 1000px, đủ nét cho dải 800px trên màn hình 2x).
import { readdirSync, existsSync, mkdirSync, writeFileSync, readFileSync } from 'node:fs';
import sharp from 'sharp';
const SLUG = 'gio-nguoc', OUT = 'tools/ve-anh/out', REF = 'tools/ve-anh/ref', PUB = `public/truyen/${SLUG}`, MAN = 'src/data/anh.json';
const man = JSON.parse(readFileSync(MAN, 'utf8'));
const put = async (img, dst, opt = { quality: 80 }) => { mkdirSync(`public${dst}`.replace(/\/[^/]+$/, ''), { recursive: true }); const i = await img.webp(opt).toFile(`public${dst}`), d = (await sharp(`public${dst}`).stats()).dominant; man[dst] = [i.width, i.height, '#' + [d.r, d.g, d.b].map((v) => v.toString(16).padStart(2, '0')).join('')]; return i; }; // màu chủ đạo: nền chờ của khung khi ảnh chưa tải xong

// Khung truyện
let n = 0;
for (const ch of existsSync(OUT) ? readdirSync(OUT).filter((d) => /^\d\d$/.test(d)) : []) for (const f of readdirSync(`${OUT}/${ch}`).filter((x) => /^\d\d\.png$/.test(x))) {
  const dst = `/truyen/${SLUG}/${ch}/${f.replace('.png', '.webp')}`; if (man[dst] && existsSync(`public${dst}`) && !process.argv.includes('--lai')) continue;
  await put(sharp(`${OUT}/${ch}/${f}`).resize({ width: 1000 }), dst, { quality: 78 }); n++;
}

// Ảnh chung, lấy từ bản mẫu trong ref/: bìa, ảnh chia sẻ, logo, bản mẫu cả nhóm và ảnh riêng từng nhân vật (cắt từ bản mẫu, mỗi người một phần ba chiều ngang)
if (existsSync(`${REF}/bia.png`)) {
  await put(sharp(`${REF}/bia.png`).resize({ width: 800 }), `/truyen/${SLUG}/bia.webp`, { quality: 82 });
  await sharp(`${REF}/bia.png`).resize(1200, 630, { fit: 'cover', position: 'attention' }).jpeg({ quality: 82 }).toFile('public/assets/og.jpg');
}
if (existsSync(`${REF}/logo.png`)) { await sharp(`${REF}/logo.png`).trim().resize(256, 256, { fit: 'contain', background: '#0000' }).webp({ quality: 90 }).toFile('public/assets/logo.webp'); await sharp(`${REF}/logo.png`).trim().resize(150, 150, { fit: 'contain', background: '#0000' }).extend({ top: 15, bottom: 15, left: 15, right: 15, background: '#fff' }).flatten({ background: '#fff' }).png().toFile('public/assets/logo-180.png'); }
if (existsSync(`${REF}/sheet-a.png`)) await put(sharp(`${REF}/sheet-a.png`).resize({ width: 1500 }), `/truyen/${SLUG}/nv/sheet.webp`);
// sheet-mat.png: 6 chân dung cận, 2 hàng × 3 cột theo thứ tự dưới đây
if (existsSync(`${REF}/sheet-mat.png`)) { const m = await sharp(`${REF}/sheet-mat.png`).metadata(), w = Math.floor(m.width / 3), h = Math.floor(m.height / 2);
  for (const [k, id] of ['vy', 'khoa', 'sam', 'batu', 'tran', 'loc'].entries()) await put(sharp(`${REF}/sheet-mat.png`).extract({ left: w * (k % 3), top: h * Math.floor(k / 3), width: w, height: h }).resize({ width: 480 }), `/truyen/${SLUG}/nv/${id}.webp`, { quality: 82 }); }

writeFileSync(MAN, JSON.stringify(Object.fromEntries(Object.entries(man).sort()), null, 0) + '\n');
console.log(`nen-anh: ${n} khung mới, ${Object.keys(man).length} ảnh trong anh.json`);
