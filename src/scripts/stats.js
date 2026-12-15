// Lượt xem và đánh giá, chỉ chạy khi SITE.api có địa chỉ Worker (Base.astro ghi vào <html data-api>).
// Không có api, hoặc Worker lỗi / chậm: không hiện gì, không báo lỗi (không bao giờ hiện số giả).
// Gửi lượt xem: mỗi chương một lần mỗi phiên, khi đã đọc tới ~30% hoặc ở lại 10 giây. Body là chuỗi (text/plain) để khỏi phải hỏi CORS trước.
const d = document.documentElement, api = d.dataset.api, $ = (s, r = document) => r.querySelector(s), $$ = (s, r = document) => [...r.querySelectorAll(s)];
// 950 → "950", 1234 → "1,2K", 2500000 → "2,5M"
export const compact = (n) => { const f = (x, u) => `${(Math.round(x * 10) / 10).toString().replace('.', ',')}${u}`; return n < 1000 ? String(n) : n < 999950 ? f(n / 1e3, 'K') : f(n / 1e6, 'M'); };
const num = (x) => (Math.round(x * 10) / 10).toString().replace('.', ',');
const STAR = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="m12 2.8 2.8 5.9 6.4.8-4.7 4.4 1.2 6.4L12 17.2l-5.7 3.1 1.2-6.4-4.7-4.4 6.4-.8z"/></svg>';
const call = (path, body) => fetch(api + path, { method: body ? 'POST' : 'GET', body: body && JSON.stringify(body), keepalive: !!body, signal: AbortSignal.timeout?.(6000) }).then((r) => (r.ok ? r.json() : Promise.reject(r.status)));
const mine = () => { try { return JSON.parse(localStorage.getItem('bt:sao')) || {}; } catch (e) { return {}; } };

if (api) {
  // Gửi lượt xem chương
  const strip = $('#strip');
  if (strip) {
    const { slug } = strip.dataset, ch = +strip.dataset.ch, key = `bt:xem:${slug}:${ch}`;
    let sent = false; try { sent = !!sessionStorage.getItem(key); } catch (e) {}
    const send = () => { if (sent) return; sent = true; try { sessionStorage.setItem(key, '1'); } catch (e) {} call('/view', { slug, ch }).catch(() => {}); removeEventListener('scroll', onScroll); };
    const onScroll = () => { if (scrollY / Math.max(1, d.scrollHeight - innerHeight) > 0.3) send(); };
    if (!sent) { addEventListener('scroll', onScroll, { passive: true }); setTimeout(() => { if (!document.hidden) send(); }, 10000); }
  }

  // Lấy số liệu cho mọi truyện có trên trang
  const slugs = [...new Set($$('[data-stat],[data-rate],[data-chaps],[data-stat-slug]').map((e) => e.dataset.stat || e.dataset.rate || e.dataset.chaps || e.dataset.statSlug))];
  if (slugs.length) call(`/stats?slugs=${slugs.map(encodeURIComponent).join(',')}`).then((S) => {
    const line = (s) => [s.rating_count ? `<span class="stat-star">${STAR}${num(s.rating_avg)}</span>` : '', s.views ? `<span>${compact(s.views)} lượt xem</span>` : ''].filter(Boolean).join('');
    $$('[data-stat]').forEach((e) => { const s = S[e.dataset.stat]; const h = s && line(s); if (h) { e.innerHTML = h; e.hidden = false; } });
    $$('[data-chaps]').forEach((ol) => { const c = S[ol.dataset.chaps]?.chapters || {}; $$('[data-chv]', ol).forEach((e) => { const v = c[e.dataset.chv]; if (v) { e.textContent = `${compact(v)} lượt xem`; e.hidden = false; } }); });
    $$('[data-rate]').forEach((box) => rate(box, S[box.dataset.rate] || { views: 0, rating_avg: 0, rating_count: 0 }));
    window.btStats = S;
    document.dispatchEvent(new CustomEvent('bt:stats', { detail: S }));
  }).catch(() => {});
}

// Ô đánh giá ở trang truyện: điểm trung bình (sao lẻ nửa), số lượt chấm, lượt xem; chấm 1–5 sao bằng nhóm radio (bàn phím: ← →).
function rate(box, s) {
  const slug = box.dataset.rate, form = $('.rate-in', box), msg = $('.rate-msg', box);
  const show = (s) => {
    $('.rate-num', box).textContent = s.rating_count ? num(s.rating_avg) : '–';
    $('.rate-stars', box).style.setProperty('--v', s.rating_count ? Math.round(s.rating_avg * 2) / 2 : 0);
    $('.rate-stars', box).setAttribute('aria-label', s.rating_count ? `Trung bình ${num(s.rating_avg)} trên 5 sao` : 'Chưa có đánh giá');
    $('.rate-count', box).textContent = s.rating_count ? `${s.rating_count} lượt chấm` : 'Chưa có ai chấm, bạn chấm đầu tiên nhé';
    const v = $('.rate-views', box); v.hidden = !s.views; v.textContent = s.views ? `${compact(s.views)} lượt xem` : '';
  };
  show(s);
  const my = mine()[slug];
  if (my) { const r = $(`input[value="${my}"]`, form); if (r) r.checked = true; msg.textContent = `Bạn đã chấm ${my} sao. Chọn lại để đổi.`; }
  form.addEventListener('change', (e) => {
    const stars = +e.target.value; msg.textContent = 'Đang gửi…';
    call('/rate', { slug, stars }).then((r) => {
      const m = mine(); m[slug] = stars; try { localStorage.setItem('bt:sao', JSON.stringify(m)); } catch (_) {}
      if (r[slug]) show(r[slug]);
      msg.textContent = `Cảm ơn bạn, đã lưu ${stars} sao.`;
    }).catch(() => { msg.textContent = 'Chưa gửi được, bạn thử lại sau nhé.'; const was = mine()[slug], r = was && $(`input[value="${was}"]`, form); if (r) r.checked = true; else e.target.checked = false; });
  });
  box.hidden = false;
}
