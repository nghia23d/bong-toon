// Hậu kỳ + nén ảnh (docs/quy-trinh/3-ve-anh.md): chapters/chXX/out/NN.png → public/truyen/gio-nguoc/XX/NN.webp, ghi kích thước và màu nền chờ vào src/data/anh.json.
//   không thêm hạt nhiễu (16/12: hạt làm ảnh gai, nặng gấp 4) · mood E: giảm bão hòa · mood A, D: tăng tương phản, kéo vùng tối về gần đen · mood B, C: tăng nhẹ bão hòa · không làm mịn, không blur.
// Ảnh chung: bìa, ảnh chia sẻ, logo (tools/ve-anh/ref/), bản mẫu nhân vật (characters/<id>/default.png).
// Chạy: node tools/ve-anh/nen-anh.mjs   (thêm --lai để làm lại ảnh đã có; truyện khác: TRUYEN=<slug> node ...)
import { readdirSync, existsSync, mkdirSync, writeFileSync, readFileSync, statSync } from 'node:fs';
import sharp from 'sharp';
import { R, SLUG } from './khoi.mjs';
const P = R === '.' ? '' : R + '/', REF = R === '.' ? 'tools/ve-anh/ref' : `${R}/ref`, MAN = 'src/data/anh.json', W = 800, LAI = process.argv.includes('--lai');
const man = JSON.parse(readFileSync(MAN, 'utf8')), pad = (n) => String(n).padStart(2, '0');
const save = async (img, dst, q = 82) => { mkdirSync(`public${dst}`.replace(/\/[^/]+$/, ''), { recursive: true }); const i = await img.webp({ quality: q, effort: 6 }).toFile(`public${dst}`), d = (await sharp(`public${dst}`).stats()).dominant; man[dst] = [i.width, i.height, '#' + [d.r, d.g, d.b].map((v) => v.toString(16).padStart(2, '0')).join('')]; };
const MEM = existsSync(`${P}world.json`) && !!JSON.parse(readFileSync(`${P}world.json`, 'utf8')).anime?.may;
async function hauKy(src, mood) {
  const c = await sharp(src).metadata(), v = 4; // tranh cắt đôi từ một ảnh lớn hay dính 1–3 điểm trắng ở mép: gọt 4 điểm mỗi cạnh
  let img = sharp(await sharp(src).extract({ left: v, top: v, width: c.width - 2 * v, height: c.height - 2 * v }).toBuffer()).resize({ width: W });
  if (MEM && mood !== 'E') return img; // tranh anime mềm đã nâng sáng bằng sang.py: tăng tương phản nữa là tối và gắt lại
  if (mood === 'A' || mood === 'D') img = img.linear(1.1, -14); // tăng tương phản, vùng tối về gần đen
  if (mood === 'B' || mood === 'C') img = img.modulate({ saturation: 1.08 });
  if (mood === 'E') img = img.modulate({ saturation: 0.6 });
  return img;
}
// Dấu chìm mỗi khung tranh: HAI dấu logo + chữ "Nghĩa Toon", mỗi dấu rộng ~26% khung (211px), tâm hai dấu cách nhau ≥55% cạnh ngắn, độ đục 33%, vị trí ngẫu nhiên theo tên ảnh (cắt góc nào cũng còn dấu ở đâu đó; nén lại vẫn đúng chỗ cũ), có viền tối để nổi trên cả nền sáng lẫn tối. Logo ở tools/ve-anh/ref/logo.png (dùng chung mọi truyện).
const LG = (await sharp('tools/ve-anh/ref/logo.png').trim().resize({ width: 53 }).png().toBuffer()).toString('base64');
const LOGO = await sharp(Buffer.from(`<svg xmlns="http://www.w3.org/2000/svg" width="211" height="50" viewBox="0 0 168 40"><image href="data:image/png;base64,${LG}" width="40" height="40"/>
  <text x="46" y="28" font-family="Arial Rounded MT Bold, Helvetica, sans-serif" font-weight="700" font-size="20" fill="#fff" stroke="#17203D" stroke-width="3" paint-order="stroke" stroke-linejoin="round">Nghĩa Toon</text></svg>`))
  .ensureAlpha().composite([{ input: Buffer.from([255, 255, 255, Math.round(255 * 0.33)]), raw: { width: 1, height: 1, channels: 4 }, tile: true, blend: 'dest-in' }]).png().toBuffer();
