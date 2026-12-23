// Soát lỗi TRƯỚC khi vẽ (không tốn credit Codex). Lỗi đã từng làm phí cả phiên vẽ: nhân vật thiếu hồ sơ/bản mẫu, phiên bản trang phục
// không có hoặc ghi lẫn chương ("from ch2 ..."), đồ vật/bối cảnh thiếu ảnh mẫu, đường dẫn tham chiếu không tồn tại, prompt lỗi.
// Chạy: TRUYEN=<slug> node tools/ve-anh/kiem-ve.mjs [chương ...]   → in lỗi, thoát mã 1 nếu có lỗi chặn.
import { existsSync, readdirSync, readFileSync } from 'node:fs';
import { execFileSync } from 'node:child_process';
import { BIBLE, R } from './khoi.mjs';
const RR = R === '.' ? '' : R + '/', pad = (x) => String(x).padStart(2, '0');
const chs = process.argv.slice(2).length ? process.argv.slice(2).map(Number) : readdirSync(`${R}/chapters`).filter((c) => /^ch\d+$/.test(c)).map((c) => +c.slice(2));
const loi = [], nhac = [];
for (const [id, b] of Object.entries(BIBLE)) {
  if (!existsSync(`${RR}characters/${id}/default.png`)) loi.push(`${id}: thiếu bản mẫu characters/${id}/default.png`);
  for (const [v, t] of Object.entries(b.versions || {})) if (/\b(from|until|after|before)\s+ch\s*\d/i.test(t.replace(/^[^:]*:/, ''))) loi.push(`${id}.versions.${v}: mô tả ghi lẫn chương ("${t.match(/\b(from|until|after|before)\s+ch\s*\d+[^,;.]*/i)[0]}") → tách thành phiên bản riêng`);
}
for (const n of chs) {
  const f = `${RR}chapters/ch${pad(n)}/script.json`; if (!existsSync(f)) continue;
  const S = JSON.parse(readFileSync(f, 'utf8'));
  for (const [i, p] of S.panels.entries()) {
    if (p.reuse) continue; const k = `ch${pad(n)}.${p.image || pad(i + 1)}`;
    for (const c of p.cast) {
      if (!BIBLE[c.id]) loi.push(`${k}: nhân vật "${c.id}" không có hồ sơ characters/${c.id}/bible.json`);
      else if (c.version && !BIBLE[c.id].versions?.[c.version]) loi.push(`${k}: ${c.id} dùng phiên bản "${c.version}" không có trong hồ sơ`);
    }
  }
  try { // prompt phải chạy được và mọi đường dẫn Refs phải tồn tại
    const out = execFileSync('node', ['tools/ve-anh/tao-prompt.mjs', String(n)], { env: { ...process.env, LO: '999' }, encoding: 'utf8' });
    for (const line of out.split('\n').filter((l) => l.startsWith('Refs:'))) for (const r of line.slice(5).split(',').map((s) => s.trim()).filter((s) => s && s !== 'none'))
      if (!r.startsWith('/') || !existsSync(r)) loi.push(`ch${pad(n)}: đường dẫn tham chiếu hỏng ${r}`);
  } catch (e) { loi.push(`ch${pad(n)}: tao-prompt.mjs lỗi: ${String(e.stderr || e.message).split('\n')[0]}`); }
}
// ảnh mẫu đồ vật/bối cảnh còn thiếu (chỉ những cái ve-vat.mjs sẽ vẽ: địa điểm ≥ 2 chương, ≥ 4 khung)
for (const l of execFileSync('node', ['tools/ve-anh/ve-vat.mjs'], { env: { ...process.env, LO: '999' }, encoding: 'utf8' }).split('\n')) { const m = l.match(/^- (PROP SHEET|PLACE REFERENCE) → (\S+):/); if (m) nhac.push(m[2]); }
// nhân vật có TÊN viết hoa trong action_en (vd "MANH, a stocky guard...") xuất hiện ở ≥ 2 chương mà không có hồ sơ → mỗi chương AI vẽ một người khác
{ const biet = new Set(['LEFT', 'RIGHT'].concat(Object.values(BIBLE).flatMap((b) => b.appearance_en.split(' is ')[0].match(/\b[A-Z]{3,}\b/g) || [])));
  const o = {}; for (const c of readdirSync(`${R}/chapters`).filter((c) => /^ch\d+$/.test(c))) { const f = `${RR}chapters/${c}/script.json`; if (!existsSync(f)) continue;
    for (const p of JSON.parse(readFileSync(f, 'utf8')).panels) for (const m of p.action_en.matchAll(/\b([A-Z]{3,}(?: [A-Z]{3,})?)(?:'S)?, an? /g)) if (!m[1].split(' ').some((w) => biet.has(w))) (o[m[1]] ||= new Set()).add(c); }
  for (const [nm, s] of Object.entries(o)) if (s.size >= 2) loi.push(`nhân vật "${nm}" có ở ${s.size} chương (${[...s].join(',')}) mà chưa có hồ sơ characters/<id>/bible.json → tạo hồ sơ + thêm vào cast`); }
const gom = (a) => [...new Set(a)];
if (nhac.length) console.log(`NHẮC: còn ${nhac.length} ảnh mẫu chưa vẽ (chạy tools/ve-anh/ve-vat.sh trước): ${nhac.map((f) => f.split('/').slice(-2).join('/')).join(', ')}`);
if (loi.length) { console.log(`LỖI CHẶN (${gom(loi).length}), sửa trước khi vẽ:\n- ${gom(loi).join('\n- ')}`); process.exit(1); }
console.log(`OK: ${R} chương ${chs.join(',')} sẵn sàng vẽ`);
