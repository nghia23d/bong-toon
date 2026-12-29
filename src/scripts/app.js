// Chạy ở mọi trang: đổi sáng/tối, menu, hồ sơ nhân vật, hàng vuốt ngang, nút "Đọc tiếp" + hàng Đọc tiếp, dấu chương đã đọc, tủ truyện, báo bản mới.
// Tìm kiếm ở search.js, lượt xem / đánh giá ở stats.js.
import { reads, shelf, toggleShelf } from './store.js';
const d = document.documentElement, B = d.dataset.base || '', $ = (s, r = document) => r.querySelector(s), $$ = (s, r = document) => [...r.querySelectorAll(s)];
const keep = (k, v) => { try { localStorage.setItem(k, v); } catch (e) {} };

// Sáng / tối: chưa chọn thì theo máy (đặt sẵn trong Base.astro); bấm nút thì nhớ lựa chọn.
// Đổi màu bằng một vòng tròn lan ra từ nút (View Transitions), máy không hỗ trợ hoặc giảm chuyển động thì đổi ngay.
const meta = $('#themeColor');
const apply = (toi) => { if (toi) d.dataset.theme = 'toi'; else delete d.dataset.theme; if (meta) meta.content = toi ? '#0E1022' : '#FFFFFF'; };
$$('[data-theme-btn]').forEach((b) => b.addEventListener('click', () => {
  const toi = d.dataset.theme !== 'toi'; keep('bt:theme', toi ? 'toi' : 'sang');
  if (!document.startViewTransition || matchMedia('(prefers-reduced-motion: reduce)').matches) return apply(toi);
  const r = b.getBoundingClientRect(), x = r.left + r.width / 2, y = r.top + r.height / 2, R = Math.hypot(Math.max(x, innerWidth - x), Math.max(y, innerHeight - y));
  d.classList.add('vt-theme');
  const t = document.startViewTransition(() => apply(toi));
  t.ready.then(() => d.animate({ clipPath: [`circle(0 at ${x}px ${y}px)`, `circle(${R}px at ${x}px ${y}px)`] }, { duration: 520, easing: 'cubic-bezier(.2,.8,.2,1)', pseudoElement: '::view-transition-new(root)' })).catch(() => {}); // chuyển trang ngay giữa chừng thì hiệu ứng bị hủy, bỏ qua
  t.finished.catch(() => {}).finally(() => d.classList.remove('vt-theme'));
}));
matchMedia('(prefers-color-scheme: dark)').addEventListener('change', (e) => { let t = null; try { t = localStorage.getItem('bt:theme'); } catch (_) {} if (!t) apply(e.matches); });

// Menu điện thoại: nút ba gạch mở/đóng; đóng khi chọn mục, chạm ra ngoài hoặc bấm Esc
const nb = $('.nav-btn'), menu = $('#menu');
if (nb && menu) {
  const isOpen = () => nb.getAttribute('aria-expanded') === 'true';
  const set = (o) => { nb.setAttribute('aria-expanded', o); nb.setAttribute('aria-label', o ? 'Đóng menu' : 'Mở menu'); menu.classList.toggle('open', o); if (o) $('a', menu)?.focus(); };
  nb.addEventListener('click', () => set(!isOpen()));
  menu.addEventListener('click', (e) => { if (e.target.closest('a')) set(false); });
  // chạm ra ngoài khi menu đang mở: chỉ đóng menu, không bấm nhầm vào link nằm bên dưới
  document.addEventListener('click', (e) => { if (isOpen() && !e.target.closest('#menu,.nav-btn')) { e.preventDefault(); e.stopPropagation(); set(false); } }, true);
  addEventListener('keydown', (e) => { if (e.key === 'Escape' && isOpen()) { set(false); nb.focus(); } });
}

