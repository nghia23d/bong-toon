// Kiểm tra nhất quán chữ trước khi build/deploy. Chạy: node tools/kiem-tra.mjs  (lỗi thì thoát mã 1)
// 1) từ cấm trong glossary._cam ở lời thoại + src/data/<truyện>.js · 2) người nói có trong characters/ hoặc danh sách vai phụ
// 3) bong bóng ≤ 20 chữ, khung ≤ 3 bong bóng · 4) CAST trên web khớp characters/<id>/bible.json
import { readFileSync, readdirSync, existsSync } from 'node:fs';
const loi = [], CAMS = {};
const truyen = ['.', ...(existsSync('truyen') ? readdirSync('truyen').filter((d) => existsSync(`truyen/${d}/truyen.json`)).map((d) => `truyen/${d}`) : [])];
const NV_ALL = new Set();
for (const R of truyen) {
  const P = R === '.' ? '' : R + '/', META = existsSync(`${P}truyen.json`) ? JSON.parse(readFileSync(`${P}truyen.json`, 'utf8')) : {};
  if (!existsSync(`${P}chapters`)) continue;
  const G = existsSync(`${P}glossary.json`) ? JSON.parse(readFileSync(`${P}glossary.json`, 'utf8')) : {}, CAM = G._cam || {};
  const PHU = new Set(['', 'old', 'seller', 'grandma', 'all', ...(META.extra_speakers || [])]); // vai phụ không có bible
  const NV = existsSync(`${P}characters`) ? readdirSync(`${P}characters`).filter((d) => existsSync(`${P}characters/${d}/bible.json`)) : [];
  NV.forEach((x) => NV_ALL.add(x));
  const cam = (where, t) => { for (const [cu, moi] of Object.entries(CAM)) if (t.toLowerCase().includes(cu.toLowerCase())) loi.push(`${where}: "${cu}" → dùng "${moi}"`); };
  for (const d of readdirSync(`${P}chapters`).filter((d) => /^ch\d+$/.test(d)).sort()) {
    const s = JSON.parse(readFileSync(`${P}chapters/${d}/script.json`, 'utf8')), tag = `${META.slug || 'gio-nguoc'} ${d}`;
    cam(`${tag} tên chương`, s.title);
    s.panels.forEach((p, i) => {
      const k = `${tag}.${i + 1}`;
      if (p.dialogue.filter((x) => x.type !== 'narr').length > 3) loi.push(`${k}: quá 3 bong bóng`);
      for (const x of p.dialogue) {
        cam(k, x.text);
        if (!PHU.has(x.who || '') && !NV.includes(x.who)) loi.push(`${k}: người nói "${x.who}" không có trong characters/`);
        if (x.text.split(/\s+/).length > 20) loi.push(`${k}: bong bóng dài ${x.text.split(/\s+/).length} chữ (>20)`);
      }
    });
  }
  CAMS[META.slug || 'gio-nguoc'] = cam;
}
for (const f of readdirSync('src/data').filter((f) => f.endsWith('.js') && f !== 'index.js')) {
  const t = readFileSync(`src/data/${f}`, 'utf8'); CAMS[f.replace('.js', '')]?.(`src/data/${f}`, t.replace(/^\s*\/\/.*$/gm, ''));
  const ids = [...t.matchAll(/\{ id: '([a-z]+)'/g)].map((m) => m[1]);
  for (const id of ids) if (!NV_ALL.has(id)) loi.push(`src/data/${f}: CAST "${id}" không có characters/${id}/bible.json`);
}
console.log(loi.length ? loi.join('\n') + `\n✗ ${loi.length} lỗi nhất quán` : '✓ chữ nhất quán');
process.exit(loi.length ? 1 : 0);
