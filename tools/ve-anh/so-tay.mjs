// Trang sổ tay viết tay (manh mối, sơ đồ) dựng bằng code, không tốn lượt vẽ. Dùng khi người đọc thử kêu manh mối dồn nhanh.
// TRUYEN=<slug> node tools/ve-anh/so-tay.mjs [ch02-p24 …]   đọc truyen/<slug>/so-tay.json, ghi thẳng ra chapters/chNN/out/KK.png (1024×1380)
// RA=<thư mục> thì ghi ra đó để xem thử, không đụng tới truyện.
//   { "ch02-p24": { "tieuDe": "Sổ tay của An", "dong": [["kinh","Trưa thứ Năm: …"], ["dongho","…"]] } }        hình nhỏ có sẵn: xem HINH
//   { "ch03-p10": { "tieuDe": "Cái bẫy", "soDo": "<svg…>" } }   sơ đồ riêng: nội dung SVG khung 860×1060, chữ dùng class "c"
// Chữ in đậm đỏ: bọc trong *dấu sao*.
import { createRequire } from 'node:module'; import { homedir } from 'node:os'; import fs from 'node:fs'; import path from 'node:path';
const { chromium } = createRequire(`${homedir()}/pt-coach/`)('playwright-core');   // cùng cách mở Chrome với doc-thu.mjs
const T = process.env.TRUYEN, RA = process.env.RA, D = `truyen/${T}/`, K = JSON.parse(fs.readFileSync(D + 'so-tay.json')), f = fs.readFileSync('tools/ve-anh/font/PatrickHand-Regular.ttf').toString('base64');
const HINH = {
  kinh: '<circle cx="34" cy="62" r="24"/><circle cx="92" cy="62" r="24"/><path d="M58 56q5-7 10 0M10 58L2 40M116 58l8-18M34 62l-12-13M34 62l13-10M34 62l-2 20"/>',
  kinhvuong: '<rect x="8" y="42" width="48" height="38" rx="6"/><rect x="70" y="42" width="48" height="38" rx="6"/><path d="M56 56h14M8 52L0 38M118 52l8-14"/>',
  thang: '<path d="M40 8L22 120M88 8l18 112M38 26h52M35 48h58M31 72h65M27 98h74"/><path d="M14 122h22M94 122h24" stroke="#7a4b22" stroke-width="10"/>',
  dongho: '<circle cx="63" cy="64" r="50"/><path d="M63 64V32M63 64H34M63 18v7M63 103v7M17 64h7M102 64h7"/>',
  khuc: '<path d="M4 16h118M4 34h118"/><path d="M64 34q-16 16-2 30t-4 32" stroke="#8b9a98"/>',
  chi: '<path d="M4 16h118M4 34h118"/><path d="M64 34q-16 16-2 30t-4 32" stroke="#c22a26"/><path d="M92 118q-12-14 0-26t0-26" stroke="#8b9a98"/>',
  nguoi: '<circle cx="63" cy="40" r="24"/><path d="M18 118q6-46 45-46t45 46"/>',
  hoi: '<path d="M38 42q0-28 26-28t26 26q0 18-24 28v18"/><circle cx="66" cy="108" r="4" fill="#1f3b3a"/>',
  giay: '<path d="M10 84q2-34 8-40 22 22 46 24 40 2 48 28v10H12z"/><path d="M92 72l16 14M100 66l14 14" stroke="#c22a26"/>',
  thuoc: '<rect x="16" y="46" width="94" height="58" rx="10"/><path d="M16 66h94M44 84h.1M64 84h.1" stroke-width="14"/><circle cx="86" cy="84" r="6"/>',
  ve: '<path d="M8 40h110v18q-10 6 0 14v22H8V72q10-8 0-14z"/><path d="M84 52l4 9 10 1-7 7 2 10-9-5-9 5 2-10-7-7 10-1z" fill="#c22a26" stroke="#c22a26"/>',
  loa: '<path d="M14 50h22l46-28v84L36 78H14zM96 46q16 18 0 36M106 34q26 30 0 60"/>',
  chia: '<circle cx="34" cy="64" r="22"/><path d="M56 64h64M96 64v20M112 64v16"/>',
};
const chu = s => s.replace(/\*(.+?)\*/g, '<b>$1</b>');
const trang = k => `<meta charset="utf8"><style>@font-face{font-family:T;src:url(data:font/ttf;base64,${f})}*{box-sizing:border-box;margin:0}
body{width:1024px;height:1380px;overflow:hidden;position:relative;font-family:T;color:#1f3b3a;background:radial-gradient(circle at 88% -6%,#f0b860 0,#a8743a 16%,#3b3a2f 36%,#10302f 62%,#0b2423 100%)}
.bong,.g{position:absolute;left:62px;top:62px;width:900px;height:1256px;transform:rotate(-1.3deg);border-radius:10px}.bong{background:#061716;transform:translate(16px,20px) rotate(-1.3deg)}
.g{background:repeating-linear-gradient(#f6ead2 0 60px,#d9d2bb 60px 63px);border:7px solid #14211f;padding:44px 44px 30px 104px}.g:before{content:"";position:absolute;left:78px;top:0;bottom:0;width:4px;background:#d98b7f}
.lo{position:absolute;left:26px;width:30px;height:30px;border-radius:50%;background:#14302f;border:5px solid #14211f}.day{position:absolute;left:0;top:0;overflow:visible}
h1{font-size:92px;font-weight:400;line-height:1;color:#14302f}.gach{display:block;margin:-4px 0 ${k.soDo ? 6 : 26}px}
.d{display:flex;gap:28px;align-items:center;min-height:${k.cao || 176}px}.d svg{flex:0 0 132px;fill:none;stroke:#1f3b3a;stroke-width:6;stroke-linecap:round;stroke-linejoin:round;filter:url(#r)}.d p{font-size:${k.co || 56}px;line-height:1.12}b,.do{font-weight:400;color:#c22a26;fill:#c22a26}
.so{fill:none;stroke:#1f3b3a;stroke-width:6;stroke-linecap:round;stroke-linejoin:round}.c{font-family:T;fill:#1f3b3a;stroke:none}.c.do{fill:#c22a26}</style>
<svg width="0" height="0" style="position:absolute"><filter id="r"><feTurbulence baseFrequency=".018" numOctaves="2" seed="4"/><feDisplacementMap in="SourceGraphic" scale="5"/></filter></svg>
<div class="bong"></div><div class="g">${[90, 330, 570, 810, 1050].map(y => `<i class="lo" style="top:${y}px"></i>`).join('')}
<svg class="day" width="80" height="1240" fill="none" stroke="#c22a26" stroke-width="7" stroke-linecap="round"><path d="M-14 118Q20 80 40 104M-14 358Q20 320 40 344M-14 598Q20 560 40 584M-14 838Q20 800 40 824M-14 1078Q20 1040 40 1064"/></svg>
<h1>${chu(k.tieuDe)}</h1><svg class="gach" width="${k.gach || 460}" height="22" fill="none" stroke="#c22a26" stroke-width="7" stroke-linecap="round"><path d="M4 10Q${(k.gach || 460) * .3} 2 ${(k.gach || 460) * .55} 11T${(k.gach || 460) - 8} 8"/></svg>
${k.soDo ? `<svg class="so" width="742" height="1020" viewBox="0 0 742 1020">${k.soDo}</svg>` : (k.dong || []).map(([h, t]) => `<div class="d"><svg viewBox="0 0 126 128" width="132" height="134">${HINH[h] || ''}</svg><p>${chu(t)}</p></div>`).join('')}</div>`;
const b = await chromium.launch({ executablePath: process.env.CHROME || '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome' }), p = await b.newPage({ viewport: { width: 1024, height: 1380 } });
for (const i of process.argv.slice(2).length ? process.argv.slice(2) : Object.keys(K)) {
  const [ch, so] = i.split('-p'); await p.setContent(trang(K[i])); await p.evaluate(() => document.fonts.ready);
  const tran = await p.evaluate(() => { const g = document.querySelector('.g'); return g.scrollHeight - g.clientHeight; });
  const o = RA ? path.join(RA, i + '.png') : path.join(D, 'chapters', ch, 'out', so + '.png'); await p.screenshot({ path: o }); console.log(o, tran > 0 ? `TRÀN ${tran}px` : 'vừa');
}
await b.close();