// Hồ sơ nhân vật (trang truyện): thẻ chọn nhân vật và thẻ mục trong từng hồ sơ, theo chuẩn tab (← → Home End).
const prof = $('[data-prof]');
if (prof) {
  const pick = (tab) => { // chọn một tab trong tablist của nó, hiện bảng tương ứng
    $$('[role=tab]', tab.parentElement).forEach((t) => { const on = t === tab; t.setAttribute('aria-selected', on); t.tabIndex = on ? 0 : -1; document.getElementById(t.getAttribute('aria-controls'))?.classList.toggle('on', on); });
  };
  prof.addEventListener('click', (e) => { const t = e.target.closest('[role=tab]'); if (t) pick(t); });
  prof.addEventListener('keydown', (e) => {
    const t = e.target.closest('[role=tab]'); if (!t) return;
    const all = $$('[role=tab]', t.parentElement), i = all.indexOf(t), n = { ArrowRight: i + 1, ArrowDown: i + 1, ArrowLeft: i - 1, ArrowUp: i - 1, Home: 0, End: all.length - 1 }[e.key];
    if (n === undefined) return; e.preventDefault(); const to = all[(n + all.length) % all.length]; pick(to); to.focus();
  });
  // Link #nv-<id> (từ thẻ nhân vật ở trang chủ): mở đúng hồ sơ rồi cuộn tới
  const fromHash = () => { const t = location.hash.startsWith('#nv-') && $(`[data-nv="${CSS.escape(location.hash.slice(4))}"]`, prof); if (t) { pick(t); t.scrollIntoView({ block: 'start' }); } };
  fromHash(); addEventListener('hashchange', fromHash);
}

// Hàng vuốt ngang (Rail.astro): thanh nhỏ cho biết đang ở đâu, nút lùi / tiếp (máy có chuột), mờ mép khi còn thẻ phía sau
const calm = () => matchMedia('(prefers-reduced-motion: reduce)').matches;
const rail = (r) => {
  const tr = $('.rail-track', r), [prev, next] = $$('.rail-btn', r);
  const upd = () => {
    const max = tr.scrollWidth - tr.clientWidth, x = tr.scrollLeft;
    r.classList.toggle('is-flat', max < 4); r.classList.toggle('at-start', x < 4); r.classList.toggle('at-end', x > max - 4);
    r.style.setProperty('--rw', Math.min(1, tr.clientWidth / Math.max(1, tr.scrollWidth))); r.style.setProperty('--rx', max > 0 ? x / max : 0);
    prev.disabled = x < 4; next.disabled = x > max - 4;
  };
  [prev, next].forEach((b) => b.addEventListener('click', () => tr.scrollBy({ left: +b.dataset.dir * tr.clientWidth * 0.85, behavior: calm() ? 'auto' : 'smooth' })));
  tr.addEventListener('scroll', () => requestAnimationFrame(upd), { passive: true });
  new ResizeObserver(upd).observe(tr); upd();
};

// Nút "Đọc tiếp chương N" khi đang đọc dở; dấu đã đọc và đang đọc trong danh sách chương
const R = reads();
$$('[data-continue]').forEach((a) => { const r = R[a.dataset.continue]; if (!r?.ch) return; a.setAttribute('href', a.getAttribute('href').replace(/chuong-\d+\/$/, `chuong-${r.ch}/`)); a.textContent = `Đọc tiếp chương ${r.ch}`; });
$$('[data-chaps]').forEach((ol) => { const r = R[ol.dataset.chaps]; if (!r) return;
  $$('a[data-ch]', ol).forEach((a) => { const n = +a.dataset.ch; if (r.done?.includes(n)) { a.classList.add('is-read'); a.setAttribute('aria-label', `${a.textContent.trim()} (đã đọc)`); } else if (n === r.ch) a.classList.add('is-now'); }); });

