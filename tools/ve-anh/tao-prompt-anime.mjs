// Lời nhắc cho Anima (ve-anime.py, vẽ trên máy Mac, miễn phí). Anima không nhận ảnh mẫu: người giống nhau từ khung này sang khung kia là nhờ mỗi người luôn được tả bằng đúng một bộ chữ,
// lấy ở trường "anime" trong characters/<id>/bible.json: dem (girl | boy), goi (cách gọi thay tên, đừng đưa tên vào vì máy vẽ luôn chữ), dau (mặt, tóc), tren, duoi (quần áo nửa trên, nửa dưới theo phiên bản), bo (thẻ nét phải bỏ khi có người này).
// In mỗi khung một dòng JSON. Khung không người: tô lại tranh cũ nếu có (manh 0.6), không thì vẽ mới.
// TRUYEN=<slug> node tools/ve-anh/tao-prompt-anime.mjs <chương> [khung khung…, tên ảnh 04 hoặc số thứ tự p4] > .may-ve/viec/<tên>.anime-turbo.jsonl
// KB=<thư mục có chNN.json>: đọc kịch bản mới để riêng (đang vẽ lại cả truyện thì script.json giữ bản khớp với ảnh đang đăng).
// MOI=1: không tô lại tranh cũ (nét cũ khác nét mới).
// world.json → anime: dau = thẻ nét cảnh ngày, dem = cảnh đêm ngoài trời, trong = trong nhà, trong hang; may = cách lấy mẫu (euler_a: viền mảnh, tô mềm).
// HAT="7 22" vẽ mấy bản để chọn (tên file thêm -h7), RA=<thư mục> vẽ ra chỗ khác. Lời nhắc sửa tay cho một khung: trường "anime" của khung trong script.json (thay câu hành động).
import { existsSync, readFileSync } from 'node:fs';
import { resolve } from 'node:path';
import { BIBLE, R } from './khoi.mjs';
const n = +process.argv[2], pad = (x) => String(x).padStart(2, '0'), goc = R === '.' ? '' : R + '/', dir = `${goc}chapters/ch${pad(n)}`;
const S = JSON.parse(readFileSync(process.env.KB ? `${process.env.KB}/ch${pad(n)}.json` : `${dir}/script.json`, 'utf8')), W = JSON.parse(readFileSync(`${goc}world.json`, 'utf8')).anime || {};
const chon = process.argv.slice(3), HAT = (process.env.HAT || String(W.hat || 7)).split(/\s+/).map(Number), RA = process.env.RA;
const DAU = process.env.DAU || W.dau || 'masterpiece, best quality, score_9, score_8, safe, newest, highres, absurdres, manhwa, webtoon, otome game, delicate features, thin lineart, airbrushed shading, detailed eyes, shiny hair, glowing skin, bright, pastel highlights, soft light on face, depth of field';
// Tả bằng THẺ ngắn (kiểu Danbooru), chỉ câu hành động là câu thường: cùng nội dung mà tả bằng câu dài thì người đứng đơ, mặt ra truyện Mỹ (thử 24/12/2026).
// Ánh sáng và nơi chốn đổi sang thẻ theo bảng "sang", "nen" trong world.json → anime: [đoạn chữ có trong scene_tint / background_en, thẻ]; không khớp dòng nào thì dùng nguyên câu.
const the1 = (bang, t) => (bang || []).find(([k]) => t.includes(k))?.[1] || t.replace(/\.$/, '');
const SO = ['no humans', '1', '2', '3', '4', '5'];
const stem = (p) => p.image || pad(S.panels.indexOf(p) + 1);
const DA = / ?\b(sun-?tanned|tanned|tan-skinned|brown-skinned|tan)\b(?= )/g; // da mọi người theo thẻ nét chung, tả riêng "tan" là khung này khung kia khác da
const goiTen = (t) => Object.keys(BIBLE).reduce((s, id) => { const a = BIBLE[id].anime; if (!a) return s; const k = id.toUpperCase(); return s.replace(new RegExp(`(^|[.!?] )${k}\\b`, 'g'), (_, d) => d + a.goi[0].toUpperCase() + a.goi.slice(1)).replace(new RegExp(`\\b${k}\\b`, 'g'), a.goi); }, t);
// cỡ khung → thẻ Danbooru; can = tả cả quần và giày
const khuon = (p) => { const t = p.shot.toLowerCase(), h = p.action_en.toLowerCase(), the = [];
  const vat = /\b(of|on) (a |the |his |her )?(hands?|feet|ground|floor|wrist|boot|table|hand)\b/.test(t);
  let can = true;
  if (/extreme close/.test(t)) { the.push('close-up'); can = false; } else if (/close-up|portrait/.test(t)) { the.push(vat ? 'close-up' : 'portrait, face focus'); can = false; }
  else if (/close/.test(t)) { the.push('upper body'); can = false; } else if (/wide|establishing|full body|poster/.test(t)) the.push(p.cast.length ? 'full body, wide shot' : 'wide shot');
  else if (/medium|two-shot/.test(t)) { can = /\b(run|jump|leap|climb|kneel|lies|lying|crouch|hang|swing|fall|walk|kick|feet|legs?|boots?|sled)/.test(h); the.push(can ? 'cowboy shot' : 'upper body'); }
  if (/low angle|from below/.test(t)) the.push('from below'); if (/high angle|from above/.test(t)) the.push('from above');
  if (/behind|back view/.test(t)) the.push('from behind'); if (/side/.test(t)) the.push('from side'); if (/dynamic|action/.test(t)) the.push('dynamic angle'); return [the.join(', '), can, vat]; };
