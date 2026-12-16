// Vẽ bản mẫu ĐỒ VẬT xuyên suốt còn thiếu: <R>/props/<id>.json → <R>/props/<id>.png. Chạy:
//   TRUYEN=<slug> node tools/ve-anh/ve-vat.mjs | codex exec -s workspace-write --skip-git-repo-check -C . -
import { existsSync } from 'node:fs';
import { STYLE, PROPS, R, ROLE } from './khoi.mjs';
const P = R === '.' ? '' : R + '/';
const todo = PROPS.filter((v) => !existsSync(`${P}props/${v.id}.png`));
console.log(`You are the prop designer of ${ROLE}. Draw ${todo.length} PROP REFERENCE SHEETS, one image per prop, one at a time, saving each before the next. Use your image generation tool (do not read the imagegen SKILL.md), landscape 3:2 at 1536x1024, high quality, then copy the result to the given path.
Every sheet: plain flat WHITE background, neutral even light, the SAME single object shown in four views in a row: front, side, back (or open/unrolled if it opens), and a close-up of its identifying detail; plus one small view of it held in a simple hand for scale (one hand only, five fingers, no person, no face). No text, letters, numbers or labels anywhere: any writing on the object is drawn as illegible abstract marks. Exactly the colours and details below; nothing extra.
STYLE: ${STYLE}

${todo.map((v) => `- ${P}props/${v.id}.png: ${v.appearance_en} Must show: ${v.keys.join('; ')}.`).join('\n')}

When done, list ${P}props/ and stop.`);
