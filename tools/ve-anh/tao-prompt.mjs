// Ghép prompt vẽ một chương (docs/quy-trinh/3-ve-anh.md) (STYLE + MOOD + Shot + Characters + Expression/action + Lighting/tint + Background + Technique + AVOID),
// từ chapters/chXX/script.json, characters/<id>/bible.json, world.json. In ra stdout cho Codex CLI. Khung đã có ảnh hoặc là khung "reuse" thì bỏ qua.
// Chạy: node tools/ve-anh/tao-prompt.mjs <số chương>
import { existsSync, readFileSync } from 'node:fs';
import { STYLE, MOOD, AVOID, WORLD, BIBLE, R, ROLE, propsOf, placeOf, placeImg } from './khoi.mjs';
const n = +process.argv[2], pad = (x) => String(x).padStart(2, '0'), dir = `${R === '.' ? '' : R + '/'}chapters/ch${pad(n)}`;
const S = JSON.parse(readFileSync(`${dir}/script.json`, 'utf8'));
const stem = (p) => p.image || pad(S.panels.indexOf(p) + 1); // tên file ảnh: trường image, chưa có thì số thứ tự
const todo = S.panels.filter((p) => !p.reuse && !existsSync(`${dir}/out/${stem(p)}.png`));
const CLEAN = 'Keep the image clean and readable: large simple shapes, only the details that matter, a simple uncluttered background; one clear focal point. ANATOMY: every person has exactly two arms and two hands, each clearly attached to their own shoulder; simple readable poses, one hand per action, no crossed or overlapping arms near the face; no extra, floating or duplicated hands/forearms; no stray marks, scratches or X shapes on faces unless the panel says so. FULL-BLEED: the artwork fills the whole frame to every edge, no white or blank bands, borders or margins.';
// versions trong bible = "chX-Y: mô tả trang phục": bỏ phần chương, chỉ đưa mô tả vào prompt
const who = (c) => { const b = BIBLE[c.id]; if (!b) return c.id; const vt = (b.versions?.[c.version] || '').replace(/^[^:]*\bch[\d\s,\-–]*[^:]*:\s*|^(ch[\d\s,\-–]+|flashback[^:]*)$/i, '').trim(); const v = vt ? ` OUTFIT (${c.version}): ${vt.replace(/\.$/, '')}.${c.version !== 'default' ? ' This OUTFIT replaces the clothing shown on the character sheet: take only face, hair, build and markings from the sheet.' : ''}` : ''; return `${c.position === 'fg' ? 'foreground' : c.position === 'bg' ? 'background, small' : 'mid-ground'}: ${b.appearance_en}${v}${c.expression && c.expression !== '-' ? ` Expression: ${c.expression.replace(/\.$/, '')}.` : ''}`; };
const used = [...new Set(todo.map((p) => p.mood))];
// DOI=1: vẽ đôi, 2 khung liền nhau trong một ảnh ngang (tốn credit bằng nửa), tools/ve-anh/tach-doi.mjs cắt ra sau
const XEM = process.env.XEM !== '0', DOI = process.env.DOI === '1', nhom = [];
// CAP="05+06 07+08 23": tự chọn khung nào vẽ chung một ảnh (để ảnh mẫu của cả hai không quá 5), chỉ vẽ các khung ghi ở đây
if (process.env.CAP) for (const c of process.env.CAP.trim().split(/\s+/)) { const g = c.split('+').map((x) => todo.find((p) => stem(p) === x)).filter(Boolean); if (g.length) nhom.push(g); }
else for (let j = 0; j < todo.length; j += DOI ? 2 : 1) nhom.push(todo.slice(j, j + (DOI ? 2 : 1)));
// Mỗi phiên Codex chỉ 1 lô (LO ảnh, mặc định 3): Codex hay tự dừng sau lô đầu, ve.sh mở phiên mới cho lô tiếp theo
nhom.splice(+(process.env.LO || 3));
const DOI_LUAT = `TWO-PANEL IMAGES (entries marked "TWO PANELS"): generate ONE landscape 3:2 image (1536x1024). LEFT half = the first panel, RIGHT half = the second panel, separated by one straight vertical pure-white gutter about 3% of the width exactly in the middle; nothing crosses the gutter, no outer border, no text. Each half is a complete portrait panel with its own framing, and must be drawn at the SAME level of detail as a single full-size panel: full character detail (faces, hair, costume, props) AND the full background/setting from that panel's Background line, with its own lighting and scene tint. Never simplify, blur or share the background between the two halves. Save it to the given _doi path. Single-panel entries: one portrait 2:3 image as usual.`;
const muc = (g) => g.length === 1 ? panel(g[0]) : `### TWO PANELS → ${dir}/out/_doi-${stem(g[0])}-${stem(g[1])}.png\n${g.map((p, k) => (k ? 'RIGHT half = ' : 'LEFT half = ') + panel(p).replace(/^### /, '').replace(/ → [^·]*·/, ' ·').replace(/\nRefs: .*$/, '')).join('\n\n')}\nRefs: ${refs(g).join(', ') || 'none'}`;
const ANCHORS = ['A', 'B', 'C', 'D', 'E'].map((m) => `${R === '.' ? '' : R + '/'}style/anchor-${m}.png`).filter(existsSync); // ảnh chuẩn nét đã chọn của truyện
// Ảnh tham chiếu gửi cho công cụ vẽ (mỗi ảnh tham chiếu tốn credit như một phần ảnh): chỉ bản mẫu nhân vật có trong khung + 1 ảnh chuẩn nét đúng mood
const RR = R === '.' ? '' : R + '/', anchorOf = (m) => ANCHORS.find((a) => a.endsWith(`-${m}.png`)) || ANCHORS[0];
const noi = (g, uu) => g.flatMap((p) => { const v = placeOf(p), a = v && placeImg(v, p); return a && !!v.uu_tien === uu ? [`${RR}${a}`] : []; }).filter(existsSync); // nơi chốn có "uu_tien": true trong world.json (cổng xanh) đứng trước đồ vật
const refs = (g) => { const all = (f) => g.flatMap(f).filter(existsSync); return [...new Set([...all((p) => (p.mau || []).map((m) => `${RR}chapters/${m}`)), ...all((p) => p.cast.map((c) => existsSync(`${RR}characters/${c.id}/${c.version}.png`) ? `${RR}characters/${c.id}/${c.version}.png` : `${RR}characters/${c.id}/default.png`)), ...noi(g, true), ...all((p) => propsOf(p).map((v) => `${RR}props/${v.id}.png`)), ...noi(g, false), anchorOf(g[0].mood)].filter(Boolean))].slice(0, 5).map((f) => `${process.cwd()}/${f}`); }; // công cụ vẽ đòi đường dẫn tuyệt đối và nhận tối đa 5 ảnh: ưu tiên nhân vật > đồ vật > nơi chốn > mẫu nét
const chiTay = (p) => p.cast.length > 0 && p.cast.every((c) => /\bonly\b.*\b(hands?|fingers?|fingertips|wrist|palm|sleeve|gloves?)\b/i.test(c.expression) && !/\b(face|eyes?|hair|shoulder|back)\b/i.test(c.expression)); // khung chỉ có bàn tay: không nói rõ thì máy vẽ thêm người lạ
const panel = (p) => { const i = S.panels.indexOf(p) + 1, tech = p.technique && WORLD.techniques[p.technique];
  return `### Panel ${pad(i)} → ${dir}/out/${stem(p)}.png · MOOD ${p.mood}
Shot: ${p.shot}.
Characters: ${p.cast.length ? p.cast.map(who).join(' | ') : 'none (scenery or object shot)'}.
Expression and action: ${chiTay(p) ? 'ONLY the hands and objects described here are in the picture: NO faces, NO heads, NO bodies, nobody else. ' : ''}${p.action_en}.
Lighting: follow the mood. Scene tint over everything: ${p.scene_tint}.
Background: ${p.background_en}.${tech ? `\nTechnique effect: ${tech.visual_en}.` : ''}${propsOf(p).length ? `\nProps (recurring objects: must match their prop sheet exactly, same shape, colour and details in every panel): ${propsOf(p).map((v) => `${v.appearance_en} Must show: ${v.keys.join('; ')}.`).join(' ')}` : ''}
Refs: ${refs([p]).join(', ') || 'none'}`; };
// MAY=1: vẽ bằng model trên máy (ve-may.sh), miễn phí. In mỗi khung một dòng JSON {out, refs, prompt}; prompt ngắn vì model chỉ đọc khoảng 512 token đầu, ngoại hình đã có trong ảnh mẫu.
if (process.env.MAY) {
  const ten = (f) => { const [, loai, id] = f.match(/(characters|props|places|style)\/([^/.]+)/) || []; return { characters: `character sheet of ${id?.toUpperCase()}`, props: `prop sheet of ${id}`, places: 'the location', style: 'finished panel, copy its drawing style only' }[loai]; };
  // khung chỉ có một phần người ("only her hand visible"): không tả mặt, không thì model vẽ luôn cả người
  const ngan = (c, cat) => { const b = BIBLE[c.id]; if (b && /\bonly (her|his)\b/.test(c.expression) && !/eye|face|hair/.test(c.expression)) return `${c.id.toUpperCase()}: ${c.expression.replace(' visible', '')} in the frame, everything else is cropped out, NO face and NO full body (${(b.identity_keys || []).flatMap((k) => k.split(', ')).filter((k) => /skin|shirt|coat|sleeve|watch|wrap|jacket/i.test(k)).join('; ')})`;
    const v = c.version !== 'default' && b?.versions?.[c.version]?.replace(/^[^:]*:\s*/, ''); return b ? `${c.id.toUpperCase()} (${v || (b.identity_keys || []).map((k) => (cat ? k.replace(/(brown )?trousers and .*|.*\b(boots|sandals|barefoot|bare feet|shorts)\b.*/i, '') : k)).filter(Boolean).join('; ')})${c.expression && c.expression !== '-' ? `, expression: ${c.expression}` : ''}` : c.id; };
  // Tờ mẫu là người đứng nguyên thân nên model hay vẽ nguyên thân ở mọi khung: phải nói rõ cắt ở đâu, và bỏ quần, giày khỏi mô tả khi chân ngoài khung.
  const NGUOI = /\b(kneel|lies|lying|sit|leg|boots?|climb|hang|jump|leap|run|sprint|fall|feet|foot|floor|crawl|crouch|swing|stands? frozen|carr(y|ies)|kick)/i;
  const khuon = (p) => { const t = p.shot.toLowerCase(), vat = /\b(of|on) (a |the )?(hands?|feet|ground|floor|wrist|boot|table|hand)\b/.test(t) || !p.cast.length;
    if (/\bwide|establishing|extreme high|tiny|full body/.test(t)) return ['', 0];
    if (/extreme close/.test(t)) return [' FRAMING: extreme close-up, the subject fills the entire picture and is cropped by its edges.', 1];
    if (/close-up/.test(t)) return vat ? [' FRAMING: close-up, the object fills most of the picture.', 0] : [' FRAMING: close-up portrait, head and shoulders fill the whole picture, cropped at the chest; waist, legs and feet are outside the picture.', 1];
    if (NGUOI.test(p.action_en)) return [' FRAMING: camera close, the figures are large and fill the picture.', 0];
    if (/close/.test(t)) return [' FRAMING: from the chest up, the figures are large in the picture; waist, legs and feet are outside the picture.', 1];
    if (/medium|two-shot|portrait/.test(t) && p.cast.length) return [' FRAMING: from the waist up, the figures are large in the picture; knees, legs and feet are outside the picture.', 1];
    return ['', 0]; };
  for (const p of todo) { const rf = refs([p]), [kh, cat] = khuon(p);
    console.log(JSON.stringify({ out: `${dir}/out/${stem(p)}.png`, refs: rf, prompt: `ONE single illustration painted right up to all four edges of the image, no margin, no frame line around it, not a character sheet. ${p.shot}.${kh} ${p.action_en}. ${p.cast.length ? `Only these characters, each exactly once, same face, hair and clothes as their sheet: ${p.cast.map((c) => ngan(c, cat)).join(' | ')}.${/\b(villagers?|crowd|children|guards?|people|men)\b/i.test(p.action_en) ? ' All other people look clearly different from them: other faces, other hair, plain clothes in other colours.' : ''}` : /\b(guards?|m[ae]n|wom[ae]n|people|villagers?|crowd|figures?|boys?|girls?|child|children|hands?|feet|foot|lap|boots walks?)\b/i.test(p.action_en) ? 'Only the people described above, anonymous, no main character.' : 'No people.'} Background: ${p.background_en}. Light: ${p.scene_tint}. ${rf.map((f, i) => `Image ${i + 1}: ${ten(f)}`).join('. ')}. ${STYLE.split(/(?<=\.)\s/).slice(0, 2).join(' ').replace(/limited palette[^.]*/, (x) => (/night|dark|cold/.test(p.scene_tint) ? x : 'limited clean palette'))} Each person has two arms and two hands. No text, no letters, no speech bubbles.` })); }
  process.exit();
}
console.log(`You are the lead artist of ${ROLE}. Draw ${nhom.flat().length} panels of chapter ${n} ("${S.title}"). Work inside the current directory.
For each entry below generate ONE high-quality portrait 2:3 image (1024x1536) with your image generation tool from that entry's full prompt and save it to the given path.
CREDIT RULES (every extra turn re-sends this whole conversation and costs credit, so work in few turns):
${XEM ? `- There are at most 3 entries: they are ONE batch. Turn 1 of a batch = ONE exec cell that starts the image tool for all entries of the batch together (Promise.all; if parallel calls are refused, call them one after another inside the same cell) and then views each result once. Turn 2 = ONE exec cell that copies every passing image to its path, appends "<panel number> ok" to ${dir}/out/done.txt for each, and regenerates (once, with the fix written into the prompt) any image that failed the self-check; copy the regenerated one without viewing it again. NEVER stop early: a panel that still looks wrong after its one regeneration is copied anyway (it will be reviewed later); always finish every entry.` : `- There are at most 3 entries: they are ONE batch, done in ONE exec cell: start the image tool for all entries together (Promise.all; if parallel calls are refused, call them one after another inside the same cell), then copy each result to its path and append "<panel number> ok" to ${dir}/out/done.txt. Do NOT view, self-check or regenerate any image: a separate reviewer checks every panel later. Finish every entry, then stop.`}
- Image tool references: pass exactly the paths in that panel's "Refs:" line as referenced_image_paths (a TWO PANELS entry has one Refs line for the whole image; never more than 5 paths). Never use num_last_images_to_include, never add other images.
- Do not read the imagegen SKILL.md; this is all you need. Turn 1 of a batch looks like this (fill P with the batch's full prompts, Refs and paths):
  // @exec: {"yield_time_ms": 120000}
  const P = [[prompt1, [refs1...], "out path 1"], ...];
  const rs = await Promise.all(P.map(([prompt, refs]) => tools.image_gen__imagegen({ prompt, referenced_image_paths: refs, transparent_background: false })));
${XEM ? `  for (const [k, r] of rs.entries()) { const f = r.output_hint.match(/ as (\\S+\\.png)/)[1]; text(P[k][2] + " <= " + f); await tools.exec_command({ cmd: \`sips -s format jpeg -Z 768 "\${f}" --out /tmp/xem-\${k}.jpg >/dev/null\` }); image((await tools.view_image({ path: \`/tmp/xem-\${k}.jpg\` })).image_url); }
  The 768px preview is enough for the self-check; never view the full-size file. Turn 2 copies with cp "<generated png>" "<out path>".` : `  for (const [k, r] of rs.entries()) { const f = r.output_hint.match(/ as (\\S+\\.png)/)[1]; await tools.exec_command({ cmd: \`cp "\${f}" "\${P[k][2]}" && echo "\${P[k][2]} ok" >> ${dir}/out/done.txt\` }); text(P[k][2]); }`}
- Do NOT open AGENTS.md, docs/, skills or any other file, do not list directories except once at the end, do not ask questions. Everything you need is in this prompt.
${XEM ? `SELF-CHECK each generated image when you view it, against that panel's text: (1) exactly the listed characters, each with only their OWN face, hair, outfit and personal items (never move one character's accessory such as a bracelet, ring, scar or bandage onto someone else); (2) the location in Background, not a different room; (3) the exact action and key object of the panel (a phone or letter whose content matters faces the viewer, screen blank); (4) COUNT the arms and hands of every person: exactly two each, attached to the right shoulders, five fingers per hand, no extra/floating/duplicated limbs, no stray marks on faces; (5) no readable text.` : ''}

REFERENCE IMAGES: the character sheets (${RR}characters/<id>/default.png) are the identity reference: faces, hair, scars, costumes and props must match them exactly. The prop sheets (${RR}props/<id>.png) are the reference for recurring objects: draw the object exactly like its sheet. The place references (${RR}places/<id>.png) fix each recurring location: keep its layout, furniture, windows, doors and colours the same in every panel (camera angle and time of day may change as the panel says). ${ANCHORS.length ? 'The style/anchor-<mood>.png files are APPROVED finished panels of THIS comic: match their line weight, shading, colour handling and level of detail so every chapter looks like the same artist drew it.' : 'Follow the STYLE text exactly so every panel looks like the same artist drew it.'}
${WORLD.draw_rules_en?.length ? `STORY RULES (apply to every panel): ${WORLD.draw_rules_en.join(' ')}\n` : ''}${DOI ? DOI_LUAT + '\n' : ''}Leave the top 12% and bottom 12% of each frame free of faces: speech bubbles are added there later by code.

HOW TO BUILD EACH IMAGE PROMPT: send the image tool, in this order: the STYLE block, the MOOD text for that panel's mood, the panel's lines (Shot, Characters, Expression and action, Lighting, Background, Technique effect), the CLEAN line, ${WORLD.draw_rules_en?.length ? 'the STORY RULES line, ' : ''}then the AVOID block. Copy these blocks word for word every time.
STYLE: ${STYLE}
${used.map((m) => `MOOD ${m}: ${MOOD[m]}`).join('\n')}
CLEAN: ${CLEAN}
AVOID: ${AVOID}

${nhom.map(muc).join('\n\n')}

When all panels are saved, list ${dir}/out/ and stop.`);
