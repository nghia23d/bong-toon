// Chuẩn bị bài ĐỌC THỬ cho người đọc lạ (docs/quy-trinh/5-cham-diem.md): nén ảnh, dựng bản nháp, chụp trang đọc cỡ điện thoại, viết sẵn đề.
// Chạy: [TRUYEN=<slug>] node tools/ve-anh/doc-thu.mjs <số chương>
// Ra: tools/ve-anh/out/doc/<slug>-chXX/{00.jpg…, to-1.jpg… (tờ ghép để tự soát), lenh.txt}. Giao agent: "Đọc <lenh.txt> và làm đúng từng bước."
// Người đọc được kể lại các chương trước từ <truyện>/story/da-ke.json: {"1": "tóm tắt chương 1", …}, chỉ ghi điều người đọc đã biết.
// Cần Google Chrome (CHROME=<đường dẫn> nếu ở chỗ khác) và playwright-core trong ~/pt-coach.
import { execFileSync } from 'node:child_process';
import { existsSync, mkdirSync, readFileSync, rmSync, writeFileSync } from 'node:fs';
import { homedir } from 'node:os';
import { createRequire } from 'node:module';
import sharp from 'sharp';
import { R, SLUG as slug } from './khoi.mjs';
const n = +process.argv[2], pad = (x) => String(x).padStart(2, '0');
if (!n) { console.error('Thiếu số chương'); process.exit(1); }
const ke = existsSync(`${R}/story/da-ke.json`) ? JSON.parse(readFileSync(`${R}/story/da-ke.json`, 'utf8')) : {};
const thieu = Array.from({ length: n - 1 }, (_, i) => i + 1).filter((i) => !ke[i]);
if (thieu.length) { console.error(`Thiếu tóm tắt chương ${thieu.join(', ')} trong ${R}/story/da-ke.json`); process.exit(1); }
const OUT = `tools/ve-anh/out/doc/${slug}-ch${pad(n)}`, DIST = 'tools/ve-anh/out/doc/dist';
rmSync(OUT, { recursive: true, force: true }); mkdirSync(OUT, { recursive: true });
if (!process.env.DA_DUNG) { // chụp chương thứ hai trở đi trong cùng một lần: DA_DUNG=1 để khỏi dựng lại trang
execFileSync('node', ['tools/ve-anh/nen-anh.mjs'], { stdio: 'ignore' });
execFileSync('npx', ['astro', 'build', '--outDir', DIST], { env: { ...process.env, DRAFT: '1' }, stdio: ['ignore', 'ignore', 'inherit'] });
}

const { chromium } = createRequire(`${homedir()}/pt-coach/`)('playwright-core');
const b = await chromium.launch({ executablePath: process.env.CHROME || '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome' });
const p = await b.newPage({ viewport: { width: 390, height: 844 }, isMobile: true, hasTouch: true, reducedMotion: 'reduce' }); // reduce: bong bóng hiện ngay, không chụp trúng lúc đang mờ
const loi = []; p.on('pageerror', (e) => loi.push(String(e)));
await p.route('**/*', (r) => { // đọc thẳng từ dist, không cần máy chủ; chặn mọi thứ bên ngoài để khỏi cộng vào lượt xem thật
  const u = new URL(r.request().url()), f = DIST + decodeURIComponent(u.pathname) + (u.pathname.endsWith('/') ? 'index.html' : '');
  return u.host === 'localhost' && existsSync(f) ? r.fulfill({ path: f }) : r.fulfill({ status: 404, body: '' });
});
await p.goto(`http://localhost/truyen/${slug}/chuong-${n}/`, { waitUntil: 'networkidle' }); await p.waitForTimeout(1000);
const cao = await p.evaluate(() => document.documentElement.scrollHeight), man = [];
for (let y = 0; y < cao - 40; y += 800) {
  await p.evaluate((y) => scrollTo({ top: y, behavior: 'instant' }), y); await p.waitForTimeout(350);
  const f = `${OUT}/${pad(man.length)}.jpg`; await p.screenshot({ path: f, type: 'jpeg', quality: 82 }); man.push(f);
  if (y + 844 >= cao) break;
}
await b.close();
for (let k = 0; k < man.length; k += 18) {
  const g = man.slice(k, k + 18);
  await sharp({ create: { width: 9 * 400, height: Math.ceil(g.length / 9) * 854, channels: 3, background: '#f0f' } }).composite(g.map((f, i) => ({ input: f, left: (i % 9) * 400, top: Math.floor(i / 9) * 854 }))).jpeg({ quality: 84 }).toFile(`${OUT}/to-${k / 18 + 1}.jpg`);
}
const T = JSON.parse(readFileSync(`src/data/${slug}.json`, 'utf8')), O = `${process.cwd()}/${OUT}`;
const cuoi = !existsSync(`${R}/chapters/ch${pad(n + 1)}/script.json`) && n > 1; // chương kết không có móc sang chương sau, hỏi cái kết thay vào
writeFileSync(`${OUT}/lenh.txt`, `Bạn là một độc giả Việt 18 tuổi, hay đọc truyện tranh trên điện thoại, CHƯA TỪNG đọc truyện này. Bạn khó tính, đọc nhanh, không đoán hộ tác giả: chỗ nào phải đọc lại mới hiểu thì coi là khó hiểu.

Truyện: "${T.title}".${n > 1 ? ` Tóm tắt các chương trước (bạn được kể lại):\n${Array.from({ length: n - 1 }, (_, i) => `Chương ${i + 1}: ${ke[i + 1]}`).join('\n')}` : ' Đây là chương đầu tiên.'}

VIỆC CỦA BẠN: đọc CHƯƠNG ${n} qua ${man.length} ảnh chụp màn hình điện thoại, đúng thứ tự, từng ảnh một, bằng công cụ Read:
${O}/00.jpg, 01.jpg, … tới ${pad(man.length - 1)}.jpg (cùng thư mục).
Hai ảnh liền nhau chồng lên nhau một chút, đó là do cuộn trang. Chỉ đọc ${man.length} ảnh này, KHÔNG mở file nào khác (kể cả to-*.jpg), KHÔNG sửa gì.

Trả lời bằng tiếng Việt, đúng mẫu:
ĐÃ ĐỌC: <số ảnh>
1) KỂ LẠI: 8–10 câu, chuyện gì xảy ra theo thứ tự. Chỗ nào bạn phải đoán thì ghi "(đoán)".
2) CÂU KHÓ HIỂU: chép nguyên câu, nói vì sao khó hiểu, đề nghị câu thay (ngắn, đúng giọng người nói). Không có thì ghi "không có".
3) LỖI TRANH: ảnh số mấy, lỗi gì (tay chân sai, nhân vật đổi áo/tóc, bong bóng chỉ sai người, vật bay lơ lửng, tranh không khớp lời). Chỉ ghi lỗi nhìn thấy thật, xếp nặng trước nhẹ sau.
4) ĐIỂM (thang 10, cho lẻ 0,5, chấm thẳng tay): Dễ hiểu / Lời thoại tự nhiên / Tranh / ${cuoi ? 'Cái kết có trọn vẹn không (đây là chương cuối cùng của truyện)' : 'Muốn đọc chương sau'}. Mỗi điểm một câu lý do.
`);
console.log(`${O}/lenh.txt · ${man.length} màn · cao ${cao} · lỗi trang ${loi.length} ${loi[0] || ''}`);
