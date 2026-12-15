// Vẽ bản mẫu nhân vật (docs/quy-trinh/3-ve-anh.md): in prompt vẽ character sheet cho mọi nhân vật, Codex lưu vào characters/<id>/default.png.
// Chạy: node tools/ve-anh/ve-sheet.mjs | codex exec -s workspace-write -C . -i <ảnh mẫu nét> -i characters/_cu/design-a.png -i characters/_cu/design-b.png -
import { existsSync } from 'node:fs';
import { STYLE, AVOID, BIBLE } from './khoi.mjs';
const todo = Object.values(BIBLE).filter((b) => !existsSync(`characters/${b.id}/default.png`));
console.log(`You are the lead character designer of an original murim webtoon. Draw ${todo.length} character sheets. Use your image generation tool, high quality, landscape 3:2 at 1536x1024 or larger. For each sheet copy the result to characters/<id>/default.png, then append "<id> ok" to characters/done.txt. Retry once on failure, never skip, do not write other files.

ATTACHED IMAGES: the first ones (screenshots of published manhwa) are the RENDERING TARGET only: match their line, cel shading and face style; never copy their characters, costumes or compositions; ignore their website UI and lettering. design-a.png and design-b.png are our OLD designs: use them only for design decisions (hair, costume shapes, colours, props); their rendering is wrong and must not be copied. Where the text below differs from the old designs (simpler costume, no gold trim, flat printed patterns), the text wins.

Every sheet: plain flat WHITE background, neutral even light, same character on the whole sheet. Layout: left third = one full-body standing pose (natural, slightly dynamic, not stiff); middle = head-and-shoulders front view, side view, three-quarter view; right = six close-up expressions in a 2x3 grid: neutral, angry, smiling, shocked, comedic distorted (huge open mouth, sweat drop), blushing. Small clean gaps between drawings, no frames, no labels.

STYLE: ${STYLE}
${AVOID} (The white background is required for sheets; it is not a gray studio background.)

IMPORTANT: VY is a WOMAN (female, feminine face and figure). LOC is a small white FOX, not a person. STORM WOLVES are cloud wolves, not a person. Draw one sheet at a time and save each before starting the next.

${todo.map((b) => `- characters/${b.id}/default.png: ${b.appearance_en} MUST be correct in every drawing: ${b.identity_keys.join('; ')}.${b.id === 'loc' || b.id === 'hound' ? ' (Animal sheet: replace the human expressions with six poses and moods of the creature.)' : ''}`).join('\n')}

When done, list characters/*/default.png and stop.`);
