// Dò bóng thoại hỏng trên trang thật: tràn khỏi khung (chữ bị cắt), hai bóng đè nhau, chữ tiếng động ra ngoài mép.
// Chạy: [TRUYEN=<slug>] node tools/ve-anh/soat-bong.mjs [chương…]   (bỏ trống = mọi chương; DA_DUNG=1 nếu vừa dựng bản nháp)
// Sửa: đổi y (90 thay 92), thêm chỗ đen `duoi=`, hoặc tách câu. Cần Chrome và playwright-core trong ~/pt-coach.
import { execFileSync } from 'node:child_process';
import { existsSync, readdirSync, readFileSync } from 'node:fs';
import { homedir } from 'node:os';
import { createRequire } from 'node:module';
import { R, SLUG as slug } from './khoi.mjs';
const DIST = 'tools/ve-anh/out/doc/dist', pad = (x) => String(x).padStart(2, '0');
const ch = process.argv.slice(2).map(Number); if (!ch.length) for (const d of readdirSync(`${R}/chapters`)) if (/^ch\d\d$/.test(d)) ch.push(+d.slice(2));
if (!process.env.DA_DUNG) execFileSync('npx', ['astro', 'build', '--outDir', DIST], { env: { ...process.env, DRAFT: '1' }, stdio: ['ignore', 'ignore', 'inherit'] });
const { chromium } = createRequire(`${homedir()}/pt-coach/`)('playwright-core');
const b = await chromium.launch({ executablePath: process.env.CHROME || '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome' });
let loi = 0;
await Promise.all([360, 390, 1280].map(async (rong) => {   // ba cỡ màn chạy cùng lúc
  const p = await b.newPage({ viewport: { width: rong, height: 844 }, reducedMotion: 'reduce', ...(rong < 700 && { isMobile: true, hasTouch: true }) });
  await p.route('**/*', (r) => { const u = new URL(r.request().url()), f = DIST + decodeURIComponent(u.pathname) + (u.pathname.endsWith('/') ? 'index.html' : ''); return u.host === 'localhost' && existsSync(f) ? r.fulfill({ path: f }) : r.fulfill({ status: 404, body: '' }); });
  for (const n of ch) {
    const P = JSON.parse(readFileSync(`${R}/chapters/ch${pad(n)}/script.json`, 'utf8')).panels;
    await p.goto(`http://localhost/truyen/${slug}/chuong-${n}/`, { waitUntil: 'load' }); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(500);
    const ra = await p.evaluate(() => [...document.querySelectorAll('.panel')].flatMap((k, i) => {
      const K = k.getBoundingClientRect(), o = [], hop = (e) => { const g = document.createRange(); g.selectNodeContents(e); const s = e.querySelector('.sr'); if (s && s === e.firstElementChild && !e.matches('.bb-tag')) g.setStartAfter(s); return g.getBoundingClientRect(); };
      // đo theo CHỮ (viền bầu của bong bóng lấn mép vài px là cố ý); chừa 5px kẻo chữ sát mép
      const B = [...k.querySelectorAll('.bb,.sfx')].map((e) => ({ r: e.getBoundingClientRect(), c: hop(e), t: e.textContent.trim().slice(0, 28), s: e.classList.contains('sfx'), e }));
      B.forEach((x, a) => {
        const le = x.s ? -5 : 5, d = Math.max(K.top - x.c.top, x.c.bottom - K.bottom, K.left - x.c.left, x.c.right - K.right) + le; if (d > 0) o.push([i, `chữ lấn mép ${Math.round(d)}px`, x.t]);
        // góc từng dòng chữ phải nằm trong viền cong (bầu dục mà câu dài thì dòng đầu, dòng cuối lòi ra ngoài); chừa 1px
        if (x.e.matches('.bb-say')) { const st = getComputedStyle(x.e), tinh = (v, d) => (v.endsWith('%') ? parseFloat(v) / 100 * d : parseFloat(v)), q = st.borderTopLeftRadius.split(' '), rx = tinh(q[0], x.r.width), ry = tinh(q[1] ?? q[0], x.r.height), g = document.createRange(); g.selectNodeContents(x.e);
          const xa = Math.max(0, ...[...g.getClientRects()].filter((l) => l.width > 2).flatMap((l) => { const lui = l.height * .2; return [[l.left, l.top + lui], [l.right, l.top + lui], [l.left, l.bottom - lui], [l.right, l.bottom - lui]]; }).map(([px, py]) => { const dx = Math.max(0, x.r.left + rx - px, px - x.r.right + rx), dy = Math.max(0, x.r.top + ry - py, py - x.r.bottom + ry), h = Math.hypot(dx / rx, dy / ry); return dx && dy && h > 1 ? Math.hypot(dx, dy) * (1 - 1 / h) : 0; }));
          if (xa > 1) o.push([i, `chữ lòi khỏi viền cong ${Math.round(xa)}px`, x.t]); }
        if (!x.s && x.r.bottom - K.bottom > 4) o.push([i, `đáy bóng bị cắt ${Math.round(x.r.bottom - K.bottom)}px`, x.t]);
        B.forEach((y, c) => { if (c === a) return; const w = Math.min(x.c.right, y.r.right) - Math.max(x.c.left, y.r.left), h = Math.min(x.c.bottom, y.r.bottom) - Math.max(x.c.top, y.r.top); if (w > 12 && h > 7) o.push([i, `bóng khác đè lên chữ ${Math.round(w)}×${Math.round(h)}px`, `${x.t} ← ${y.t}`]); });
      }); return o;
    }));
    for (const [i, l, t] of ra) { loi++; console.log(`✗ ${rong}px ${n}:${P[i]?.image ?? '#' + (i + 1)} ${l}: ${t}`); }
  }
  await p.close();
}));
await b.close(); console.log(loi ? `${loi} chỗ` : '✓ không bóng thoại nào tràn hay đè nhau');
