// Dữ liệu người đọc, lưu ngay trên máy (localStorage): chương đang đọc dở, chương đã đọc xong, truyện đã lưu.
// Khóa "bt:doc" = { <slug>: { ch, pos (0..1), at (ms), done: [số chương] } }, "bt:tu" = [slug].
const get = (k, d) => { try { return JSON.parse(localStorage.getItem(k)) ?? d; } catch (e) { return d; } };
const set = (k, v) => { try { localStorage.setItem(k, JSON.stringify(v)); } catch (e) {} };
export const reads = () => get('bt:doc', {});
export const saveRead = (slug, ch, pos, finished) => { const all = reads(), r = all[slug] || { done: [] }; r.ch = ch; r.pos = pos; r.at = Date.now(); if (finished && !r.done.includes(ch)) r.done.push(ch); all[slug] = r; set('bt:doc', all); };
export const shelf = () => get('bt:tu', []);
export const toggleShelf = (slug) => { const s = shelf(), i = s.indexOf(slug); if (i < 0) s.push(slug); else s.splice(i, 1); set('bt:tu', s); return i < 0; };
