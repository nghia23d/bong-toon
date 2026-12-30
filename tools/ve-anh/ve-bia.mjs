// Vẽ ảnh bìa + chân dung nhân vật theo đúng nét của truyện (gói thể loại + bản mẫu). Chạy từ gốc repo:
//   [TRUYEN=<slug>] node tools/ve-anh/ve-bia.mjs | codex exec -s workspace-write --skip-git-repo-check -C . -i <bản mẫu + ảnh chuẩn nét> -
// Ra: <R>/characters/<id>/portrait.png (chân dung 3:4) và ảnh bìa (truyện gốc: tools/ve-anh/ref/bia.png, truyện khác: <R>/ref/bia.png). Ảnh đã có thì bỏ qua.
import { existsSync, readFileSync } from 'node:fs';
import { STYLE, MOOD, AVOID, BIBLE, R, ROLE, WORLD } from './khoi.mjs';
const P = R === '.' ? '' : R + '/', BIA = R === '.' ? 'tools/ve-anh/ref/bia.png' : `${R}/ref/bia.png`;
const meta = existsSync(`${P}truyen.json`) ? JSON.parse(readFileSync(`${P}truyen.json`, 'utf8')) : { title: 'Ai Nhốt Gió?' };
const people = Object.values(BIBLE).filter((b) => b.id !== 'hound' && !existsSync(`${P}characters/${b.id}/portrait.png`));
// nhân vật lên bìa: --main=vy,sam,... hoặc truyen.json → main; thiếu thì lấy 4 nhân vật đầu (theo tên thư mục, dễ sai)
const mainIds = (process.argv.find((a) => a.startsWith('--main='))?.slice(7) || [meta.main || []].flat().join(',')).split(',').filter(Boolean);
const main = (mainIds.length ? mainIds.map((id) => BIBLE[id]) : Object.values(BIBLE).slice(0, 4)).map((b) => b.appearance_en).join(' | ');
const animal = (b) => { const f = b.appearance_en.split('.')[0]; return /\b(fox|wolf|wolves|creature|cat|dog|bird)\b/i.test(f) && !/\b(man|woman|girl|boy)\b/i.test(f); };
console.log(`You are the lead artist of ${ROLE} titled "${meta.title}". Use your image generation tool, high quality. Work inside the current directory; copy each result to the given path; retry a failed image once; before saving, COUNT every person's arms and hands (exactly two each, attached to their own shoulders, five fingers, no extra/floating limbs, no stray marks on faces) and regenerate once if wrong; do not write other files; do not ask questions.
ATTACHED IMAGES: the character sheets (${P}characters/<id>/default.png) are the identity reference — faces, hair, scars, costumes and props must match exactly. Any style/anchor-*.png are approved finished panels of THIS comic: match their line, shading, colour and detail level so these images look like the same artist drew them.
Every image prompt = STYLE + MOOD + the image's own lines + AVOID, copied word for word.
STYLE: ${STYLE}
MOOD: ${MOOD.A}
AVOID: ${AVOID}

${people.map((b) => `- ${P}characters/${b.id}/portrait.png — portrait 3:4 (1024x1365 or larger), ${animal(b) ? 'ANIMAL PORTRAIT: draw ONLY the creature, no human, no person, no clothes; close-up of the animal,' : 'head and shoulders, three-quarter view,'} confident characteristic expression and pose that shows personality, simple dark gradient background in the character's own colour, strong rim light. ${b.appearance_en} MUST be correct: ${b.identity_keys.join('; ')}.`).join('\n')}
${existsSync(BIA) && !process.argv.includes('--bia') ? '' : `- ${BIA} — cover key art, portrait 2:3 (1024x1536 or larger): the main characters in a dynamic diagonal group composition, each lit from a different direction, connected by the story's signature effect; the protagonist largest in front; every listed character must appear and be recognisable. Leave the top 22% as calm sky/background for the title text added later by code. Characters: ${main}.`}

When done, list the files you saved and stop.`);
