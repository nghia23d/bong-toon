// Ghép prompt vẽ cho một chương từ kịch bản (src/data/gio-nguoc.js) + hồ sơ nhân vật cố định (bible.mjs), in ra stdout cho Codex CLI.
// Chạy: node tools/ve-anh/tao-prompt.mjs <số chương>   (ve.sh gọi sẵn). Khung đã có file out/<chương>/<khung>.png thì bỏ qua.
import { existsSync } from 'node:fs';
import { CHAPTERS } from '../../src/data/gio-nguoc.js';
import { STYLE, WORLD, CAST } from './bible.mjs';
const n = +process.argv[2], ch = CHAPTERS.find((c) => c.n === n), pad = (x) => String(x).padStart(2, '0');
if (!ch) { console.error('Không có chương ' + process.argv[2]); process.exit(1); }
const todo = ch.panels.map((p, i) => ({ p, i })).filter(({ i }) => !existsSync(`tools/ve-anh/out/${pad(n)}/${pad(i + 1)}.png`));
const used = [...new Set(todo.flatMap(({ p }) => p.c))];
console.log(`You are the lead artist of an original murim action webtoon. Draw ${todo.length} panels of chapter ${n}. Work only inside the current directory.
For each panel below: generate ONE high-quality, high-resolution portrait 2:3 image (1024x1536 or larger) with your image generation tool, copy the result to out/${pad(n)}/<panel number>.png, then append "<panel number> ok" to out/${pad(n)}/done.txt. If a generation fails, retry once, then go on to the next panel. Do not skip a panel, do not write any other file, do not ask questions.

REFERENCE IMAGES (attached, in this order): ref/sheet-a.png = VY with LOC, KHOA, SAM. ref/sheet-b.png = BA TU, TRAN, a STORM HOUND. ref/sheet-mat.png = close-up face portraits of VY, KHOA, SAM / BA TU, TRAN, LOC.${existsSync('tools/ve-anh/mau-net') ? ' Any further attached images are the RENDERING TARGET (screenshots of published manhwa): match their composition energy and character acting, but the rendering must follow the STYLE text below (hand-inked, heavy black shadows, hatching, hard two-tone cel shading), never copy their characters or compositions, ignore the site UI and lettering in them.' : ''}${existsSync('tools/ve-anh/ref/neo.png') ? ' ref/neo.png = an approved finished panel: match its line weight, shading and colour grading exactly.' : ''}
Character identity (face, hair, scars, clothes, colours, gear) must match the reference sheets in EVERY panel; pass the relevant sheet as the reference image whenever a listed character appears.

STYLE (every panel): ${STYLE}
${WORLD}
Composition rules: the image is one beat of a vertical-scroll comic read on a phone: one clear focal point, bold silhouette, no collage, no split screen, no inset frames. Keep faces away from the very top and bottom 12% of the frame where lettering will be overlaid later.

CHARACTERS IN THIS BATCH (fixed designs, never change them):
${used.map((id) => '- ' + CAST[id]).join('\n')}

PANELS:
${todo.map(({ p, i }) => `${pad(i + 1)}. ${p.s}${p.c.length ? ` [Characters: ${p.c.map((id) => id.toUpperCase()).join(', ')}]` : ' [No named characters]'}`).join('\n')}

When all panels are saved, print the list of files in out/${pad(n)}/ and stop.`);
