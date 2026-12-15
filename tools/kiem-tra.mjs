// Kiểm tra nhất quán chữ trước khi build/deploy. Chạy: node tools/kiem-tra.mjs  (lỗi thì thoát mã 1)
// 1) từ cấm trong glossary._cam ở lời thoại + src/data/<truyện>.js · 2) người nói có trong characters/ hoặc danh sách vai phụ
// 3) bong bóng ≤ 20 chữ, khung ≤ 3 bong bóng · 4) CAST trên web khớp characters/<id>/bible.json
import { readFileSync, readdirSync, existsSync } from 'node:fs';
const G = JSON.parse(readFileSync('glossary.json', 'utf8')), CAM = G._cam || {};
const PHU = new Set(['', 'old', 'seller', 'grandma', 'all']); // vai phụ không có bible
const NV = readdirSync('characters').filter((d) => existsSync(`characters/${d}/bible.json`));
const loi = [], cam = (where, t) => { for (const [cu, moi] of Object.entries(CAM)) if (t.toLowerCase().includes(cu.toLowerCase())) loi.push(`${where}: "${cu}" → dùng "${moi}"`); };
for (const d of readdirSync('chapters').filter((d) => /^ch\d+$/.test(d)).sort()) {
  const s = JSON.parse(readFileSync(`chapters/${d}/script.json`, 'utf8'));
  cam(`${d} tên chương`, s.title);
  s.panels.forEach((p, i) => {
    const k = `${d}.${i + 1}`;
    if (p.dialogue.filter((x) => x.type !== 'narr').length > 3) loi.push(`${k}: quá 3 bong bóng`);
    for (const x of p.dialogue) {
      cam(k, x.text);
      if (!PHU.has(x.who || '') && !NV.includes(x.who)) loi.push(`${k}: người nói "${x.who}" không có trong characters/`);
      if (x.text.split(/\s+/).length > 20) loi.push(`${k}: bong bóng dài ${x.text.split(/\s+/).length} chữ (>20)`);
    }
  });
}
for (const f of readdirSync('src/data').filter((f) => f.endsWith('.js') && f !== 'index.js')) {
  const t = readFileSync(`src/data/${f}`, 'utf8'); cam(`src/data/${f}`, t.replace(/^\s*\/\/.*$/gm, ''));
  const ids = [...t.matchAll(/\{ id: '([a-z]+)'/g)].map((m) => m[1]);
  for (const id of ids) if (!NV.includes(id)) loi.push(`src/data/${f}: CAST "${id}" không có characters/${id}/bible.json`);
}
console.log(loi.length ? loi.join('\n') + `\n✗ ${loi.length} lỗi nhất quán` : '✓ chữ nhất quán');
process.exit(loi.length ? 1 : 0);
