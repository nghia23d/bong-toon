// Tự kiểm Worker trên máy, không cần Cloudflare: D1 giả bằng node:sqlite. Chạy: node worker/test.mjs
import { DatabaseSync } from 'node:sqlite';
import { readFileSync } from 'node:fs';
import assert from 'node:assert/strict';
import W from './index.js';

const db = new DatabaseSync(':memory:');
db.exec(readFileSync(new URL('./schema.sql', import.meta.url), 'utf8'));
const stmt = (sql, args = []) => ({
  bind: (...a) => stmt(sql, a),
  run: async () => ({ meta: { changes: Number(db.prepare(sql).run(...args).changes) } }),
  all: async () => ({ results: db.prepare(sql).all(...args) }),
});
const env = { DB: { prepare: (sql) => stmt(sql), batch: (list) => Promise.all(list.map((s) => s.all())) }, ORIGINS: 'https://nghia23d.github.io', SALT: 'x' };
const SITE = 'https://nghia23d.github.io';
const call = (path, { body, origin = SITE, ip = '1.1.1.1', method } = {}) => W.fetch(new Request('https://api.test' + path, {
  method: method || (body !== undefined ? 'POST' : 'GET'), body: body === undefined ? undefined : typeof body === 'string' ? body : JSON.stringify(body),
  headers: { ...(origin ? { origin } : {}), 'cf-connecting-ip': ip, 'user-agent': 'test', 'content-type': 'text/plain' },
}), env);
const J = async (r) => [r.status, await r.json()];

// lượt xem: cùng người cùng ngày chỉ tính 1, người khác tính thêm
assert.equal((await call('/view', { body: { slug: 'gio-nguoc', ch: 1 } })).status, 200);
await call('/view', { body: { slug: 'gio-nguoc', ch: 1 } });
await call('/view', { body: { slug: 'gio-nguoc', ch: 2 } });
await call('/view', { body: { slug: 'gio-nguoc', ch: 1 }, ip: '2.2.2.2' });
let [st, s] = await J(await call('/stats?slugs=gio-nguoc,khac'));
assert.equal(st, 200);
assert.deepEqual(s['gio-nguoc'], { views: 2, rating_avg: 0, rating_count: 0, chapters: { 1: 2, 2: 1 } });
assert.deepEqual(s.khac, { views: 0, rating_avg: 0, rating_count: 0, chapters: {} });

// đánh giá: mỗi người 1 phiếu, chấm lại thì đổi
await call('/rate', { body: { slug: 'gio-nguoc', stars: 5 } });
[st, s] = await J(await call('/rate', { body: { slug: 'gio-nguoc', stars: 3 } }));
assert.equal(s['gio-nguoc'].rating_count, 1); assert.equal(s['gio-nguoc'].rating_avg, 3);
[st, s] = await J(await call('/rate', { body: { slug: 'gio-nguoc', stars: 4 }, ip: '2.2.2.2' }));
assert.equal(s['gio-nguoc'].rating_count, 2); assert.equal(s['gio-nguoc'].rating_avg, 3.5);

// dữ liệu sai và nguồn lạ bị từ chối
for (const body of [{ slug: 'Gio Nguoc', stars: 4 }, { slug: 'gio-nguoc', stars: 6 }, { slug: 'gio-nguoc', stars: 2.5 }, { slug: 'gio-nguoc' }, '{oops', 'x'.repeat(600)])
  assert.equal((await call('/rate', { body })).status, 400, JSON.stringify(body).slice(0, 40));
assert.equal((await call('/view', { body: { slug: 'gio-nguoc', ch: 0 } })).status, 400);
assert.equal((await call('/view', { body: { slug: 'gio-nguoc', ch: '1' } })).status, 400);
assert.equal((await call('/rate', { body: { slug: 'gio-nguoc', stars: 4 }, origin: 'https://evil.example' })).status, 403);
assert.equal((await call('/rate', { body: { slug: 'gio-nguoc', stars: 4 }, origin: null })).status, 403);
assert.equal((await call('/view', { body: { slug: 'gio-nguoc' }, origin: 'http://localhost:4336' })).status, 200);
assert.equal((await call('/stats?slugs=' + Array(51).fill('a').map((x, i) => x + i).join(','))).status, 400);
assert.equal((await call('/stats?slugs=../x')).status, 400);
assert.equal((await call('/nope')).status, 404);

// CORS: trang thật được trả đúng origin, trang lạ thì không
let r = await call('/stats?slugs=gio-nguoc', { method: 'OPTIONS' });
assert.equal(r.status, 204); assert.equal(r.headers.get('access-control-allow-origin'), SITE);
r = await call('/stats?slugs=gio-nguoc', { origin: 'https://evil.example' });
assert.equal(r.status, 403); assert.equal(r.headers.get('access-control-allow-origin'), null);

// slug / chương không có trên web (SITE_INDEX) bị từ chối
env.SITE_INDEX = 'https://site.test/tim.json';
globalThis.fetch = async () => new Response(JSON.stringify([{ slug: 'gio-nguoc', chapters: 10 }]));
assert.equal((await call('/view', { body: { slug: 'gio-nguoc', ch: 10 } })).status, 200);
assert.equal((await call('/view', { body: { slug: 'gio-nguoc', ch: 11 } })).status, 400);
assert.equal((await call('/rate', { body: { slug: 'truyen-ma', stars: 4 } })).status, 400);

// cron dọn dấu cũ
db.prepare('INSERT INTO seen (k, day) VALUES (?, ?)').run('cu', 1);
await W.scheduled({}, env);
assert.equal(db.prepare("SELECT COUNT(*) AS c FROM seen WHERE k = 'cu'").get().c, 0);
console.log('✓ worker: lượt xem, đánh giá, kiểm tra dữ liệu, CORS, dọn dấu cũ');
