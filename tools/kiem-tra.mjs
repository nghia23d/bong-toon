// Kiểm tra nhất quán chữ trước khi build/deploy. Chạy: node tools/kiem-tra.mjs  (lỗi thì thoát mã 1)
// 1) từ cấm trong glossary._cam ở lời thoại + src/data/<truyện>.json · 2) người nói có trong characters/ hoặc danh sách vai phụ
// 3) bong bóng ≤ 20 chữ, khung ≤ 3 bong bóng · 4) cast trên web (src/data/<slug>.json) có characters/<id>/bible.json và chân dung nv/<id>.webp
// 5) script.json đúng khuôn (sửa bằng Pages CMS có thể làm hỏng: thiếu mảng, reuse rỗng, loại bong bóng lạ)
import { readFileSync, readdirSync, existsSync } from 'node:fs';
const loi = [], CAMS = {};
const truyen = ['.', ...(existsSync('truyen') ? readdirSync('truyen').filter((d) => existsSync(`truyen/${d}/truyen.json`)).map((d) => `truyen/${d}`) : [])];
const THE_LOAI = ['Hành động', 'Bí ẩn', 'Tình cảm', 'Cổ trang', 'Kỳ ảo', 'Hài hước'];
const NV_ALL = new Set(), TYPES = ['say', 'shout', 'yell', 'inner', 'narr', 'sms', 'card', 'vong'];
for (const R of truyen) {
  const P = R === '.' ? '' : R + '/', META = existsSync(`${P}truyen.json`) ? JSON.parse(readFileSync(`${P}truyen.json`, 'utf8')) : {};
  if (!existsSync(`${P}chapters`)) continue;
  const G = existsSync(`${P}glossary.json`) ? JSON.parse(readFileSync(`${P}glossary.json`, 'utf8')) : {}, CAM = G._cam || {};
  const PHU = new Set(['', 'old', 'seller', 'grandma', 'all', ...(META.extra_speakers || [])]); // vai phụ không có bible
  const NV = existsSync(`${P}characters`) ? readdirSync(`${P}characters`).filter((d) => existsSync(`${P}characters/${d}/bible.json`)) : [];
  NV.forEach((x) => NV_ALL.add(x));
  const cam = (where, t) => { for (const [cu, moi] of Object.entries(CAM)) if (t.toLowerCase().includes(cu.toLowerCase())) loi.push(`${where}: "${cu}" → dùng "${moi}"`); };
  const ALL = new Map(readdirSync(`${P}chapters`).filter((d) => /^ch\d+$/.test(d)).flatMap((d) => JSON.parse(readFileSync(`${P}chapters/${d}/script.json`, 'utf8')).panels.map((p) => [p.id, p])));
  for (const d of readdirSync(`${P}chapters`).filter((d) => /^ch\d+$/.test(d)).sort()) {
    const s = JSON.parse(readFileSync(`${P}chapters/${d}/script.json`, 'utf8')), tag = `${META.slug || 'gio-nguoc'} ${d}`;
    cam(`${tag} tên chương`, s.title); if (s.hook) cam(`${tag} câu móc`, s.hook);
    if (!Number.isInteger(s.n) || typeof s.title !== 'string' || !Array.isArray(s.panels)) { loi.push(`${tag}: thiếu n / title / panels`); continue; }
    const ims = s.panels.filter((p) => !p.reuse).map((p) => p.image);
    ims.forEach((im, j) => { if (!im) loi.push(`${tag}: khung vẽ thiếu trường image`); else if (ims.indexOf(im) !== j) loi.push(`${tag}: trùng tên ảnh "${im}"`); });
    s.panels.forEach((p, i) => {
      const k = `${tag}.${i + 1}`;
      if (p.reuse) { const src = ALL.get(p.reuse.from); if (!src) loi.push(`${k}: reuse trỏ tới "${p.reuse.from}" không có`); else if (src.reuse) loi.push(`${k}: reuse trỏ tới khung cũng là reuse`); }
      if (!['cast', 'dialogue', 'sfx'].every((f) => Array.isArray(p[f]))) { loi.push(`${k}: cast / dialogue / sfx phải là mảng`); return; }
      if (!['short', 'mid', 'long'].includes(p.gap_after)) loi.push(`${k}: gap_after "${p.gap_after}" (chỉ short / mid / long)`);
      if (p.reuse != null && !(typeof p.reuse.from === 'string' && Array.isArray(p.reuse.crop) && p.reuse.crop.length === 4)) loi.push(`${k}: reuse phải là null hoặc { from, crop: [x, y, w, h] }`);
      if (p.dialogue.filter((x) => x.type !== 'narr').length > 3) loi.push(`${k}: quá 3 bong bóng`);
      for (const x of p.dialogue) {
        if (!TYPES.includes(x.type) || typeof x.text !== 'string' || !(x.x >= 0 && x.x <= 100 && x.y >= 0 && x.y <= 100)) { loi.push(`${k}: bong bóng sai khuôn (type ${TYPES.join('/')}, x/y 0–100)`); continue; }
        cam(k, x.text);
        if (!PHU.has(x.who || '') && !NV.includes(x.who)) loi.push(`${k}: người nói "${x.who}" không có trong characters/`);
        if (x.text.split(/\s+/).length > 20) loi.push(`${k}: bong bóng dài ${x.text.split(/\s+/).length} chữ (>20)`);
      }
    });
  }
  CAMS[META.slug || 'gio-nguoc'] = cam;
}
// thông tin truyện trên web: src/data/<slug>.json (từ cấm ở mọi chữ, id nhân vật trong cast)
for (const f of readdirSync('src/data').filter((f) => f.endsWith('.json') && f !== 'anh.json')) {
  const t = readFileSync(`src/data/${f}`, 'utf8'), d = JSON.parse(t); CAMS[d.slug]?.(`src/data/${f}`, t);
  for (const g of d.genres || []) if (!THE_LOAI.includes(g)) loi.push(`src/data/${f}: thể loại "${g}" ngoài sáu nhãn chung, ghi vào tuKhoa`);
  const ids = (d.cast || []).map((c) => c.id);
  for (const id of ids) if (!NV_ALL.has(id)) loi.push(`src/data/${f}: CAST "${id}" không có characters/${id}/bible.json`);
  if (!d.draft && !existsSync(`public/truyen/${d.slug}/bia.webp`)) loi.push(`src/data/${f}: thiếu bìa bia.webp, web sẽ lấy tạm một khung trong chương (vẽ ref/bia.png, hoặc ghép bằng ghep-bia.py, rồi chạy nen-anh.mjs)`);
  if (!d.draft) for (const id of ids) if (!existsSync(`public/truyen/${d.slug}/nv/${id}.webp`)) loi.push(`src/data/${f}: "${id}" thiếu chân dung nv/${id}.webp, hồ sơ nhân vật sẽ hiện chữ cái (cắt bằng cat-chan-dung.py rồi chạy nen-anh.mjs)`);
}
console.log(loi.length ? loi.join('\n') + `\n✗ ${loi.length} lỗi nhất quán` : '✓ chữ nhất quán');
process.exit(loi.length ? 1 : 0);
