// Lượt xem và đánh giá, chỉ chạy khi SITE.api có giá trị (Base.astro ghi vào <html data-api>):
//   'abacus' = bộ đếm miễn phí abacus.jasoncameron.dev (không cần tài khoản, số thật, mỗi máy chấm sao một lần);
//   'https://…' = Cloudflare Worker riêng trong worker/ (chặn trùng theo ngày, đổi được số sao).
// Không có api, hoặc Worker lỗi / chậm: không hiện gì, không báo lỗi (không bao giờ hiện số giả).
// Gửi lượt xem: mỗi chương một lần mỗi phiên, khi đã đọc tới ~30% hoặc ở lại 10 giây. Body là chuỗi (text/plain) để khỏi phải hỏi CORS trước.
const d = document.documentElement, api = d.dataset.api, $ = (s, r = document) => r.querySelector(s), $$ = (s, r = document) => [...r.querySelectorAll(s)];
// 950 → "950", 1234 → "1,2K", 2500000 → "2,5M"
export const compact = (n) => { const f = (x, u) => `${(Math.round(x * 10) / 10).toString().replace('.', ',')}${u}`; return n < 1000 ? String(n) : n < 999950 ? f(n / 1e3, 'K') : f(n / 1e6, 'M'); };
const num = (x) => (Math.round(x * 10) / 10).toString().replace('.', ',');
const STAR = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="m12 2.8 2.8 5.9 6.4.8-4.7 4.4 1.2 6.4L12 17.2l-5.7 3.1 1.2-6.4-4.7-4.4 6.4-.8z"/></svg>';
const call = (path, body) => fetch(api + path, { method: body ? 'POST' : 'GET', body: body && JSON.stringify(body), keepalive: !!body, signal: AbortSignal.timeout?.(6000) }).then((r) => (r.ok ? r.json() : Promise.reject(r.status)));
// Abacus: mỗi số là một khóa đếm. v-<slug> lượt xem truyện, v-<slug>-<chương> lượt xem chương, r-<slug>-<1..5> số người chấm mấy sao.
const AB = 'https://abacus.jasoncameron.dev', NS = /^(localhost|127\.0\.0\.1)$/.test(location.hostname) ? 'nghiatoon-dev' : 'nghiatoon'; // chạy thử ở máy không cộng vào số thật
// Abacus giới hạn 30 yêu cầu / 10 giây mỗi máy: nhớ tạm số đã lấy 2 phút trong phiên, bị từ chối (429) thì đợi rồi thử lại một lần
const memo = (k, v) => { try { if (v === undefined) { const x = JSON.parse(sessionStorage.getItem('bt:ab:' + k)); return x && Date.now() - x.t < 120000 ? x.v : undefined; } sessionStorage.setItem('bt:ab:' + k, JSON.stringify({ v, t: Date.now() })); } catch (e) {} return v; };
let dem = 0; const nhip = () => { const t = Math.floor(dem++ / 28) * 10500; return t ? new Promise((ok) => setTimeout(ok, t)) : Promise.resolve(); }; // trang hỏi nhiều số: 28 yêu cầu đầu đi ngay, phần sau chờ lượt kế
const abFetch = (url, opt, again = true) => nhip().then(() => fetch(url, opt)).then((r) => (r.status === 429 && again ? new Promise((ok) => setTimeout(ok, 2500)).then(() => abFetch(url, opt, false)) : r));
const abGet = (k) => { const c = memo(k); if (c !== undefined) return Promise.resolve(c); return abFetch(`${AB}/get/${NS}/${k}`, {}).then((r) => (r.ok ? r.json() : r.status === 404 ? { value: 0 } : Promise.reject(r.status))).then((j) => memo(k, j.value || 0)).catch(() => 0); };
const abHit = (k) => abFetch(`${AB}/hit/${NS}/${k}`, { keepalive: true }).then((r) => (r.ok ? r.json() : Promise.reject(r.status))).then((j) => memo(k, j.value || 0));
// Số sao tốn 5 yêu cầu mỗi truyện: chỉ lấy ở trang có ô đánh giá, trang Khám phá (sắp xếp theo sao) và /admin/; trang chủ chỉ lấy lượt xem
const canSao = (slug) => !!$(`[data-rate="${slug}"]:not([data-ask]),[data-stat-slug],option[value=sao]`); // trang truyện: chỉ lấy sao của truyện đó, không lấy cho hàng "Truyện khác"
const abStory = async (slug, chs, sao = canSao(slug)) => {
  const [views, stars, chv] = await Promise.all([abGet(`v-${slug}`), Promise.all(sao ? [1, 2, 3, 4, 5].map((n) => abGet(`r-${slug}-${n}`)) : []), Promise.all(chs.map((n) => abGet(`v-${slug}-${n}`)))]);
  const count = stars.reduce((a, b) => a + b, 0), sum = stars.reduce((a, b, i) => a + b * (i + 1), 0);
  return { views, rating_count: count, rating_avg: count ? sum / count : 0, chapters: Object.fromEntries(chs.map((n, i) => [n, chv[i]])) };
};
const ab = api === 'abacus';
// truyện + chương nào đang có chỗ hiện số trên trang
const want = () => {
  const m = {}, add = (slug, n) => { m[slug] ||= new Set(); if (n) m[slug].add(+n); };
  $$('[data-stat],[data-rate],[data-stat-slug]').forEach((e) => add(e.dataset.stat || e.dataset.rate || e.dataset.statSlug));
  $$('[data-chaps]').forEach((ol) => { add(ol.dataset.chaps); $$('[data-chv]', ol).forEach((e) => add(ol.dataset.chaps, e.dataset.chv)); });
  $$('[data-chview]').forEach((e) => { const [slug, n] = e.dataset.chview.split(':'); add(slug, n); });
  $$('[data-stat-slug]').forEach((a) => $$('[data-cv]', a).forEach((td) => add(a.dataset.statSlug, td.dataset.cv)));
  return m;
};
const B = {
  view: (slug, ch) => (ab ? Promise.all([abHit(`v-${slug}-${ch}`), abHit(`v-${slug}`)]) : call('/view', { slug, ch })),
  stats: (m) => (ab ? Promise.all(Object.entries(m).map(([slug, chs]) => abStory(slug, [...chs]).then((x) => [slug, x]))).then(Object.fromEntries)
    : call(`/stats?slugs=${Object.keys(m).map(encodeURIComponent).join(',')}`)),
  rate: (slug, stars) => (ab ? abHit(`r-${slug}-${stars}`).then(() => abStory(slug, [], true)).then((x) => ({ [slug]: x })) : call('/rate', { slug, stars })),
};
const mine = () => { try { return JSON.parse(localStorage.getItem('bt:sao')) || {}; } catch (e) { return {}; } };

