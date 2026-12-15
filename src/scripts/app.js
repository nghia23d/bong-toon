// Chạy ở mọi trang: đổi sáng/tối, tuyết rơi, nút "Đọc tiếp", dấu chương đã đọc, lưu tủ truyện, trang tủ truyện.
import { reads, shelf, toggleShelf } from './store.js';
const d = document.documentElement, B = d.dataset.base || '', $ = (s, r = document) => r.querySelector(s), $$ = (s, r = document) => [...r.querySelectorAll(s)];
const keep = (k, v) => { try { localStorage.setItem(k, v); } catch (e) {} };

// Sáng / tối (sáng là mặc định)
$('#themeBtn')?.addEventListener('click', () => { const toi = d.dataset.theme !== 'toi'; if (toi) d.dataset.theme = 'toi'; else delete d.dataset.theme; keep('bt:theme', toi ? 'toi' : 'sang'); });

// Tuyết: 12 bông nhỏ, chậm, mờ. Tắt được; không tạo khi người dùng bật giảm chuyển động hoặc đang ở trang đọc.
const snow = $('#snow'), sb = $('#snowBtn'), rnd = (a, b) => (a + Math.random() * (b - a)).toFixed(1);
const makeSnow = () => {
  if (!snow || snow.childElementCount || matchMedia('(prefers-reduced-motion: reduce)').matches || document.body.classList.contains('is-reader')) return;
  for (let i = 0; i < 12; i++) { const f = document.createElement('i'); f.style.cssText = `left:${rnd(i * 8.3, i * 8.3 + 6)}%;--s:${rnd(4, 8)}px;--t:${rnd(14, 26)}s;--d:-${rnd(0, 20)}s;--x:${rnd(-30, 30)}px`; snow.append(f); }
};
if (sb) {
  const on = () => d.dataset.tuyet !== '0';
  sb.setAttribute('aria-pressed', on()); if (on()) makeSnow();
  sb.addEventListener('click', () => { const now = !on(); if (now) delete d.dataset.tuyet; else d.dataset.tuyet = '0'; sb.setAttribute('aria-pressed', now); if (now) makeSnow(); keep('bt:tuyet', now ? '1' : '0'); });
}

// Nút "Đọc tiếp chương N" khi đang đọc dở; dấu đã đọc và đang đọc trong danh sách chương
const R = reads();
$$('[data-continue]').forEach((a) => { const r = R[a.dataset.continue]; if (!r?.ch) return; a.setAttribute('href', a.getAttribute('href').replace(/chuong-\d+\/$/, `chuong-${r.ch}/`)); a.textContent = `Đọc tiếp chương ${r.ch}`; });
$$('[data-chaps]').forEach((ol) => { const r = R[ol.dataset.chaps]; if (!r) return;
  $$('a[data-ch]', ol).forEach((a) => { const n = +a.dataset.ch; if (r.done?.includes(n)) { a.classList.add('is-read'); a.setAttribute('aria-label', `${a.textContent.trim()} (đã đọc)`); } else if (n === r.ch) a.classList.add('is-now'); }); });

// Lưu vào tủ truyện
$$('[data-save]').forEach((b) => { const slug = b.dataset.save, show = (on) => { b.setAttribute('aria-pressed', on); b.textContent = on ? 'Đã lưu vào tủ ✓' : 'Lưu vào tủ truyện'; }; show(shelf().includes(slug)); b.addEventListener('click', () => show(toggleShelf(slug))); });

// Trang tủ truyện: truyện đã lưu hoặc đang đọc dở
const box = $('#shelf');
if (box) {
  const S = JSON.parse(box.dataset.stories), saved = shelf(), list = S.filter((s) => saved.includes(s.slug) || R[s.slug]);
  const esc = (t) => String(t).replace(/[&<>"]/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
  box.innerHTML = list.length ? list.map((s) => {
    const r = R[s.slug], done = r?.done?.length || 0, cur = r?.ch && s.chaps.find((c) => c.n === r.ch);
    return `<article class="shelf-card">${s.cover ? `<img src="${B + s.cover}" alt="" width="110" height="165" loading="lazy">` : '<span class="ph"></span>'}<div><h2><a href="${B + s.url}" style="text-decoration:none">${esc(s.title)}</a></h2><p>${esc(s.tagline)}</p>
      <div class="shelf-bar" role="img" aria-label="Đã đọc ${done} trên ${s.total} chương"><i style="width:${Math.round(done / s.total * 100)}%"></i></div><p>Đã đọc ${done}/${s.total} chương${cur ? ` · đang ở chương ${cur.n}: ${esc(cur.title)}` : ''}</p>
      <div class="cta"><a class="btn btn-main" href="${B + (cur ? cur.url : s.chaps[0].url)}">${cur ? `Đọc tiếp chương ${cur.n}` : 'Đọc từ chương 1'}</a></div></div></article>`;
  }).join('') : `<p class="prose">Tủ còn trống. Mở một truyện rồi bấm “Lưu vào tủ truyện”, hoặc cứ đọc, web sẽ tự nhớ.</p><div class="cta"><a class="btn btn-main" href="${B}/">Xem truyện</a></div>`;
}
