// Đếm khung chưa có PNG gốc của mọi truyện. Chạy từ gốc repo: node tools/ve-anh/con-thieu.mjs
import { existsSync, readdirSync, readFileSync } from 'node:fs';
for (const R of ['.', ...readdirSync('truyen').map((s) => `truyen/${s}`)]) {
  if (!existsSync(`${R}/chapters`)) continue;
  const thieu = [];
  let tong = 0;
  for (const ch of readdirSync(`${R}/chapters`).filter((c) => c.startsWith('ch')).sort()) {
    JSON.parse(readFileSync(`${R}/chapters/${ch}/script.json`, 'utf8')).panels.forEach((p, i) => {
      if (p.reuse) return;
      const ten = p.image || String(i + 1).padStart(2, '0');
      tong++;
      if (!existsSync(`${R}/chapters/${ch}/out/${ten}.png`)) thieu.push(`${ch}/${ten}`);
    });
  }
  console.log(`${R === '.' ? 'gio-nguoc' : R.slice(7)}: ${tong - thieu.length}/${tong}${thieu.length ? ` · thiếu ${thieu.slice(0, 8).join(', ')}${thieu.length > 8 ? '…' : ''}` : ''}`);
}