if (api) {
  // Gửi lượt xem chương
  const strip = $('#strip');
  if (strip) {
    const { slug } = strip.dataset, ch = +strip.dataset.ch, key = `bt:xem:${slug}:${ch}`;
    let sent = false; try { sent = !!sessionStorage.getItem(key); } catch (e) {}
    const send = () => { if (sent) return; sent = true; try { sessionStorage.setItem(key, '1'); } catch (e) {} B.view(slug, ch).catch(() => {}); removeEventListener('scroll', onScroll); };
    const onScroll = () => { if (scrollY / Math.max(1, d.scrollHeight - innerHeight) > 0.3) send(); };
    if (!sent) { addEventListener('scroll', onScroll, { passive: true }); setTimeout(() => { if (!document.hidden) send(); }, 10000); }
  }

  // Lấy số liệu cho mọi truyện có trên trang
  const need = want();
  if (Object.keys(need).length) B.stats(need).then((S) => {
    const line = (s) => [s.rating_count ? `<span class="stat-star">${STAR}${num(s.rating_avg)}</span>` : '', s.views ? `<span>${compact(s.views)} lượt xem</span>` : ''].filter(Boolean).join('');
    $$('[data-stat]').forEach((e) => { const s = S[e.dataset.stat]; const h = s && line(s); if (h) { e.innerHTML = h; e.hidden = false; } });
    $$('[data-chaps]').forEach((ol) => { const c = S[ol.dataset.chaps]?.chapters || {}; $$('[data-chv]', ol).forEach((e) => { const v = c[e.dataset.chv]; if (v) { e.textContent = `${compact(v)} lượt xem`; e.hidden = false; } }); });
    $$('[data-chview]').forEach((e) => { const [slug, n] = e.dataset.chview.split(':'), v = S[slug]?.chapters?.[n]; if (v) { e.textContent = `${compact(v)} lượt xem`; e.hidden = false; } });
    $$('[data-rate]').forEach((box) => rate(box, S[box.dataset.rate] || { views: 0, rating_avg: 0, rating_count: 0 }));
    window.btStats = S;
    document.dispatchEvent(new CustomEvent('bt:stats', { detail: S }));
  }).catch(() => {});
}