// Trang chủ: hàng "Đọc tiếp" từ lịch sử đọc trên máy (chỗ đã giữ sẵn nhờ <html data-reads>, xem Base.astro)
const esc = (t) => String(t).replace(/[&<>"]/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
// Đọc tới đâu: đang ở chương 2 thì nói "Đang đọc chương 2/10", không nói "đã đọc 0 chương" (chương chỉ tính là xong khi đọc hết)
const toi = (s, r) => { const xong = r?.done?.length || 0, ch = r?.ch || 0, het = s.total && xong >= s.total; return { pt: s.total ? Math.round((het ? 1 : Math.max(xong, ch ? ch - .5 : 0) / s.total) * 100) : 0, chu: het ? `Đã đọc hết ${s.total} chương` : ch ? `Đang đọc chương ${ch}/${s.total}` : `Đã lưu, chưa đọc chương nào` }; };
const thanh = (t) => `<span class="shelf-bar" role="img" aria-label="${t.chu}"><i style="width:${t.pt}%"></i></span>`;
const dt = $('#doc-tiep');
if (dt) {
  const S = JSON.parse(dt.dataset.stories), list = Object.entries(R).map(([slug, r]) => ({ s: S.find((x) => x.slug === slug), r })).filter((x) => x.s && x.s.total).sort((a, b) => (b.r.at || 0) - (a.r.at || 0));
  $('#doc-tiep-list').innerHTML = list.map(({ s, r }) => {
    const c = s.chaps.find((x) => x.n === r.ch) || s.chaps[0], t = toi(s, r);
    return `<li><a class="cont-card" href="${B + c.url}"><span class="cont-cover">${s.cover ? `<img src="${B + s.cover}" alt="" width="800" height="1200" loading="lazy" decoding="async">` : ''}</span><span class="cont-txt"><small>${esc(s.title)}</small><strong>Chương ${c.n}: ${esc(c.title)}</strong>${thanh(t)}<small>${t.chu}</small></span></a></li>`;
  }).join('');
  dt.classList.toggle('is-on', list.length > 0);
  if (!list.length) d.removeAttribute('data-reads');
}
$$('[data-rail]').forEach(rail);

// Bấm thẻ truyện / bìa Đề cử: bìa "bay" sang bìa ở trang truyện (chuyển cảnh giữa hai trang, tên "bia" trong global.css).
// Tên chuyển cảnh phải là duy nhất trên trang, nên chỉ gắn cho đúng ảnh vừa bấm; quay lại bằng nút Back thì gỡ tên.
const vtOff = () => $$('[data-vt-cover],#bia').forEach((im) => { im.style.viewTransitionName = ''; });
addEventListener('click', (e) => {
  const a = e.target.closest('a[data-vt]');
  if (!a || e.defaultPrevented || e.button || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return;
  const im = a.querySelector('[data-vt-cover]') || a.closest('[data-vt-box]')?.querySelector('[data-vt-cover]');
  vtOff(); if (!im) return;
  $$('#bia').forEach((b) => { b.style.viewTransitionName = 'none'; }); // đang ở trang truyện, bấm truyện khác: nhường tên cho thẻ vừa bấm
  im.style.viewTransitionName = 'bia';
});
addEventListener('pageshow', vtOff);

// Banner trang chủ (Banner.astro): bấm khung nào khung đó mở ra; máy tính thì rê chuột vào cũng mở. Không tự chạy. Cuộn khỏi màn hình thì dừng mọi chuyển động.
const bn = $('[data-bn]');
if (bn) {
  new IntersectionObserver(([en]) => bn.classList.toggle('is-off', !en.isIntersecting)).observe(bn);
  const khung = $$('.bn-o', bn), re = matchMedia('(hover:hover) and (min-width:861px)');
  let lan = 0;
  const mo = async (k) => {
    const l = ++lan; if (k.classList.contains('on')) return;
    await Promise.race([Promise.all($$('img', k).map((im) => { im.loading = 'eager'; return im.decode().catch(() => {}); })), new Promise((r) => setTimeout(r, 1500))]); // tranh tải xong rồi mới mở, khỏi lộ khung trống
    if (l !== lan) return; // trong lúc chờ đã chọn khung khác
    khung.forEach((x) => { const on = x === k; x.classList.toggle('on', on); $('.bn-mo', x).setAttribute('aria-expanded', on); });
  };
  khung.forEach((k) => {
    let cho = 0;
    $('.bn-mo', k).addEventListener('click', async (e) => {
      await mo(k);
      if (!e.detail) $('h2 a', k).focus({ preventScroll: true }); // mở bằng bàn phím: nút vừa ẩn đi, chuyển tiêu điểm vào tên truyện
      if (!re.matches) setTimeout(() => k.scrollIntoView({ block: 'nearest', behavior: calm() ? 'auto' : 'smooth' }), 520); // điện thoại: khung trên vừa thu lại
    });
    // Phải nhúc nhích chuột trong khung mới tính là muốn xem; cuộn trang ngang qua thì thôi
    k.addEventListener('pointermove', (e) => { if (e.pointerType === 'mouse' && re.matches && !cho && !k.classList.contains('on')) cho = setTimeout(() => { cho = 0; mo(k); }, 130); }, { passive: true });
    k.addEventListener('pointerleave', () => { clearTimeout(cho); cho = 0; });
  });
  // Tranh khung đóng giải mã sẵn lúc máy rảnh để lần mở đầu tiên không khựng
  (window.requestIdleCallback || setTimeout)(() => $$('.bn-nen,.bn-nv', bn).forEach((im) => { im.loading = 'eager'; im.decode().catch(() => {}); }));
  // Chuột: nền và nhân vật của khung đang mở lệch nhau vài px cho có chiều sâu. Mỗi khung hình đi thêm một phần quãng còn lại nên êm, tới nơi thì dừng hẳn.
  if (re.matches && !calm()) {
    let tx = 0, ty = 0, x = 0, y = 0, chay = 0, o;
    const nhich = () => {
      x += (tx - x) * .09; y += (ty - y) * .09;
      const k = $('.bn-o.on', bn); $('.bn-nen', k).style.translate = `${x * 9}px ${y * 6}px`; $('.bn-nv', k).style.translate = `${x * -14}px ${y * -6}px`;
      chay = Math.abs(tx - x) + Math.abs(ty - y) > .004 ? requestAnimationFrame(nhich) : 0;
    };
    bn.addEventListener('pointerenter', () => { o = bn.getBoundingClientRect(); });
    bn.addEventListener('pointermove', (e) => { if (!o) return; tx = (e.clientX - o.left) / o.width * 2 - 1; ty = Math.max(-1, Math.min(1, (e.clientY - o.top) / o.height * 2 - 1)); if (!chay) chay = requestAnimationFrame(nhich); }, { passive: true });
  }
}
// Hàng chip cuộn ngang ([data-fade]): mờ mép phải chỉ khi còn chip phía sau
$$('[data-fade]').forEach((el) => { const upd = () => el.classList.toggle('at-end', el.scrollLeft + el.clientWidth >= el.scrollWidth - 4); el.addEventListener('scroll', upd, { passive: true }); new ResizeObserver(upd).observe(el); upd(); });

// Lưu vào tủ truyện
$$('[data-save]').forEach((b) => { const slug = b.dataset.save, show = (on) => { b.setAttribute('aria-pressed', on); b.textContent = on ? 'Đã lưu vào tủ ✓' : 'Lưu vào tủ truyện'; }; show(shelf().includes(slug)); b.addEventListener('click', () => show(toggleShelf(slug))); });

// Trang tủ truyện: truyện đã lưu hoặc đang đọc dở
const box = $('#shelf');
if (box) {
  const S = JSON.parse(box.dataset.stories), saved = shelf(), list = S.filter((s) => saved.includes(s.slug) || R[s.slug]).sort((a, b) => (R[b.slug]?.at || 0) - (R[a.slug]?.at || 0)); // đang đọc đứng trước, mới lưu đứng sau
  box.innerHTML = list.length ? list.map((s) => {
    const r = R[s.slug], t = toi(s, r), cur = r?.ch && s.chaps.find((c) => c.n === r.ch);
    return `<article class="shelf-card">${s.cover ? `<img src="${B + s.cover}" alt="" width="110" height="165" loading="lazy">` : '<span class="ph"></span>'}<div><h2><a href="${B + s.url}" style="text-decoration:none">${esc(s.title)}</a></h2><p>${esc(s.tagline)}</p>
      ${thanh(t)}<p>${t.chu}${cur && t.pt < 100 ? `: ${esc(cur.title)}` : ''}</p>
      <div class="cta">${s.total ? `<a class="btn btn-main" href="${B + (cur ? cur.url : s.chaps[0].url)}">${cur ? `Đọc tiếp chương ${cur.n}` : 'Đọc từ chương 1'}</a>` : `<a class="btn btn-line" href="${B + s.url}">Xem trang truyện</a>`}</div></div></article>`;
  }).join('') : `<p class="prose">Tủ còn trống. Mở một truyện rồi bấm “Lưu vào tủ truyện”, hoặc cứ đọc, web sẽ tự nhớ.</p><div class="cta"><a class="btn btn-main" href="${B}/truyen/">Khám phá truyện</a></div>`;
  const chua = S.filter((s) => s.total && !list.includes(s)); // gợi ý truyện chưa đọc, tủ trống cũng có thứ để bấm
  if (chua.length) box.insertAdjacentHTML('afterend', `<h2 class="tu-chua">Truyện khác để đọc</h2><ul class="stories">${chua.slice(0, 6).map((s) => `<li><a class="story-card" href="${B + s.url}"><span class="story-card-cover">${s.cover ? `<img src="${B + s.cover}" alt="" width="400" height="600" loading="lazy">` : ''}<em aria-hidden="true">${esc(s.tagline)}</em></span><span class="story-card-txt"><strong>${esc(s.title)}</strong><small>${s.total} chương</small></span></a></li>`).join('')}</ul>`);
}

// Có bản mới: so mã bản dựng của trang với /version.json khi mở trang, khi quay lại tab và mỗi 5 phút.
// Trang đọc không bao giờ tự tải lại (mất chỗ đang đọc); trang khác tự tải lại nếu tab đang ẩn hoặc người đọc để yên hơn 2 phút.
const build = d.dataset.build;
if (build) {
  // Nhớ bản mới nhất đã thấy (bt:ban): trang khác còn giữ HTML cũ trong bộ nhớ đệm (GitHub Pages giữ 10 phút) sẽ tự tải lại ngay từ <head> (Base.astro).
  const ban = (v) => { try { const o = localStorage.getItem('bt:ban'); if (!o || parseInt(v, 36) > parseInt(o, 36)) localStorage.setItem('bt:ban', v); } catch (e) {} };
  const reloadOnce = (v) => { try { if (sessionStorage.getItem('bt:rl') === v) return false; sessionStorage.setItem('bt:rl', v); } catch (e) { return false; } location.reload(); return true; };
  ban(build);
  let idle = Date.now(), toast = null, first = true;
  ['pointerdown', 'keydown', 'scroll'].forEach((ev) => addEventListener(ev, () => { idle = Date.now(); }, { passive: true }));
  const show = () => {
    toast = document.createElement('div'); toast.className = 'toast'; toast.setAttribute('role', 'status');
    toast.innerHTML = '<span>Có bản mới của web</span><button class="toast-go" type="button">Tải lại</button><button class="toast-x" type="button" aria-label="Đóng thông báo">×</button>';
    $('.toast-go', toast).addEventListener('click', () => location.reload());
    $('.toast-x', toast).addEventListener('click', () => { toast.classList.add('out'); setTimeout(() => toast.remove(), 300); }); // toast vẫn giữ trong biến: đóng rồi thì không hiện lại trong lần mở trang này
    document.body.append(toast);
  };
  const check = async () => {
    if (toast) return;
    const f = first; first = false;
    try {
      const r = await fetch(`${B}/version.json`, { cache: 'no-store' }); if (!r.ok) return;
      const { v } = await r.json(); if (!v || parseInt(v, 36) <= parseInt(build, 36)) return;
      ban(v);
      if (f && reloadOnce(v)) return; // vừa mở trang mà đã có bản mới: tải lại luôn, chưa mất gì
      if (!document.body.classList.contains('is-reader') && (document.hidden || Date.now() - idle > 120000)) return location.reload();
      show();
    } catch (e) {}
  };
  check();
  setInterval(check, 5 * 60 * 1000);
  document.addEventListener('visibilitychange', () => { if (!document.hidden) check(); });
}
