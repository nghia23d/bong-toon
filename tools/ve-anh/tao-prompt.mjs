// Ghép prompt vẽ một chương (docs/quy-trinh/3-ve-anh.md) (STYLE + MOOD + Shot + Characters + Expression/action + Lighting/tint + Background + Technique + AVOID),
// từ chapters/chXX/script.json, characters/<id>/bible.json, world.json. In ra stdout cho Codex CLI. Khung đã có ảnh hoặc là khung "reuse" thì bỏ qua.
// Chạy: node tools/ve-anh/tao-prompt.mjs <số chương>
import { existsSync, readFileSync } from 'node:fs';
import { STYLE, MOOD, AVOID, WORLD, BIBLE, R, ROLE, MAU } from './khoi.mjs';
const n = +process.argv[2], pad = (x) => String(x).padStart(2, '0'), dir = `${R === '.' ? '' : R + '/'}chapters/ch${pad(n)}`;
const S = JSON.parse(readFileSync(`${dir}/script.json`, 'utf8'));
const stem = (p) => p.image || pad(S.panels.indexOf(p) + 1); // tên file ảnh: trường image, chưa có thì số thứ tự
const todo = S.panels.filter((p) => !p.reuse && !existsSync(`${dir}/out/${stem(p)}.png`));
const CLEAN = 'Keep the image clean and readable: large simple shapes, only the details that matter, a simple uncluttered background; one clear focal point. ANATOMY: every person has exactly two arms and two hands, each clearly attached to their own shoulder; simple readable poses, one hand per action, no crossed or overlapping arms near the face; no extra, floating or duplicated hands/forearms; no stray marks, scratches or X shapes on faces unless the panel says so.';
// versions trong bible = "chX-Y: mô tả trang phục": bỏ phần chương, chỉ đưa mô tả vào prompt
const who = (c) => { const b = BIBLE[c.id]; if (!b) return c.id; const vt = (b.versions?.[c.version] || '').replace(/^[^:]*\bch[\d\s,\-–]*[^:]*:\s*|^(ch[\d\s,\-–]+|flashback[^:]*)$/i, '').trim(); const v = vt ? ` OUTFIT (${c.version}): ${vt.replace(/\.$/, '')}.` : ''; return `${c.position === 'fg' ? 'foreground' : c.position === 'bg' ? 'background, small' : 'mid-ground'}: ${b.appearance_en}${v}${c.expression && c.expression !== '-' ? ` Expression: ${c.expression.replace(/\.$/, '')}.` : ''}`; };
const used = [...new Set(todo.map((p) => p.mood))];
// DOI=1: vẽ đôi, 2 khung liền nhau trong một ảnh ngang (tốn credit bằng nửa), tools/ve-anh/tach-doi.mjs cắt ra sau
const DOI = process.env.DOI === '1', nhom = []; for (let j = 0; j < todo.length; j += DOI ? 2 : 1) nhom.push(todo.slice(j, j + (DOI ? 2 : 1)));
const DOI_LUAT = `TWO-PANEL IMAGES (entries marked "TWO PANELS"): generate ONE landscape 3:2 image (1536x1024). LEFT half = the first panel, RIGHT half = the second panel, separated by one straight vertical pure-white gutter about 3% of the width exactly in the middle; nothing crosses the gutter, no outer border, no text. Each half is a complete portrait panel with its own framing, and must be drawn at the SAME level of detail as a single full-size panel: full character detail (faces, hair, costume, props) AND the full background/setting from that panel's Background line, with its own lighting and scene tint. Never simplify, blur or share the background between the two halves. Save it to the given _doi path. Single-panel entries: one portrait 2:3 image as usual.`;
const muc = (g) => g.length === 1 ? panel(g[0]) : `### TWO PANELS → ${dir}/out/_doi-${stem(g[0])}-${stem(g[1])}.png\n${g.map((p, k) => (k ? 'RIGHT half = ' : 'LEFT half = ') + panel(p).replace(/^### /, '').replace(/ → [^·]*·/, ' ·')).join('\n\n')}`;
const ANCHORS = ['A', 'B', 'C', 'D', 'E'].map((m) => `${R === '.' ? '' : R + '/'}style/anchor-${m}.png`).filter(existsSync); // ảnh chuẩn nét đã chọn của truyện
const panel = (p) => { const i = S.panels.indexOf(p) + 1, tech = p.technique && WORLD.techniques[p.technique];
  return `### Panel ${pad(i)} → ${dir}/out/${stem(p)}.png · MOOD ${p.mood}
Shot: ${p.shot}.
Characters: ${p.cast.length ? p.cast.map(who).join(' | ') : 'none (scenery or object shot)'}.
Expression and action: ${p.action_en}.
Lighting: follow the mood. Scene tint over everything: ${p.scene_tint}.
Background: ${p.background_en}.${tech ? `\nTechnique effect: ${tech.visual_en}.` : ''}`; };
console.log(`You are the lead artist of ${ROLE}. Draw ${todo.length} panels of chapter ${n} ("${S.title}"). Work inside the current directory.
For EACH panel below, in order: generate ONE high-quality portrait 2:3 image (1024x1536 or larger) with your image generation tool using that panel's full prompt, copy the result to the given path, then append "<panel number> ok" to ${dir}/out/done.txt. Retry a failed panel once, then move on.
SELF-CHECK each generated image BEFORE copying it: look at it and compare with that panel's text: (1) exactly the listed characters, each with only their OWN face, hair, outfit and personal items (never move one character's accessory such as a bracelet, ring, scar or bandage onto someone else); (2) the location in Background, not a different room; (3) the exact action and key object of the panel (a phone or letter whose content matters faces the viewer, screen blank); (4) COUNT the arms and hands of every person: exactly two each, attached to the right shoulders, five fingers per hand, no extra/floating/duplicated limbs, no stray marks on faces; (5) no readable text. If a check fails, regenerate that panel once with the fix stated explicitly in the prompt. Do not skip panels, do not write other files, do not ask questions. Everything you need is in this prompt and the attached images: do NOT open AGENTS.md, docs/ or any other file (saves credit).

ATTACHED IMAGES: the character sheets (${R === '.' ? '' : R + '/'}characters/<id>/default.png) are the identity reference: faces, hair, scars, costumes and props must match them exactly in every panel. ${ANCHORS.length ? `${ANCHORS.join(', ')} are APPROVED finished panels of THIS comic for moods ${ANCHORS.map((a) => a.slice(-5, -4)).join(', ')}: match their line weight, shading, colour handling and level of detail exactly so every chapter looks like the same artist drew it.` : 'Follow the STYLE text exactly so every panel looks like the same artist drew it.'}${MAU ? ' The remaining screenshots of published comics are the RENDERING TARGET only: copy their line, cel shading and face construction, never their characters, costumes or compositions; ignore their site UI and lettering.' : ''}
${DOI ? DOI_LUAT + '\n' : ''}Leave the top 12% and bottom 12% of each frame free of faces: speech bubbles are added there later by code.

HOW TO BUILD EACH IMAGE PROMPT: send the image tool, in this order: the STYLE block, the MOOD text for that panel's mood, the panel's lines (Shot, Characters, Expression and action, Lighting, Background, Technique effect), the CLEAN line, then the AVOID block. Copy these blocks word for word every time.
STYLE: ${STYLE}
${used.map((m) => `MOOD ${m}: ${MOOD[m]}`).join('\n')}
CLEAN: ${CLEAN}
AVOID: ${AVOID}

${nhom.map(muc).join('\n\n')}

When all panels are saved, list ${dir}/out/ and stop.`);
