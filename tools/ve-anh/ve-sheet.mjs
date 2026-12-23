// Vẽ bản mẫu nhân vật (docs/quy-trinh/3-ve-anh.md): in prompt vẽ character sheet cho mọi nhân vật, Codex lưu vào characters/<id>/default.png.
// Chạy: [TRUYEN=<slug>] [AI=<id,id>] node tools/ve-anh/ve-sheet.mjs | codex exec -s workspace-write --skip-git-repo-check -C . [-i <ảnh mẫu nét>...] -
import { existsSync, readdirSync, readFileSync } from 'node:fs';
import { STYLE, AVOID, BIBLE, R, ROLE } from './khoi.mjs';
const P = R === '.' ? '' : R + '/';
const AI = process.env.AI?.split(','); // AI=ngan,tin: chỉ vẽ vài người (vẽ thử hai vai chính trước, ưng mới vẽ cả bộ)
const todo = Object.values(BIBLE).filter((b) => (!AI || AI.includes(b.id)) && !existsSync(`${P}characters/${b.id}/default.png`));
// bản mẫu theo trang phục: bản (version) dùng >=10 khung thì có tờ riêng characters/<id>/<version>.png, vì chữ "OUTFIT" không thắng được áo trên tờ default
const dem = {}; for (const d of existsSync(`${P}chapters`) ? readdirSync(`${P}chapters`) : []) { const f = `${P}chapters/${d}/script.json`; if (existsSync(f)) for (const p of JSON.parse(readFileSync(f, 'utf8')).panels) for (const c of p.cast || []) if (c.version && c.version !== 'default') dem[`${c.id}/${c.version}`] = (dem[`${c.id}/${c.version}`] || 0) + 1; }
const bo = Object.entries(dem).filter(([k, n]) => n >= 10 && (!AI || AI.includes(k.split('/')[0])) && existsSync(`${P}characters/${k.split('/')[0]}/default.png`) && !existsSync(`${P}characters/${k}.png`)).map(([k]) => { const [id, v] = k.split('/'); return { b: BIBLE[id], v, vt: BIBLE[id].versions[v].replace(/^[^:]*:\s*/, '') }; });
console.log(`You are the lead character designer of ${ROLE}. Draw ${todo.length + bo.length} character sheets. Before saving each sheet, COUNT arms and hands in every view (exactly two per figure, five fingers, no extra or floating limbs, no stray marks on faces) and regenerate once if wrong. Use your image generation tool, high quality, landscape 3:2 at 1536x1024 or larger. For each sheet copy the result to ${P}characters/<id>/default.png, then append "<id> ok" to ${P}characters/done.txt. Retry once on failure, never skip, do not write other files.

ATTACHED IMAGES (if any): screenshots of published comics are the RENDERING TARGET only: match their line, shading and face style; never copy their characters, costumes or compositions; ignore their website UI and lettering. The text below always wins over any attached image.

Every sheet: plain flat WHITE background, neutral even light, same character on the whole sheet. Layout: left third = one full-body standing pose (natural, slightly dynamic, not stiff); middle = head-and-shoulders front view, side view, three-quarter view; right = six close-up expressions in a 2x3 grid: neutral, angry, smiling, shocked, comedic distorted (huge open mouth, sweat drop), blushing. Small clean gaps between drawings, no frames, no labels.

STYLE: ${STYLE}
${AVOID} (The white background is required for sheets; it is not a gray studio background.)

IMPORTANT: the first sentence of each description states gender or species: follow it exactly (a WOMAN must look female, an animal is not a person). Draw one sheet at a time and save each before starting the next.

${todo.map((b) => `- ${P}characters/${b.id}/default.png: ${b.appearance_en} MUST be correct in every drawing: ${b.identity_keys.join('; ')}.${/\b(fox|wolf|wolves|creature|cat|dog|bird)\b/i.test(b.appearance_en.split('.')[0]) && !/\b(man|woman|girl|boy)\b/i.test(b.appearance_en.split('.')[0]) ? ' (Animal sheet: replace the human expressions with six poses and moods of the creature.)' : ''}`).join('\n')}${bo.map(({ b, v, vt }) => `\n- ${P}characters/${b.id}/${v}.png (OUTFIT SHEET: pass ${process.cwd()}/${P}characters/${b.id}/default.png as referenced_image_paths and keep exactly the same face, hair, build and markings; ONLY the clothing changes): ${b.appearance_en} OUTFIT on this whole sheet (replaces any clothing above): ${vt}. MUST be correct: ${b.identity_keys.join('; ')}.`).join('')}

When done, list ${P}characters/*/ and stop.`);
