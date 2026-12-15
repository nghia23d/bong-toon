// story/kich-ban.mjs → chapters/chXX/script.json theo định dạng PROMPT Phần 16. Chạy: node tools/ve-anh/tao-script.mjs
// Giữ trường "image" đã có (ảnh đã chọn) khi sinh lại.
import { mkdirSync, writeFileSync, existsSync, readFileSync } from 'node:fs';
import { CHAPTERS, SCENE } from '../../story/kich-ban.mjs';
const pad = (n) => String(n).padStart(2, '0');
const VOICE = { say: 'say', shout: 'shout', yell: 'yell', inner: 'inner', narr: 'narr' };
for (const ch of CHAPTERS) {
  const dir = `chapters/ch${pad(ch.n)}`, f = `${dir}/script.json`, old = existsSync(f) ? JSON.parse(readFileSync(f, 'utf8')) : null;
  mkdirSync(dir, { recursive: true });
  const panels = ch.panels.map((p, i) => {
    const id = `ch${pad(ch.n)}-p${pad(i + 1)}`, sc = SCENE[p.scene];
    if (!sc) throw new Error(`${id}: không có cảnh ${p.scene}`);
    for (const d of p.d) if (!VOICE[d[1]]) throw new Error(`${id}: loại thoại sai ${d[1]}`);
    return {
      id, mood: p.mood, place: sc.place, scene_tint: sc.tint, shot: p.shot, group_with: null,
      cast: p.cast.map((c) => { const [who, position, expression] = c.split(':'); const [cid, version = 'default'] = who.split('@'); return { id: cid, version, position, expression: expression || '' }; }),
      action_en: p.action, background_en: p.bg, technique: p.tech || null,
      dialogue: p.d.map(([who, type, text, x, y]) => ({ who, type, text, x, y })),
      sfx: p.sfx ? [{ text: p.sfx[0], size: p.sfx[1], x: p.sfx[2], y: p.sfx[3], rotate: p.sfx[4] }] : [],
      inset_portrait: null, gap_after: p.gap || 'mid', reuse: p.reuse ? { from: `ch${pad(ch.n)}-p${pad(p.reuse.from)}`, crop: p.reuse.crop } : null,
      image: old?.panels?.[i]?.id === id ? old.panels[i].image : null,
    };
  });
  writeFileSync(f, JSON.stringify({ n: ch.n, title: ch.title, hook: ch.hook, panels }, null, 2) + '\n');
}
console.log('tao-script:', CHAPTERS.map((c) => `ch${c.n}=${c.panels.length}`).join(' '), '· tổng', CHAPTERS.reduce((a, c) => a + c.panels.length, 0), 'khung,', CHAPTERS.reduce((a, c) => a + c.panels.filter((p) => !p.reuse).length, 0), 'ảnh cần vẽ');
