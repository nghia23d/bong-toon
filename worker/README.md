# Worker lượt xem + đánh giá

Cloudflare Worker nhỏ (`index.js`) + cơ sở dữ liệu D1. Miễn phí trong hạn mức thường dùng (100.000 lượt gọi/ngày). Khi `SITE.api` trong `src/config.mjs` để trống, web không gọi Worker và không hiện số nào.

| Đường | Làm gì |
| --- | --- |
| `POST /view` `{"slug","ch"}` | +1 lượt xem truyện và chương. Mỗi người (mã băm IP + trình duyệt) mỗi ngày tính 1 lần. |
| `POST /rate` `{"slug","stars":1-5}` | Mỗi người 1 phiếu mỗi truyện, chấm lại thì đổi phiếu. |
| `GET /stats?slugs=a,b` | `{slug: {views, rating_avg, rating_count, chapters: {n: views}}}` |

Chỉ nhận ghi từ trang trong `ORIGINS` (và localhost). Slug / số chương được so với `/tim.json` của web (`SITE_INDEX`), truyện không có thật bị từ chối.

## Dựng lần đầu (khoảng 10 phút)

Cần tài khoản Cloudflare (miễn phí) và Node. Chạy trong thư mục `worker/`:

```bash
cd worker
npx wrangler login                                   # 1. mở trình duyệt, đăng nhập Cloudflare
npx wrangler d1 create nghia-toon-stats              # 2. tạo cơ sở dữ liệu, in ra database_id
#    3. chép database_id vào wrangler.toml (dòng database_id = "...")
npx wrangler d1 execute nghia-toon-stats --remote --file=schema.sql   # 4. tạo bảng
openssl rand -hex 16                                 # 5. sinh một chuỗi ngẫu nhiên…
npx wrangler secret put SALT                         #    …rồi dán vào đây (muối cho mã băm, không đưa lên git)
npx wrangler deploy                                  # 6. in ra địa chỉ https://nghia-toon-stats.<tên>.workers.dev
curl "https://nghia-toon-stats.<tên>.workers.dev/stats?slugs=gio-nguoc"   # 7. thử: phải ra {"gio-nguoc":{"views":0,...}}
```

8. Mở `src/config.mjs`, điền `api: 'https://nghia-toon-stats.<tên>.workers.dev'` (không có `/` cuối), rồi `npm run build` và `npm run deploy`. Từ giờ web hiện lượt xem, sao trung bình, ô chấm điểm ở trang truyện; `/admin/` có số theo từng chương; trang Chính sách tự ghi thêm đoạn về đếm lượt xem.

## Việc thường gặp

- **Đổi tên miền:** sửa `ORIGINS` và `SITE_INDEX` trong `wrangler.toml`, chạy lại `npx wrangler deploy`.
- **Tắt:** để `api: ''` trong `src/config.mjs` rồi build, deploy. Số liệu vẫn nằm trong D1.
- **Xóa sạch số liệu:** `npx wrangler d1 execute nghia-toon-stats --remote --command "DELETE FROM views; DELETE FROM rates; DELETE FROM seen;"`
- **Xem số thô:** `npx wrangler d1 execute nghia-toon-stats --remote --command "SELECT * FROM views ORDER BY n DESC LIMIT 20"`
- **Thử ở máy, không cần Cloudflare:** `node worker/test.mjs` (dùng SQLite trong Node 22+).
- Dấu "đã xem hôm nay" tự xóa sau 2 ngày bằng cron trong `wrangler.toml`.
