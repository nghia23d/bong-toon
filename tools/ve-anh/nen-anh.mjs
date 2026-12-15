// Hậu kỳ + nén ảnh (docs/quy-trinh/3-ve-anh.md): chapters/chXX/out/NN.png → public/truyen/gio-nguoc/XX/NN.webp, ghi kích thước và màu nền chờ vào src/data/anh.json.
//   grain đơn sắc ~5% (mood E: ~12% và giảm bão hòa) · mood A, D: tăng tương phản, kéo vùng tối về gần đen · mood B, C: tăng nhẹ bão hòa · không làm mịn, không blur.
// Ảnh chung: bìa, ảnh chia sẻ, logo (tools/ve-anh/ref/), bản mẫu nhân vật (characters/<id>/default.png).
// Chạy: node tools/ve-anh/nen-anh.mjs   (thêm --lai để làm lại ảnh đã có; truyện khác: TRUYEN=<slug> node ...)
import { readdirSync, existsSync, mkdirSync, writeFileSync, readFileSync, statSync } from 'node:fs';
import sharp from 'sharp';
import { R, SLUG } from './khoi.mjs';
const P = R === '.' ? '' : R + '/', REF = R === '.' ? 'tools/ve-anh/ref' : `${R}/ref`, MAN = 'src/data/anh.json', W = 800, LAI = process.argv.includes('--lai');
const man = JSON.parse(readFileSync(MAN, 'utf8')), pad = (n) => String(n).padStart(2, '0');
const save = async (img, dst, q = 85) => { mkdirSync(`public${dst}`.replace(/\/[^/]+$/, ''), { recursive: true }); const i = await img.webp({ quality: q }).toFile(`public${dst}`), d = (await sharp(`public${dst}`).stats()).dominant; man[dst] = [i.width, i.height, '#' + [d.r, d.g, d.b].map((v) => v.toString(16).padStart(2, '0')).join('')]; };
const grain = async (w, h, sigma) => sharp({ create: { width: w, height: h, channels: 3, background: '#808080', noise: { type: 'gaussian', mean: 128, sigma } } }).greyscale().png().toBuffer();
async function hauKy(src, mood) {
  let img = sharp(src).resize({ width: W });
  if (mood === 'A' || mood === 'D') img = img.linear(1.1, -14); // tăng tương phản, vùng tối về gần đen
  if (mood === 'B' || mood === 'C') img = img.modulate({ saturation: 1.08 });
  if (mood === 'E') img = img.modulate({ saturation: 0.6 });
  const buf = await img.toBuffer(), m = await sharp(buf).metadata();
  return sharp(buf).composite([{ input: await grain(m.width, m.height, mood === 'E' ? 30 : 12), blend: 'soft-light' }]);
}
let n = 0;
for (const d of existsSync(`${P}chapters`) ? readdirSync(`${P}chapters`).filter((x) => /^ch\d\d$/.test(x)).sort() : []) {
  const S = JSON.parse(readFileSync(`${P}chapters/${d}/script.json`, 'utf8'));
  for (const [i, p] of S.panels.entries()) {
    const im = p.image || pad(i + 1), src = `${P}chapters/${d}/out/${im}.png`, dst = `/truyen/${SLUG}/${d.slice(2)}/${im}.webp`; // tên ảnh: trường image, chưa có thì số thứ tự
    if (p.reuse || !existsSync(src) || (man[dst] && existsSync(`public${dst}`) && !LAI)) continue;
    await save(await hauKy(src, p.mood), dst); n++;
  }
}
if (existsSync(`${REF}/bia.png`) && (LAI || !man[`/truyen/${SLUG}/bia.webp`] || statSync(`${REF}/bia.png`).mtimeMs > statSync(`public/truyen/${SLUG}/bia.webp`).mtimeMs)) {
  await save(await hauKy(`${REF}/bia.png`, 'A'), `/truyen/${SLUG}/bia.webp`);
  if (R === '.') await sharp(`${REF}/bia.png`).resize(1200, 630, { fit: 'cover', position: 'attention' }).jpeg({ quality: 82 }).toFile('public/assets/og.jpg'); // ảnh chia sẻ chung của web lấy từ truyện đầu
}
if (R === '.' && existsSync(`${REF}/logo.png`) && !existsSync('public/assets/logo.webp')) { await sharp(`${REF}/logo.png`).trim().resize(256, 256, { fit: 'contain', background: '#0000' }).webp({ quality: 90 }).toFile('public/assets/logo.webp'); await sharp(`${REF}/logo.png`).trim().resize(150, 150, { fit: 'contain', background: '#0000' }).extend({ top: 15, bottom: 15, left: 15, right: 15, background: '#fff' }).flatten({ background: '#fff' }).png().toFile('public/assets/logo-180.png'); }
for (const id of readdirSync(`${P}characters`).filter((x) => existsSync(`${P}characters/${x}/default.png`))) {
  const dst = `/truyen/${SLUG}/nv/${id}-sheet.webp`; if (man[dst] && !LAI) continue;
  await save(sharp(`${P}characters/${id}/default.png`).resize({ width: 1400 }), dst, 82);
}
// Chân dung nhân vật (characters/<id>/portrait.png, vẽ bằng ve-bia.mjs) → nv/<id>.webp dùng cho thẻ và hồ sơ nhân vật
for (const id of readdirSync(`${P}characters`).filter((x) => existsSync(`${P}characters/${x}/portrait.png`))) {
  const dst = `/truyen/${SLUG}/nv/${id}.webp`, src = `${P}characters/${id}/portrait.png`;
  if (man[dst] && !LAI && statSync(src).mtimeMs < statSync(`public${dst}`).mtimeMs) continue;
  await save(sharp(src).resize({ width: 600 }), dst, 84);
}
// Ảnh nhân vật cắt nền (characters/_cutout/<id>.png) cho giao diện: giữ nền trong suốt
for (const f of existsSync(`${P}characters/_cutout`) ? readdirSync(`${P}characters/_cutout`).filter((x) => x.endsWith('.png')) : []) {
  const dst = `/truyen/${SLUG}/nv/${f.replace('.png', '')}-cut.webp`; if (man[dst] && !LAI) continue;
  mkdirSync(`public/truyen/${SLUG}/nv`, { recursive: true }); const i = await sharp(`${P}characters/_cutout/${f}`).trim().resize({ height: 1100, withoutEnlargement: true }).webp({ quality: 84, alphaQuality: 90 }).toFile(`public${dst}`); man[dst] = [i.width, i.height, 'transparent'];
}
writeFileSync(MAN, JSON.stringify(Object.fromEntries(Object.entries(man).sort())) + '\n');
console.log(`nen-anh: ${n} khung mới, ${Object.keys(man).length} ảnh trong anh.json`);