// Ô đánh giá ở trang truyện: điểm trung bình (sao lẻ nửa), số lượt chấm, lượt xem; chấm 1–5 sao bằng nhóm radio (bàn phím: ← →).
function rate(box, s) {
  const slug = box.dataset.rate, form = $('.rate-in', box), msg = $('.rate-msg', box);
  if ('ask' in box.dataset && mine()[slug]) return; // ô mời chấm cuối chương: đã chấm rồi thì thôi
  const show = (s) => {
    if (!$('.rate-num', box)) return; // ô cuối chương chỉ có phần chấm, không có số trung bình
    $('.rate-num', box).hidden = $('.rate-stars', box).hidden = !s.rating_count; // chưa ai chấm: chỉ hiện câu mời, không hiện điểm rỗng
    $('.rate-num', box).textContent = num(s.rating_avg);
    $('.rate-stars', box).style.setProperty('--v', s.rating_count ? Math.round(s.rating_avg * 2) / 2 : 0);
    $('.rate-stars', box).setAttribute('aria-label', s.rating_count ? `Trung bình ${num(s.rating_avg)} trên 5 sao` : 'Chưa có đánh giá');
    $('.rate-count', box).textContent = s.rating_count ? `${s.rating_count} lượt chấm` : 'Chưa có ai chấm, bạn chấm đầu tiên nhé';
    const v = $('.rate-views', box); v.hidden = !s.views; v.textContent = s.views ? `${compact(s.views)} lượt xem` : '';
  };
  show(s);
  const my = mine()[slug];
  if (my) { const r = $(`input[value="${my}"]`, form); if (r) r.checked = true; msg.textContent = ab ? `Bạn đã chấm ${my} sao. Cảm ơn bạn!` : `Bạn đã chấm ${my} sao. Chọn lại để đổi.`; }
  form.addEventListener('change', (e) => {
    const stars = +e.target.value; msg.textContent = 'Đang gửi…';
    if (ab && mine()[slug]) { msg.textContent = `Bạn đã chấm ${mine()[slug]} sao rồi.`; const r0 = $(`input[value="${mine()[slug]}"]`, form); if (r0) r0.checked = true; return; } // Abacus không trừ được lượt cũ: mỗi máy chấm một lần
    B.rate(slug, stars).then((r) => {
      const m = mine(); m[slug] = stars; try { localStorage.setItem('bt:sao', JSON.stringify(m)); } catch (_) {}
      if (r[slug]) show(r[slug]);
      msg.textContent = `Cảm ơn bạn, đã lưu ${stars} sao.`;
    }).catch(() => { msg.textContent = 'Chưa gửi được, bạn thử lại sau nhé.'; const was = mine()[slug], r = was && $(`input[value="${was}"]`, form); if (r) r.checked = true; else e.target.checked = false; });
  });
  box.hidden = false;
}
