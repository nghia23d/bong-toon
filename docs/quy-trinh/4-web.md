# 4. Web

Đọc khi: sửa giao diện, sửa trang đọc, thêm truyện lên web, deploy.

## Lệnh

```bash
npm run dev      # xem ở máy
npm run build    # dựng ra dist/ (phải xanh trước khi push)
npm run deploy   # build với BASE_PATH=/bong-toon rồi đẩy lên nhánh gh-pages → https://nghia23d.github.io/bong-toon/
```

## Mã nằm ở đâu

```
src/config.mjs                 Tên web, slogan, menu, tên miền. Thông tin chung chỉ sửa ở đây.
src/data/index.js              STORIES (danh sách truyện), đổi script.json → dạng trang đọc, đường dẫn ảnh.
src/data/<slug>.js             STORY (giới thiệu), CAST (hồ sơ hiện trên web), CHAPTERS (đọc từ chapters/*/script.json).
src/data/anh.json              Do nen-anh.mjs ghi: [rộng, cao, màu chủ đạo] từng ảnh. Không sửa tay.
src/layouts/Base.astro         Khung trang + SEO (title, mô tả, canonical, ảnh chia sẻ, JSON-LD).
src/components/                Header (menu hamburger), Footer, Logo, ChapterList…
src/pages/index.astro                    Trang chủ.
src/pages/truyen/[slug]/index.astro      Trang truyện.
src/pages/truyen/[slug]/[chap].astro     Trang đọc.
src/pages/tu-truyen.astro, chinh-sach.astro, 404.astro
src/scripts/app.js             Sáng/tối, toast "Có bản mới", tủ truyện, đọc tiếp.
src/scripts/reader.js          Thanh tiến độ, nhớ vị trí, tải trước ảnh, nút lên đầu/xuống cuối, phím ← →.
src/scripts/bubbles.js         Tự tách bong bóng thoại bị đè trong cùng khung (mọi cỡ màn hình).
src/scripts/store.js           localStorage: bt:doc (đọc dở), bt:tu (tủ), bt:theme.
src/styles/global.css          Toàn bộ CSS, chia mục bằng chú thích.
astro.config.mjs               Gắn base path, sitemap (bỏ /404, /tu-truyen, version.json).
```

## Trang đọc

- Mỗi khung giữ sẵn tỉ lệ (`--ar`) và màu nền (`--bg`) của ảnh: cuộn nhanh không giật, không nháy trắng. Ảnh tải trước ~3 màn hình; gần cuối chương tải trước chương sau.
- Lời thoại, SFX là HTML đè lên ảnh theo % trong `script.json`. Font thoại in hoa bằng CSS.
- Khung `reuse` hiển thị bằng `.panel-crop` (phóng một vùng ảnh khung khác).

## Thêm truyện thứ hai lên web

1. Dữ liệu truyện theo `1-truyen-moi.md` (mục "nhiều truyện").
2. Tạo `src/data/<slug>.js` cùng dạng `gio-nguoc.js`, import vào mảng `STORIES` trong `src/data/index.js`.
3. Ảnh vào `public/truyen/<slug>/`.

## Luật giao diện

- **Mobile first**: thiết kế và soát kỹ ở 360–390px trước (một màn hình phải đọc được nội dung chính, không phải cuộn để thấy thứ vừa bấm), rồi soát kỹ PC 1440px. Sửa lỗi chỉ có trên mobile thì không đụng bản PC.
- Giao diện là của **nền tảng Nghĩa Toon**, hợp mọi thể loại. Màu / họa tiết riêng của truyện chỉ dùng trong trang của truyện đó, lấy từ dữ liệu truyện.
- Vui, sáng, sạch; đẹp cả sáng lẫn tối, cả PC lẫn mobile. Menu hamburger, không thanh điều hướng dưới. Thanh tiến độ thẳng, mảnh, không hiện %.
- Hiệu ứng vừa phải, tôn trọng `prefers-reduced-motion`. Vùng chạm ≥ 44px. Ảnh luôn có width/height.
- Đường dẫn tuyệt đối (`/truyen/...`); build tự gắn base.

## Kiểm tra trước khi deploy

1. `npm run build` xanh.
2. Chụp Playwright 390px và 1440px (thêm 360, 768 khi đổi bố cục), sáng và tối: trang chủ, trang truyện, một trang chương. Không tràn ngang, không lỗi console.
3. Không bong bóng nào đè nhau / tràn khung. Playwright có sẵn ở `/Users/nghialt1/pt-coach/node_modules/playwright-core`, Chrome ở `/Applications/Google Chrome.app/Contents/MacOS/Google Chrome`. Cách đo: với mỗi `.panel`, lấy tâm `getBoundingClientRect()` + `offsetWidth/Height` của từng `.bb`, kiểm tra giao nhau.
4. Chấm giao diện bằng ảnh chụp (`5-cham-diem.md`).
