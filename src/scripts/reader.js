// Trang đọc chương: thanh tiến độ, nhớ vị trí đang đọc, hiện dần khung và lời thoại khi cuộn tới,
// thanh trên (có nút chuyển chương) tự ẩn khi cuộn xuống (chạm vào tranh để bật/tắt), nút lên đầu / xuống cuối, phím ← → đổi chương, chọn chương bằng ô chọn.
import { reads, saveRead } from './store.js';
const strip = document.getElementById('strip');
if (strip) {
  // Ảnh khung: giải đường dẫn (xem k() ở [chap].astro); chặn menu chuột phải / kéo thả ảnh để khó lưu tranh
  strip.querySelectorAll('img[data-k]').forEach((im) => { im.src = [...atob(im.dataset.k)].reverse().join(''); im.removeAttribute('data-k'); });
  strip.addEventListener('contextmenu', (e) => { if (e.target.closest('.panel')) e.preventDefault(); });
  strip.addEventListener('dragstart', (e) => e.preventDefault());
  const { slug } = strip.dataset, ch = +strip.dataset.ch, prog = document.getElementById('prog'), fab = document.getElementById('fab'), end = document.getElementById('end');
  const bars = [document.getElementById('rbar'), fab];
  const max = () => Math.max(1, document.documentElement.scrollHeight - innerHeight), pos = () => Math.min(1, scrollY / max());

  // Mở lại đúng chỗ đang đọc dở của chương này (không áp dụng khi link có #, hoặc đã đọc gần hết)
  const r = reads()[slug];
  if (r?.ch === ch && r.pos > 0.03 && r.pos < 0.95 && !location.hash) addEventListener('load', () => scrollTo({ top: r.pos * max(), behavior: 'instant' }), { once: true });

  // Hiện dần từng khung; khung đầu hiện ngay để không trễ ảnh lớn nhất
  const io = new IntersectionObserver((es) => es.forEach((e) => { if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); } }), { rootMargin: '0px 0px -12% 0px' });
  strip.querySelectorAll('.panel').forEach((p, i) => { if (i === 0) p.classList.add('in'); else io.observe(p); });
  io.observe(end);

  // Tải trước ảnh của các khung sắp tới (cách ~3 màn hình) để cuộn tới đâu có ảnh tới đó, không phải đứng chờ
  const pre = new IntersectionObserver((es) => es.forEach((e) => { if (e.isIntersecting) { e.target.loading = 'eager'; pre.unobserve(e.target); } }), { rootMargin: '300% 0px' });
  strip.querySelectorAll('.panel img[loading=lazy]').forEach((im) => pre.observe(im));
  // Gần hết chương thì tải trước trang chương sau
  const nx = document.querySelector('.rnav a[rel=next]');
  if (nx) new IntersectionObserver((es, o) => { if (es[0].isIntersecting) { const l = document.createElement('link'); l.rel = 'prefetch'; l.href = nx.href; document.head.append(l); o.disconnect(); } }).observe(end);

  let last = scrollY, tick = 0, saveT = 0, hidden = false;
  const hide = (h) => { if (h === hidden) return; hidden = h; bars.forEach((b) => b.classList.toggle('hide', h)); };
  const onScroll = () => {
    tick = 0; const y = scrollY, p = pos();
    prog.style.setProperty('--p', p); // thanh tiến độ dài ra theo chỗ đang đọc
    if (Math.abs(y - last) > 6) { hide(y > last && y > 200 && p < 0.98); last = y; } // cuộn xuống: ẩn thanh cho thoáng; cuộn lên hoặc gần hết chương: hiện lại
    fab.classList.toggle('top', y < 400);
    clearTimeout(saveT); saveT = setTimeout(() => saveRead(slug, ch, +p.toFixed(3), p > 0.9), 250);
  };
  addEventListener('scroll', () => { if (!tick) tick = requestAnimationFrame(onScroll); }, { passive: true });
  onScroll();

  document.getElementById('toTop').addEventListener('click', () => scrollTo({ top: 0 }));
  document.getElementById('toEnd').addEventListener('click', () => end.scrollIntoView({ block: 'center' }));
  strip.addEventListener('click', (e) => { if (!e.target.closest('a,button,select,.strip-end')) hide(!hidden); }); // chạm vào tranh: bật/tắt thanh như app đọc truyện
  document.getElementById('chapSel').addEventListener('change', (e) => { location.href = (document.documentElement.dataset.base || '') + e.target.value; });
  addEventListener('keydown', (e) => {
    if (e.target.closest('select,input,textarea') || e.metaKey || e.ctrlKey || e.altKey) return;
    const a = document.querySelector(e.key === 'ArrowRight' ? '.rnav a[rel=next]' : e.key === 'ArrowLeft' ? '.rnav a[rel=prev]' : 'x-none');
    if (a) a.click();
  });
}
