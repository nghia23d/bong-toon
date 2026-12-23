// Gợi ý cách ghép đôi khung cho ve-cap.sh: hai khung chung một ảnh phải dùng chung ảnh mẫu (tổng không quá 5, tính cả mẫu nét).
// Chạy: TRUYEN=<slug> node tools/ve-anh/ghep-cap.mjs <chương> [số phiên]  → in các dòng CAP, mỗi dòng cho một phiên Codex
import { execFileSync } from 'node:child_process';
import { existsSync, readFileSync } from 'node:fs';
const n = +process.argv[2], phien = +(process.argv[3] || 4), R = process.env.TRUYEN ? `truyen/${process.env.TRUYEN}` : '.', dir = `${R}/chapters/ch${String(n).padStart(2, '0')}`;
const S = JSON.parse(readFileSync(`${dir}/script.json`, 'utf8')), ten = (p, i) => p.image || String(i + 1).padStart(2, '0');
const K = S.panels.map((p, i) => ({ t: ten(p, i), i, mood: p.mood, place: p.place, r: p.reuse })).filter((k) => !k.r && !existsSync(`${dir}/out/${k.t}.png`));
for (const k of K) k.refs = (execFileSync('node', ['tools/ve-anh/tao-prompt.mjs', String(n)], { env: { ...process.env, CAP: k.t, XEM: '0' }, maxBuffer: 1e8 }).toString().match(/^Refs: (.*)$/m)?.[1] || '').split(', ').filter((f) => f && f !== 'none' && !f.includes('/style/'));
// giá ghép: quá 4 mẫu thì mất mẫu nét, quá 5 thì mất mẫu thật; ưu tiên cùng nơi, cùng mood, gần nhau trong chương
const gia = (a, b) => { const u = new Set([...a.refs, ...b.refs]).size; return (u > 5 ? 40 * (u - 5) : u > 4 ? 6 : 0) + u + (a.place === b.place ? 0 : 3) + (a.mood === b.mood ? 0 : 1) + Math.abs(a.i - b.i) * 0.15; };
const LE = 9; // giá vẽ riêng một khung
let L = [...K]; const cap = (x) => { let t = 0; for (let j = 0; j < x.length; j += 2) t += x[j + 1] ? Math.min(gia(x[j], x[j + 1]), 2 * LE + 4) : LE; return t; };
let h = 7; const ng = (m) => (h = (h * 48271) % 2147483647) % m; let tot = cap(L);
if (L.length > 2) for (let v = 0, T = 6; v < 60000; v++, T *= 0.9999) { const a = ng(L.length), b = ng(L.length); if (a === b) continue; [L[a], L[b]] = [L[b], L[a]]; const c = cap(L); if (c <= tot || Math.exp((tot - c) / T) > ng(1e6) / 1e6) tot = c; else [L[a], L[b]] = [L[b], L[a]]; }
const C = []; for (let j = 0; j < L.length; j += 2) { const [a, b] = [L[j], L[j + 1]].sort((x, y) => (x?.i ?? 99) - (y?.i ?? 99)); if (!b) C.push([a]); else if (gia(a, b) > 2 * LE + 4) C.push([a], [b]); else C.push([a, b]); }
C.sort((a, b) => a[0].i - b[0].i); const m = Math.ceil(C.length / phien);
for (let j = 0; j < C.length; j += m) console.log(C.slice(j, j + m).map((c) => c.map((k) => k.t).join('+')).join(' '));
console.error(`${K.length} khung, ${C.length} ảnh; mẫu mỗi ảnh: ${C.map((c) => new Set(c.flatMap((k) => k.refs)).size).join(' ')}`);
