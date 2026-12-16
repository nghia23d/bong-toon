// Vẽ bản mẫu ĐỒ VẬT (<R>/props/<id>.png) và ẢNH MẪU BỐI CẢNH (<R>/places/<id>.png) còn thiếu, mỗi phiên tối đa LO tấm (mặc định 3).
// Chạy lặp tới khi đủ: TRUYEN=<slug> bash tools/ve-anh/ve-vat.sh
import { existsSync, mkdirSync, readFileSync, readdirSync } from 'node:fs';
import { STYLE, PROPS, WORLD, R, ROLE } from './khoi.mjs';
const P = R === '.' ? '' : R + '/';
// địa điểm cần ảnh mẫu: ≥ 2 chương và ≥ 4 khung; cảnh đêm gộp vào cảnh ngày cùng tên
const dem = {}; for (const c of readdirSync(`${R}/chapters`)) { const f = `${R}/chapters/${c}/script.json`; if (!existsSync(f)) continue;
  for (const p of JSON.parse(readFileSync(f, 'utf8')).panels) { const x = (WORLD.places || []).find((x) => x.visual_en && (p.background_en || '').startsWith(x.visual_en.slice(0, 50))); if (!x || p.reuse) continue; const id = (WORLD.places.some((y) => y.id === x.id.replace(/-dem$/, '')) ? x.id.replace(/-dem$/, '') : x.id); (dem[id] ||= { k: 0, ch: new Set() }).k++; dem[id].ch.add(c); } }
const places = (WORLD.places || []).filter((x) => dem[x.id] && dem[x.id].k >= 4 && dem[x.id].ch.size >= 2);
mkdirSync(`${R}/places`, { recursive: true });
// gộp 2 địa điểm vào 1 ảnh ngang (trái | phải, rãnh trắng giữa), tach-doi.mjs cắt ra: tiết kiệm nửa số lần vẽ
const bo = (x) => x.visual_en.replace(/\bat night\b|lit only by[^,;.]*/gi, '');
const gopDoi = (ds) => { const o = []; for (let i = 0; i < ds.length; i += 2) { const [a, b] = ds.slice(i, i + 2);
  o.push(b ? `- TWO PLACE REFERENCES in ONE landscape 3:2 image → ${P}places/_doi-${a.id}~${b.id}.png: LEFT half = ${bo(a)} || RIGHT half = ${bo(b)} || The two halves are separated by one straight vertical pure-white gutter about 3% of the width exactly in the middle; each half is a complete portrait-format establishing view of its own location.` : `- PLACE REFERENCE → ${P}places/${a.id}.png: ${bo(a)}`); } return o; };
const todo = [...PROPS.filter((v) => !existsSync(`${P}props/${v.id}.png`)).map((v) => `- PROP SHEET → ${P}props/${v.id}.png: ${v.appearance_en} Must show: ${v.keys.join('; ')}.`),
  ...gopDoi(places.filter((x) => !existsSync(`${P}places/${x.id}.png`)))].slice(0, +(process.env.LO || 3));
console.log(`You are the prop and location designer of ${ROLE}. Make the ${todo.length} reference images listed below. In ONE exec cell start all of them together with the image tool (Promise.all; if parallel calls are refused, one after another in the same cell), view each result once at reduced size, then in ONE cell copy each to its path (regenerate once with the fix if a check fails, then copy anyway). Do not read the imagegen SKILL.md or any other file. Never stop before every entry is saved.
PROP SHEET: landscape 3:2 1536x1024, plain flat WHITE background, neutral even light, the SAME single object in four views in a row (front, side, back or open/unrolled, close-up of its identifying detail) plus one small view held in one simple hand for scale (five fingers, no person, no face).
PLACE REFERENCE: landscape 3:2 1536x1024, an empty establishing wide shot of the location in neutral daylight, eye level, NO people or animals, every important piece of furniture, door and window clearly placed; this image will be the layout reference for every later panel in this place.
Both: no text, letters, numbers or labels anywhere (writing on objects = illegible abstract marks), exactly the colours and details described, nothing extra.
STYLE: ${STYLE}

${todo.join('\n')}

When done, stop.`);