const MAT = existsSync(`${P}mat.json`) ? JSON.parse(readFileSync(`${P}mat.json`, 'utf8')) : {}; // mặt nhân vật từng khung, do xuong/ne_mat.py dò
const vungNe = (p, khung) => [...(p.ne ? [[...p.ne, 1e6]] : []), ...(MAT[khung] || []).map((m) => [...m, 3e4]), ...(p.dialogue || []).map((t) => { const x = t.than ?? t.x ?? 50, y = t.y ?? 50, c = Math.max(11, 7 + Math.ceil((t.text || '').length / (t.type === 'narr' ? 36 : 19)) * 3.6 + (t.ten ? 3 : 0)); return y <= 6 ? [12, 0, 76, c + y, 1e4] : y >= 94 ? [12, 100 - c, 76, c, 1e4] : [Math.min(46, Math.max(0, x - 27)), y - c / 2 - 1, 54, c + 2, 1e4]; }) /* c: bề cao bong bóng ước theo số chữ, để dấu chìm không ló nửa dưới mép bóng */, ...(p.sfx || []).slice(0, 1).map((t) => [(t.x ?? 50) - 20, (t.y ?? 50) - 6, 40, 12, 1e4])];
const dau = async (img, ten, ne = []) => { const buf = await img.png().toBuffer(), m = await sharp(buf).metadata(), l = await sharp(LOGO).metadata(), g = 16;
  let h = 2166136261; for (const ch of ten) h = Math.imul(h ^ ch.charCodeAt(0), 16777619) >>> 0; // FNV-1a: số giả ngẫu nhiên cố định theo tên ảnh
  const rnd = () => (h = Math.imul(h ^ (h >>> 15), 2246822507) >>> 0, h); // chuỗi số tiếp theo, vẫn cố định theo tên ảnh
  const thap = m.height < m.width; // cận mắt, dải ngang: một dấu, sát mép trên hoặc dưới để không đè lên mắt
  const pos = () => ({ left: g + (rnd() % (m.width - l.width - 2 * g)), top: thap ? (rnd() % 2 ? g : m.height - l.height - g) : g + (rnd() % (m.height - l.height - 2 * g)) });
  // Né mặt nhân vật: trong 60 chỗ thử, lấy chỗ ít màu da và ít nét nhất (trời, tường, vải trơn; mặt trong bóng đêm không còn màu da nhưng vẫn nhiều nét); dấu thứ hai cách dấu đầu đủ xa (khung quá nhỏ thì lấy chỗ xa nhất)
  const { data, info } = await sharp(buf).removeAlpha().resize({ width: 100 }).raw().toBuffer({ resolveWithObject: true }), k = 100 / m.width;
  const da = (p) => { let c = 0; for (let y = p.top * k | 0; y < Math.min(info.height, (p.top + l.height) * k); y++) for (let x = p.left * k | 0; x < Math.min(100, (p.left + l.width) * k); x++) { const o = (y * 100 + x) * 3, r = data[o], g_ = data[o + 1], b_ = data[o + 2]; const o2 = o + (x < 99 ? 3 : 0), o3 = o + (y < info.height - 1 ? 300 : 0); if (r > 60 && r > g_ * 1.12 && g_ > b_ * 1.04 && r < b_ * 3) c++; if (Math.abs(g_ - data[o2 + 1]) + Math.abs(g_ - data[o3 + 1]) > 22) c++; } return c; };
  // vùng phải né [trái, trên, rộng, cao, phạt] theo %: `ne` trong script.json (chi tiết quan trọng) nặng nhất, rồi tới chỗ có lời dẫn, bong bóng (dấu chìm nằm dưới chữ thì ló ra nửa chữ, nhìn dơ)
  const de = (p) => ne.reduce((t, [x, y, w, h, phat]) => t + (p.left < (x + w) / 100 * m.width && p.left + l.width > x / 100 * m.width && p.top < (y + h) / 100 * m.height && p.top + l.height > y / 100 * m.height ? phat : 0), 0);
  const L = Array.from({ length: 60 }, pos).map((p) => ({ ...p, da: da(p) + de(p) })).sort((p, q) => p.da - q.da), a = L[0], xa = (p) => Math.hypot(p.left - a.left, p.top - a.top);
  const b = L.find((p) => xa(p) >= 0.55 * Math.min(m.width, m.height)) || L.reduce((p, q) => (xa(q) > xa(p) ? q : p));
  return sharp(buf).composite((thap ? [a] : [a, b]).map(({ left, top }) => ({ input: LOGO, left, top }))); };
