// TRUYEN=<slug> node chup-khung.mjs <thư mục ra> "7:05,08,11" "10:02" … : chụp đúng từng khung có bong bóng ở cỡ điện thoại (bản nháp). XAY=1 để dựng lại trang trước.
import { execFileSync } from 'node:child_process'; import { existsSync, mkdirSync, readFileSync } from 'node:fs'; import { createRequire } from 'node:module'; import { homedir } from 'node:os';
const [ra, ...ds] = process.argv.slice(2), slug = process.env.TRUYEN || 'chay-truoc-bien', DIST = 'tools/ve-anh/out/doc/dist'; mkdirSync(ra, { recursive: true });
if (process.env.XAY) { execFileSync('node', ['tools/ve-anh/nen-anh.mjs'], { stdio: 'ignore', env: { ...process.env, TRUYEN: slug } }); execFileSync('npx', ['astro', 'build', '--outDir', DIST], { env: { ...process.env, DRAFT: '1' }, stdio: ['ignore', 'ignore', 'inherit'] }); }
const { chromium } = createRequire(`${homedir()}/pt-coach/`)('playwright-core');
const b = await chromium.launch({ executablePath: process.env.CHROME || '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome' });
const p = await b.newPage({ viewport: { width: 390, height: 844 }, isMobile: true, hasTouch: true, reducedMotion: 'reduce', deviceScaleFactor: 1.5 });
await p.route('**/*', (r) => { const u = new URL(r.request().url()), f = DIST + decodeURIComponent(u.pathname) + (u.pathname.endsWith('/') ? 'index.html' : ''); return u.host === 'localhost' && existsSync(f) ? r.fulfill({ path: f }) : r.fulfill({ status: 404, body: '' }); });
for (const d of ds) {
  const [n, k] = d.split(':'), c = n.padStart(2, '0'), P = JSON.parse(readFileSync(`truyen/${slug}/chapters/ch${c}/script.json`, 'utf8')).panels.map((x) => x.image);
  await p.goto(`http://localhost/truyen/${slug}/chuong-${n}/`, { waitUntil: 'networkidle' });
  for (const i of (k ? k.split(',') : P)) { const e = p.locator(`#k${P.indexOf(i) + 1}`); await e.scrollIntoViewIfNeeded(); await p.waitForTimeout(250); await e.screenshot({ path: `${ra}/${c}-${i}.png` }); }
}
await b.close();
