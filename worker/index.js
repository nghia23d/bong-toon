// Nghĩa Toon stats: Cloudflare Worker + D1 đếm lượt xem và lưu đánh giá 1–5 sao. Cách dựng: worker/README.md.
//   POST /view  {slug, ch?}     +1 lượt xem truyện (và chương ch), mỗi người mỗi ngày tính 1 lần
//   POST /rate  {slug, stars}   mỗi người 1 phiếu cho mỗi truyện, chấm lại thì đổi phiếu cũ
//   GET  /stats?slugs=a,b       {slug: {views, rating_avg, rating_count, chapters: {n: views}}}
// "Người" = hash(SALT + IP + trình duyệt): không lưu IP thật. Dấu "đã xem hôm nay" xóa sau 2 ngày (cron hằng ngày).
// Body nhận cả text/plain (trang web gửi kiểu này để khỏi phải hỏi CORS trước).

const SLUG = /^[a-z0-9-]{1,60}$/;
const DAY = 86400000;
let known = { at: 0, map: null }; // danh sách truyện từ /tim.json của web, nhớ 10 phút

const json = (data, status, cors, extra = {}) => new Response(JSON.stringify(data), { status, headers: { 'content-type': 'application/json; charset=utf-8', ...cors, ...extra } });

// Chỉ trang web thật và máy dev (localhost, 127.0.0.1) được gọi từ trình duyệt
const allowOrigin = (origin, env) => {
  if (!origin) return false;
  if (/^http:\/\/(localhost|127\.0\.0\.1)(:\d+)?$/.test(origin)) return true;
  return (env.ORIGINS || '').split(',').map((s) => s.trim()).filter(Boolean).includes(origin);
};

const sha = async (s) => [...new Uint8Array(await crypto.subtle.digest('SHA-256', new TextEncoder().encode(s)))].map((b) => b.toString(16).padStart(2, '0')).join('').slice(0, 32);

// slug có trên web không, có bao nhiêu chương (đọc SITE_INDEX = địa chỉ /tim.json). Không đặt hoặc tải lỗi thì chỉ kiểm dạng slug.
async function stories(env) {
  if (!env.SITE_INDEX) return null;
  if (known.map && Date.now() - known.at < 600000) return known.map;
  try {
    const r = await fetch(env.SITE_INDEX, { cf: { cacheTtl: 600 } });
    if (!r.ok) throw new Error(r.status);
    known = { at: Date.now(), map: new Map((await r.json()).map((s) => [s.slug, s.chapters])) };
  } catch (e) { if (!known.map) return null; } // web tạm lỗi: dùng bản cũ nếu có
  return known.map;
}

async function readBody(req) {
  const t = await req.text();
  if (t.length > 512) throw new Error('body too large');
  const b = JSON.parse(t);
  if (!b || typeof b !== 'object' || Array.isArray(b)) throw new Error('bad body');
  return b;
}

async function checkSlug(env, slug, ch) {
  if (typeof slug !== 'string' || !SLUG.test(slug)) return 'slug không hợp lệ';
  if (ch !== undefined && !(Number.isInteger(ch) && ch >= 1 && ch <= 9999)) return 'ch phải là số nguyên ≥ 1';
  const map = await stories(env);
  if (map && !map.has(slug)) return 'không có truyện này';
  if (map && ch !== undefined && ch > map.get(slug)) return 'không có chương này';
  return null;
}

async function stats(env, slugs) {
  const out = Object.fromEntries(slugs.map((s) => [s, { views: 0, rating_avg: 0, rating_count: 0, chapters: {} }]));
  if (!slugs.length) return out;
  const q = slugs.map(() => '?').join(',');
  const [v, r] = await env.DB.batch([
    env.DB.prepare(`SELECT slug, ch, n FROM views WHERE slug IN (${q})`).bind(...slugs),
    env.DB.prepare(`SELECT slug, AVG(stars) AS a, COUNT(*) AS c FROM rates WHERE slug IN (${q}) GROUP BY slug`).bind(...slugs),
  ]);
  for (const x of v.results) { if (x.ch === 0) out[x.slug].views = x.n; else out[x.slug].chapters[x.ch] = x.n; }
  for (const x of r.results) { out[x.slug].rating_avg = Math.round(x.a * 100) / 100; out[x.slug].rating_count = x.c; }
  return out;
}

