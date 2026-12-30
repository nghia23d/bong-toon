// Tìm truyện: (1) ô tìm nhanh trong header (dialog #srch, dữ liệu /tim.json tải khi mở lần đầu),
// (2) trang Khám phá: tìm + lọc + sắp xếp ngay trên trình duyệt, ghi trạng thái lên địa chỉ để gửi link được.
// So chữ không phân biệt dấu và hoa thường: "ho phai thua" khớp "Hổ Phải Thua".
const d = document.documentElement, B = d.dataset.base || '', $ = (s, r = document) => r.querySelector(s), $$ = (s, r = document) => [...r.querySelectorAll(s)];
export const fold = (t) => String(t || '').normalize('NFD').replace(/[̀-ͯ]/g, '').replace(/đ/g, 'd').replace(/Đ/g, 'd').toLowerCase().trim();
// mọi từ trong câu tìm đều phải có trong chữ của truyện
export const match = (q, hay) => { const w = fold(q).split(/\s+/).filter(Boolean), h = fold(hay); return w.every((x) => h.includes(x)); };
const calm = () => matchMedia('(prefers-reduced-motion: reduce)').matches;
const esc = (t) => String(t).replace(/[&<>"]/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));

// ---------- Ô tìm nhanh ----------
const dlg = $('#srch');
if (dlg && dlg.showModal) {
  const q = $('#srch-q', dlg), out = $('#srch-out', dlg);
  let data = null;
  const load = () => data || (data = fetch(`${B}/tim.json`).then((r) => r.json()).catch(() => { data = null; return []; }));
  const draw = async () => {
    const all = await load(), t = q.value.trim();
    const hits = t ? all.filter((s) => match(t, s.find)) : all.slice(0, 6);
    const head = t ? (hits.length ? `${hits.length} truyện khớp “${esc(t)}”` : `Chưa có truyện khớp “${esc(t)}”. Thử tên nhân vật hoặc thể loại khác.`) : 'Truyện trên Nghĩa Toon';
    out.innerHTML = `<p class="srch-h">${head}</p>` + (hits.length ? `<ul class="srch-list">${hits.slice(0, 6).map((s) => `<li><a href="${B + s.url}">${s.cover ? `<img src="${B + s.cover}" alt="" width="48" height="72" loading="lazy">` : '<span class="ph"></span>'}<span><strong>${esc(s.title)}</strong><small>${esc(s.genres.join(', '))}, ${s.chapters} chương</small></span></a></li>`).join('')}</ul>` : '')
      + (t ? `<a class="srch-all" href="${B}/truyen/?q=${encodeURIComponent(t)}">Mở trang Khám phá với “${esc(t)}”</a>` : `<a class="srch-all" href="${B}/truyen/">Xem mọi truyện và bộ lọc</a>`);
  };
  let t0 = 0;
  q.addEventListener('input', () => { clearTimeout(t0); t0 = setTimeout(draw, 120); });
  const open = (e) => { e?.preventDefault(); if (dlg.open) return; dlg.showModal(); dlg.classList.remove('out'); q.focus(); q.select(); draw(); }; // mở lại: chữ cũ được chọn sẵn, gõ là thay
  const close = () => { if (!dlg.open || dlg.classList.contains('out')) return; if (calm()) return dlg.close(); dlg.classList.add('out'); setTimeout(() => { dlg.close(); dlg.classList.remove('out'); }, 180); };
  $$('[data-srch-open]').forEach((a) => a.addEventListener('click', open));
  $('[data-srch-close]', dlg).addEventListener('click', close);
  $('form', dlg).addEventListener('submit', () => dlg.close()); // đóng hộp trước khi chuyển trang để chuyển cảnh trang chạy được
  dlg.addEventListener('cancel', (e) => { e.preventDefault(); close(); }); // Esc: đóng mềm như nút Đóng
  dlg.addEventListener('keydown', (e) => { if (e.key === 'Escape') { e.preventDefault(); close(); } }); // ô type=search tự nuốt Esc đầu tiên (xóa chữ), bắt trước
  dlg.addEventListener('click', (e) => { if (e.target === dlg) close(); }); // chạm ra ngoài hộp
  addEventListener('keydown', (e) => { if (e.key === '/' && !e.target.closest('input,textarea,select,[contenteditable]') && !document.body.classList.contains('is-reader')) open(e); });
}

// ---------- Trang Khám phá ----------
const kp = $('[data-kp]');
if (kp) {
  const list = $('#kp-list'), items = $$('#kp-list > li'), empty = $('#kp-empty'), count = $('#kp-count'), reset = $('.kp-reset', kp);
  const q = $('#kp-q'), sort = $('#kp-sap-xep'), sels = $$('select[data-key]', kp), chips = $$('[data-genre]', kp);
  const P = { q: 'q', genre: 'the-loai', status: 'tinh-trang', origin: 'xuat-xu', age: 'tuoi', sort: 'sap-xep' };
  const st = { q: '', genre: '', status: '', origin: '', age: '', sort: 'moi' };
  let stats = {};
  // đọc trạng thái từ địa chỉ (link từ trang chủ: ?the-loai=Hành động, ?q=…)
  const u = new URLSearchParams(location.search);
  for (const [k, p] of Object.entries(P)) if (u.get(p)) st[k] = u.get(p);
  if (st.genre && !chips.some((b) => b.dataset.genre === st.genre)) { st.q ||= st.genre; st.genre = ''; } // nhãn cũ đã gộp (link cũ ?the-loai=Trinh thám): tìm bằng chữ
  const SORT = {
    moi: (a, b) => (b.dataset.updated || '').localeCompare(a.dataset.updated || ''),
    ten: (a, b) => a.dataset.title.localeCompare(b.dataset.title, 'vi'),
    chuong: (a, b) => b.dataset.nchap - a.dataset.nchap,
    xem: (a, b) => (stats[b.dataset.slug]?.views || 0) - (stats[a.dataset.slug]?.views || 0),
    sao: (a, b) => (stats[b.dataset.slug]?.rating_avg || 0) - (stats[a.dataset.slug]?.rating_avg || 0) || (stats[b.dataset.slug]?.rating_count || 0) - (stats[a.dataset.slug]?.rating_count || 0),
  };
  const sync = () => { // điều khiển hiện đúng trạng thái
    if (document.activeElement !== q) q.value = st.q; // đang gõ thì không đụng vào ô (giữ dấu cách cuối)
    chips.forEach((b) => b.setAttribute('aria-pressed', b.dataset.genre === st.genre));
    sels.forEach((s) => { s.value = st[s.dataset.key]; if (s.value !== st[s.dataset.key]) st[s.dataset.key] = ''; });
    if (sort.querySelector(`option[value="${st.sort}"]:not([disabled])`)) sort.value = st.sort; else st.sort = sort.value = 'moi';
  };
  const apply = (anim = true) => {
    const run = () => {
      let n = 0;
      const shown = items.filter((li) => {
        const D = li.dataset, on = (!st.q || match(st.q, D.find)) && (!st.genre || D.genres.split('|').includes(st.genre)) && (!st.status || D.status === st.status) && (!st.origin || D.origin === st.origin) && (!st.age || D.age === st.age);
        li.hidden = !on; n += on; return on;
      });
      shown.sort(SORT[st.sort] || SORT.moi).forEach((li) => list.append(li));
      count.textContent = n ? `${n} truyện` : 'Không có truyện nào';
      empty.hidden = n > 0; list.hidden = n === 0;
      const why = [st.q && `“${st.q}”`, st.genre, st.status, st.origin, st.age].filter(Boolean);
      $('#kp-empty-why').textContent = why.length ? `Không có truyện nào khớp ${why.join(', ')}. Thử bỏ bớt bộ lọc hoặc gõ từ khác.` : 'Thử bỏ bớt bộ lọc hoặc gõ từ khác.';
      reset.hidden = !why.length || !n; // trống thì đã có nút to trong khung trống
    };
    // đổi danh sách bằng chuyển cảnh mềm (thẻ trượt về chỗ mới), máy không hỗ trợ hoặc giảm chuyển động thì đổi ngay
    if (!anim || !document.startViewTransition || calm()) return run();
    items.forEach((li) => { li.style.viewTransitionName = `kp-${li.dataset.slug}`; });
    const t = document.startViewTransition(run);
    t.finished.catch(() => {}).finally(() => items.forEach((li) => { li.style.viewTransitionName = ''; }));
  };
  const save = () => { const p = new URLSearchParams(); for (const [k, v] of Object.entries(P)) if (st[k] && !(k === 'sort' && st[k] === 'moi')) p.set(v, st[k]); history.replaceState(null, '', p.size ? `?${p}` : location.pathname); };
  const set = (k, v, anim) => { st[k] = v; sync(); apply(anim); save(); };
  let t0 = 0;
  q.addEventListener('input', () => { clearTimeout(t0); t0 = setTimeout(() => set('q', q.value.trim(), false), 140); });
  q.addEventListener('keydown', (e) => { if (e.key === 'Enter') { e.preventDefault(); q.blur(); } });
  kp.addEventListener('click', (e) => { const b = e.target.closest('[data-genre]'); if (b) set('genre', b.dataset.genre); });
  sels.forEach((s) => s.addEventListener('change', () => set(s.dataset.key, s.value)));
  sort.addEventListener('change', () => set('sort', sort.value));
  const clear = () => { Object.assign(st, { q: '', genre: '', status: '', origin: '', age: '' }); sync(); apply(); save(); };
  reset.addEventListener('click', clear); $('[data-kp-clear]').addEventListener('click', clear);
  // có lượt xem / đánh giá (SITE.api, stats.js) thì mở thêm hai cách sắp xếp
  document.addEventListener('bt:stats', (e) => { stats = e.detail; $$('option[value=xem],option[value=sao]', sort).forEach((o) => { o.hidden = o.disabled = false; }); if (u.get('sap-xep')) st.sort = u.get('sap-xep'); sync(); apply(false); });
  sync(); apply(false);
}