let n = 0;
// Khung reuse có crop: cắt thẳng từ PNG gốc thành ảnh riêng <id>.webp (nét hơn phóng CSS, dấu chìm đúng cỡ). Web tự dùng ảnh này nếu có (src/data/index.js).
const NGUON = new Map(); // id khung → PNG gốc
for (const d of existsSync(`${P}chapters`) ? readdirSync(`${P}chapters`).filter((x) => /^ch\d\d$/.test(x)) : []) JSON.parse(readFileSync(`${P}chapters/${d}/script.json`, 'utf8')).panels.forEach((p, i) => NGUON.set(p.id, `${P}chapters/${d}/out/${p.image || pad(i + 1)}.png`));
const catRieng = (cr) => cr && cr.join() !== '0,0,100,100';
for (const d of existsSync(`${P}chapters`) ? readdirSync(`${P}chapters`).filter((x) => /^ch\d\d$/.test(x)).sort() : []) {
  const S = JSON.parse(readFileSync(`${P}chapters/${d}/script.json`, 'utf8'));
  for (const [i, p] of S.panels.entries()) {
    const im = p.image || pad(i + 1), src = `${P}chapters/${d}/out/${im}.png`, dst = `/truyen/${SLUG}/${d.slice(2)}/${im}.webp`; // tên ảnh: trường image, chưa có thì số thứ tự
    if (p.reuse && catRieng(p.reuse.crop)) { // crop riêng; làm lại khi đổi vùng cắt hoặc PNG gốc mới hơn
      const g = NGUON.get(p.reuse.from), cd = `/truyen/${SLUG}/${d.slice(2)}/${p.id}.webp`, key = p.reuse.crop.join();
      if (!g || !existsSync(g) || (man[cd]?.[3] === key && existsSync(`public${cd}`) && statSync(g).mtimeMs < statSync(`public${cd}`).mtimeMs && !LAI)) continue;
      const m = await sharp(g).metadata(), [x, y, w, h] = p.reuse.crop.map((v, j) => Math.round((v / 100) * (j % 2 ? m.height : m.width)));
      await save(await dau(await hauKy(await sharp(g).extract({ left: x, top: y, width: Math.min(w, m.width - x), height: Math.min(h, m.height - y) }).png().toBuffer(), p.mood), cd), cd); man[cd].push(key); n++; continue;
    }
    if (p.reuse || !existsSync(src) || (man[dst] && existsSync(`public${dst}`) && statSync(src).mtimeMs < statSync(`public${dst}`).mtimeMs && !LAI)) continue; // PNG vẽ lại (cùng tên) mới hơn webp thì làm lại
    await save(await dau(await hauKy(src, p.mood), dst, vungNe(p, `${+d.slice(2)}:${im}`)), dst); n++;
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
// Banner trang chủ: <REF>/banner-nen.png (nền) + banner-nv.png (nhân vật, nền trong suốt) → bn-nen, bn-nv và bản nhỏ -s cho điện thoại
const bnMoi = (f, d) => LAI || !man[d] || !existsSync(`public${d}`) || statSync(f).mtimeMs > statSync(`public${d}`).mtimeMs;
if (existsSync(`${REF}/banner-nv.png`) && existsSync(`${REF}/banner-nen.png`)) for (const [ten, w, q] of [['nen', 1536, 80], ['nen-s', 900, 76], ['nv', 1536, 84], ['nv-s', 1080, 80]]) {
  const src = `${REF}/banner-${ten.replace('-s', '')}.png`, dst = `/truyen/${SLUG}/bn-${ten}.webp`; if (ten === 'nv') { const { width: bw, height: bh } = await sharp(src).metadata(); if (Math.abs(bw / bh - 1.5) > .02) throw new Error(`${src} là ${bw}x${bh}: hình nhân vật banner phải ngang 3:2 (1536x1024), hình dọc sẽ bị web kéo bẹt`); } if (bnMoi(src, dst)) await save(sharp(src).resize({ width: w }), dst, q);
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