export default {
  async fetch(req, env) {
    const url = new URL(req.url), origin = req.headers.get('origin'), okOrigin = allowOrigin(origin, env);
    const cors = okOrigin ? { 'access-control-allow-origin': origin, 'access-control-allow-methods': 'GET, POST, OPTIONS', 'access-control-allow-headers': 'content-type', 'access-control-max-age': '86400', vary: 'Origin' } : { vary: 'Origin' };
    if (req.method === 'OPTIONS') return new Response(null, { status: okOrigin ? 204 : 403, headers: cors });
    try {
      if (req.method === 'GET' && url.pathname === '/stats') {
        if (origin && !okOrigin) return json({ error: 'origin' }, 403, cors);
        const slugs = [...new Set((url.searchParams.get('slugs') || '').split(',').map((s) => s.trim()).filter(Boolean))];
        if (!slugs.length || slugs.length > 50 || !slugs.every((s) => SLUG.test(s))) return json({ error: 'slugs: 1–50 slug, cách nhau bằng dấu phẩy' }, 400, cors);
        return json(await stats(env, slugs), 200, cors, { 'cache-control': 'public, max-age=60' });
      }
      if (req.method === 'POST' && (url.pathname === '/view' || url.pathname === '/rate')) {
        if (!okOrigin) return json({ error: 'origin' }, 403, cors); // ghi chỉ nhận từ trang web
        let b; try { b = await readBody(req); } catch (e) { return json({ error: 'body phải là JSON nhỏ' }, 400, cors); }
        const ip = req.headers.get('cf-connecting-ip') || '', ua = req.headers.get('user-agent') || '';
        const who = await sha(`${env.SALT || ''}|${ip}|${ua}`);
        if (url.pathname === '/view') {
          const ch = b.ch === undefined || b.ch === null ? undefined : b.ch;
          const bad = await checkSlug(env, b.slug, ch); if (bad) return json({ error: bad }, 400, cors);
          const day = Math.floor(Date.now() / DAY);
          // ch = 0 là lượt xem cả truyện; mỗi người mỗi ngày tính 1 lần cho truyện và 1 lần cho từng chương
          for (const c of ch ? [0, ch] : [0]) {
            const k = await sha(`${who}|${b.slug}|${c}|${day}`);
            const r = await env.DB.prepare('INSERT OR IGNORE INTO seen (k, day) VALUES (?, ?)').bind(k, day).run();
            if (r.meta.changes) await env.DB.prepare('INSERT INTO views (slug, ch, n) VALUES (?, ?, 1) ON CONFLICT (slug, ch) DO UPDATE SET n = n + 1').bind(b.slug, c).run();
          }
          return json({ ok: true }, 200, cors);
        }
        const bad = await checkSlug(env, b.slug); if (bad) return json({ error: bad }, 400, cors);
        if (!(Number.isInteger(b.stars) && b.stars >= 1 && b.stars <= 5)) return json({ error: 'stars phải là số nguyên 1–5' }, 400, cors);
        await env.DB.prepare('INSERT INTO rates (slug, who, stars, at) VALUES (?, ?, ?, ?) ON CONFLICT (slug, who) DO UPDATE SET stars = excluded.stars, at = excluded.at').bind(b.slug, who, b.stars, Date.now()).run();
        return json(await stats(env, [b.slug]), 200, cors);
      }
      return json({ error: 'không có đường này' }, 404, cors);
    } catch (e) {
      return json({ error: 'lỗi máy chủ' }, 500, cors);
    }
  },
  // Cron hằng ngày: xóa dấu "đã xem" cũ hơn 2 ngày (chỉ cần để chống đếm trùng trong ngày)
  async scheduled(_ev, env) {
    await env.DB.prepare('DELETE FROM seen WHERE day < ?').bind(Math.floor(Date.now() / DAY) - 1).run();
  },
};