const nguoi = (c, can, nhieu, phan) => { const a = BIBLE[c.id]?.anime; if (!a) return ''; const bo = (o) => (typeof o === 'string' ? o : o[c.version] || o.default), dau = a.rieng?.[c.version] || a.dau;
  const o = c.position === 'bg' ? ' in the background' : nhieu && c.position === 'fg' ? ' in the foreground' : '';
  if (phan) return `Hand focus, head out of frame, ${bo(a.tren)}, ${c.expression}.`; // chỉ thấy bàn tay, bàn chân: đừng tả mặt tóc, máy sẽ vẽ cả người
  return `${nhieu || o ? `${a.goi[0].toUpperCase() + a.goi.slice(1)}${o}: ` : ''}${dau}, ${bo(a.tren)}${can ? ', ' + bo(a.duoi) : ''}${c.expression && c.expression !== '-' ? `, ${goiTen(c.expression).replace(/\.$/, '').replace(/\bfrozen\b/gi, 'motionless')}` : ''}.`; };
for (const p of S.panels) {
  if (p.reuse || (chon.length && !chon.includes(stem(p)) && !chon.includes('p' + (S.panels.indexOf(p) + 1)))) continue;
  let [the, can, vat] = khuon(p); const cu = resolve(`${dir}/out/${stem(p)}.png`), dem = { girl: 0, boy: 0 };
  for (const c of p.cast) dem[BIBLE[c.id]?.anime?.dem || 'boy']++;
  const phan = p.cast.length === 1 && /\bonly (her|his)\b/.test(p.cast[0].expression || ''); // chỉ thấy một phần người
  const conNguoi = !p.cast.length && !/no (people|person|humans)|no people visible/i.test(p.action_en) && /\b(man|men|woman|women|girl|boy|people|villagers?|hands?|crowd|children|feet|faces?|heads?)\b/i.test(p.action_en); // vắng nhân vật chính mà vẫn có dân làng, bàn tay
  if (phan) the = the.replace('portrait, face focus', 'close-up'); // khung bàn tay: đừng gọi mặt ra
  const so = phan ? 'solo focus, hands' : p.cast.length ? [...['girl', 'boy'].filter((g) => dem[g]).map((g) => SO[dem[g]] + g + (dem[g] > 1 ? 's' : '')), ...(p.cast.length === 1 ? ['solo'] : [])].join(', ') : conNguoi ? (/hand|feet|foot/i.test(p.shot) ? 'close-up' : 'multiple people') : 'no humans, scenery';
  const nen = !process.env.MOI && !p.cast.length && existsSync(cu) && !p.anime;
  const bo = new Set(p.cast.flatMap((c) => BIBLE[c.id]?.anime?.bo || [])), sang = the1(W.sang, p.scene_tint), dau = process.env.DAU || (/indoors|cave|interior|cavern/.test(sang + the1(W.nen, p.background_en)) ? W.trong : /night|dark/.test(sang) ? W.dem : '') || DAU, net = dau.split(', ').filter((x) => !bo.has(x)).join(', '); // người đầu trọc, người già: bỏ mấy thẻ nét làm họ mọc tóc, trẻ lại (anime.bo trong bible)
  const prompt = [`${net}, ${so}${the ? ', ' + the : ''}, ${sang}, ${the1(W.nen, p.background_en)}.`, ...p.cast.map((c) => nguoi(c, can, p.cast.length > 1, phan)),
    `${goiTen(p.anime || p.action_en).replace(DA, '').trim().replace(/^./, (x) => x.toUpperCase()).replace(/\.$/, '')}.`].filter(Boolean).join(' ');
  for (const hat of HAT) console.log(JSON.stringify({ out: RA ? `${resolve(RA)}/ch${pad(n)}-${stem(p)}-h${hat}.png` : cu, prompt, rong: 832, cao: 1248, hat, ...(W.may ? { may: W.may } : {}), ...(nen ? { anh: cu, manh: 0.6 } : {}) }));
}
