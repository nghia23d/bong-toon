# 4. Web

Đọc khi: sửa giao diện, sửa trang đọc, thêm truyện lên web, sửa nội dung bằng Pages CMS, bật lượt xem / đánh giá, deploy.

## Lệnh

```bash
npm run dev      # xem ở máy
DRAFT=1 npm run build    # xem cả truyện nháp ở máy
npm run build    # chạy npm run check rồi dựng ra dist/ (phải xanh trước khi push)
npm run deploy   # build với BASE_PATH=/bong-toon rồi đẩy lên nhánh gh-pages → https://nghia23d.github.io/bong-toon/
node worker/test.mjs   # tự kiểm Worker lượt xem / đánh giá (không cần Cloudflare)
```

## Mã nằm ở đâu

```
src/config.mjs                 Tên web, slogan, menu, tên miền, SITE.api ('abacus' hoặc địa chỉ Worker), SITE.cms, FILTERS (lựa chọn bộ lọc). Thông tin chung chỉ sửa ở đây.
src/data/<slug>.json           Thông tin một truyện + cast (hồ sơ hiện trên web). Web tự nhận mọi file .json ở đây (trừ anh.json).
src/data/index.js              STORIES (tự gom các <slug>.json, đọc chương từ chapters/ hoặc truyen/<slug>/chapters/), panelImg, chapUrl, storyStyle…
src/data/anh.json              Do nen-anh.mjs ghi: [rộng, cao, màu chủ đạo] từng ảnh. Không sửa tay.
src/layouts/Base.astro         Khung trang + SEO. Prop style = màu / kiểu chữ riêng của truyện (chỉ trang truyện và trang đọc).
src/components/                Header (menu + nút tìm + hộp tìm nhanh), Footer, StoryCard, Rail (hàng vuốt ngang), ChapterList, CharProfiles…
src/pages/index.astro                    Trang chủ: khẩu hiệu, dải khung truyện cắt chéo (`components/Banner.astro`), Đọc tiếp, Đọc thử (truyện khác với đề cử), Tất cả truyện kèm 10 thể loại đông nhất.
src/pages/truyen/index.astro             Khám phá: tìm + lọc (thể loại, tình trạng, xuất xứ, độ tuổi) + sắp xếp.
src/pages/truyen/[slug]/index.astro      Trang truyện (có ô đánh giá khi bật SITE.api).
src/pages/truyen/[slug]/[chap].astro     Trang đọc.
src/pages/admin.astro                    /admin/: bảng điều khiển nội bộ (noindex, không có trong menu / sitemap).
src/pages/tim.json.js                    /tim.json: danh sách truyện gọn cho hộp tìm nhanh và cho Worker kiểm slug.
src/pages/tu-truyen.astro, chinh-sach.astro, 404.astro
src/scripts/app.js             Sáng/tối, menu, hồ sơ nhân vật, hàng vuốt ngang, Đọc tiếp, tủ truyện, toast "Có bản mới".
src/scripts/search.js          Hộp tìm nhanh (phím /) và tìm / lọc / sắp xếp ở trang Khám phá (gỡ dấu, ghi lên địa chỉ ?q=&the-loai=…).
src/scripts/stats.js           Lượt xem + đánh giá (chỉ chạy khi có SITE.api): lấy số, gửi lượt xem chương, ô chấm sao.
src/scripts/reader.js          Thanh tiến độ, nhớ vị trí, tải trước ảnh, nút lên đầu/xuống cuối, phím ← →.
src/scripts/bubbles.js         Tự tách bong bóng thoại bị đè trong cùng khung (mọi cỡ màn hình).
src/scripts/store.js           localStorage: bt:doc (đọc dở), bt:tu (tủ), bt:theme; stats.js thêm bt:sao (điểm mình đã chấm).
src/styles/global.css          Toàn bộ CSS, chia mục bằng chú thích. Đầu file ghi ý tưởng thiết kế và mọi biến màu.
tools/web/anh-nho.mjs          Ảnh nhỏ cho web (ảnh đại diện chương 360px, bìa 400px), tự chạy trước build và trong deploy.sh; chỉ làm ảnh còn thiếu.
worker/                        Cloudflare Worker + D1 đếm lượt xem, lưu đánh giá. Cách dựng: worker/README.md.
.pages.yml                     Cấu hình Pages CMS (sửa nội dung trên GitHub bằng biểu mẫu).
astro.config.mjs               Gắn base path, sitemap (bỏ /404, /tu-truyen, /admin, *.json).
```

## Dữ liệu một truyện (`src/data/<slug>.json`)

| Trường | Ý nghĩa |
| --- | --- |
| `slug`, `title`, `tagline`, `short`, `long` (mảng đoạn) | Đường dẫn, tên, câu một dòng, giới thiệu ngắn, cốt truyện. |
| `genres` (mảng), `tuKhoa`, `age` | Thể loại, chỉ chọn 1–3 trong SÁU nhãn: Hành động, Bí ẩn, Tình cảm, Cổ trang, Kỳ ảo, Hài hước (Nghĩa 29/12: chia nhỏ quá thì rối); nhãn nhỏ hơn (trinh thám, võ thuật…) ghi vào `tuKhoa`, không hiện nhưng gõ tìm vẫn ra; độ tuổi (`Mọi lứa tuổi`, `13+`, `16+`, `18+`). |
| `status` | `Đang ra` / `Trọn bộ` / `Sắp ra`. |
| `origin` | Xuất xứ: `Việt Nam` cho truyện gốc; `Hàn Quốc`, `Trung Quốc`, `Nhật Bản`. |
| `author`, `art`, `published`, `updated` | Tác giả, ghi chú tranh, ngày ra mắt, ngày cập nhật (`YYYY-MM-DD`, sắp xếp "Mới cập nhật"). |
| `featured` | `true` = truyện đứng đầu banner trang chủ (lấy truyện đầu tiên có cờ này, nên bật ở truyện mới thì tắt ở truyện cũ). |
| `banner` | Banner trang chủ: `x`, `y` = tâm mặt nhân vật theo % bề ngang, bề dọc tranh (web tự đưa mặt vào đúng chỗ trong khung rộng, khung hẹp, dải ngang), `xd` = tâm khi khung hẹp nếu cần khác `x` (tranh hai nhân vật), `bui` = mảnh bay: `giay`, `lua`, `nuoc`, `hoa`, `khoi`, `mua`. Không có trường này thì truyện không lên banner. |
| `note` | (tùy chọn) một câu báo cho người đọc, hiện cạnh số chương ở mục "Danh sách chương" của trang truyện (ví dụ đang vẽ lại tranh). Hết việc thì xoá dòng này. |
| `docThu` | (tùy chọn) số thứ tự khung ở chương 1 dùng cho khối "Đọc thử" trang chủ (khối này tự lấy truyện mới cập nhật nhất không phải Đề cử; trường này chỉ chọn khung): khung đẹp, có đúng một câu thoại dài ở nửa trên. Không ghi thì web tự chọn khung gần giữa chương. |
| `draft` | `true` = chưa hiện lên web. Chỉ ẩn trang: ảnh trong `public/truyen/<slug>/` vẫn được đẩy lên. |
| `ra` | `N` = chỉ hiện chương 1..N, cuối chương N báo "đang vẽ". Dùng cho truyện đang vẽ dở. Xem các chương sau N: `DRAFT=1 npm run dev`. |
| `khe` | (tùy chọn) màu `#RRGGBB` tô khe giữa các khung trên trang đọc, cho truyện toàn cảnh đêm (khe trắng làm chói mắt). Đầu và cuối chương vẫn theo giao diện sáng / tối. |
| `accent`, `font` | Màu riêng `#RRGGBB` và kiểu chữ tên truyện (`""` mặc định; `"serif"` có chân, nhưng để mặc định cho khớp tên truyện ở banner và thẻ truyện). Chỉ dùng trong trang truyện và trang đọc. |
| `cast[]` | `id` (trùng `characters/<id>`), `name`, `role` ("vai, NN tuổi"), `color`, `tags`, `look`, `about`, `story`, `voice`. `look` viết từ `bible.json`. |

Lựa chọn của `status`, `origin`, `age` nằm trong `FILTERS` (`src/config.mjs`) và `.pages.yml`; thêm giá trị mới thì sửa cả hai.

## Trang chủ: banner, bìa bay

- Banner (`src/components/Banner.astro`, 28/12/2026, chọn từ ba kiểu bằng chấm mù): mỗi truyện một khung truyện cắt chéo, một khung mở rộng, các khung còn lại hé mặt nhân vật và tên. Máy tính: rê chuột hoặc bấm là mở. Màn ≤ 860px: khung nằm chồng nhau, chạm là mở. Không tự chạy. Mỗi khung hai lớp tranh rời, nền (`bn-nen.webp`) và nhân vật nền trong suốt (`bn-nv.webp`) nhô khỏi mép trên khi mở; mảnh nhỏ bay chen giữa hai lớp. Bản `-s` nhỏ hơn dành cho điện thoại. Tối đa 7 truyện (đã soát ở 1440 và 390), truyện `featured` đứng đầu; có truyện thứ 8 thì truyện cập nhật lâu nhất rời banner.
- Thêm banner cho truyện mới: vẽ `<R>/ref/banner-nen.png` và `<R>/ref/banner-nv.png` (lời vẽ mẫu ở `3a-mau-prompt.md`, mục "Banner trang chủ"), thêm trường `banner` vào `src/data/<slug>.json`, chạy `TRUYEN=<slug> node tools/ve-anh/nen-anh.mjs`. Soát ở 1440 và 390, cả nền sáng lẫn tối: bấm mở từng khung; mặt không bị chữ hay bong bóng chào che, khung hẹp vẫn nhận ra nhân vật, đỉnh tóc không bị cắt phẳng. **`banner-nv.png` phải ngang 3:2 (1536x1024), mặt ở giữa**: web giãn hình theo tỉ lệ này, hình dọc 2:3 bị kéo bẹt hơn hai lần (Hải Tặc Đi Xin, 29/12, Nghĩa nhìn ra ngay). `nen-anh.mjs` giờ báo lỗi nếu sai tỉ lệ. Tóc và áo nhân vật trùng màu nền thì đổi nền sang màu đối.
- Bìa: truyện công khai phải có `ref/bia.png` (`kiem-tra.mjs` báo lỗi nếu thiếu; trước 28/12 thiếu thì web lấy tạm một khung trong chương, nhìn rất yếu). Có hai lớp banner rồi thì ghép bìa bằng `tools/ve-anh/ghep-bia.py`, không tốn lượt vẽ.
- Danh sách truyện ở mọi trang dùng `<ul class="stories">` + `StoryCard`: bìa to, 4 cột máy tính, 2 cột điện thoại, dưới bìa chỉ có tên và một dòng số chương, lượt xem; câu giới thiệu hiện trên bìa khi rê chuột (Nghĩa 29/12). Đừng thêm chữ dưới bìa. Ô lọc và chữ xuất xứ tự ẩn khi mọi truyện giống nhau.
- Web thật nằm trong thư mục con `/bong-toon/`: đường dẫn viết `/truyen/…` trong `href`, `src`, `srcset` được `astro.config.mjs` tự gắn thư mục con lúc đăng. Dùng thuộc tính khác để chứa đường dẫn thì phải thêm vào đó. Chạy ở máy không lộ lỗi này (28/12 banner mất hình trên web thật mấy phút vì `srcset`), nên đăng xong phải mở web thật xem có hình nào 404 không.
- Bìa bay (View Transitions giữa hai trang): link có `data-vt="<slug>"`, ảnh bìa trong thẻ có `data-vt-cover` (hoặc nằm trong khối `data-vt-box`). app.js chỉ gắn `view-transition-name: bia` cho đúng ảnh vừa bấm, vì tên phải là duy nhất trên trang; trang truyện có sẵn tên đó ở `.story-cover` và `<link rel="expect" href="#bia" blocking="render">`. Thêm thẻ truyện mới thì dùng `StoryCard.astro` là có sẵn.
- Tránh: đặt thuộc tính `data-chaps` lên phần tử khác ngoài danh sách chương (stats.js coi đó là danh sách chương và gửi yêu cầu đếm thừa).

## Trang đọc

- Mỗi khung giữ sẵn tỉ lệ (`--ar`) và màu nền (`--bg`) của ảnh: cuộn nhanh không giật, không nháy trắng. Ảnh tải trước ~3 màn hình; gần cuối chương tải trước chương sau.
- Lời thoại, SFX là HTML đè lên ảnh theo % trong `script.json`. Font thoại in hoa bằng CSS. Lời nghĩ (`inner`) có hai chấm tròn chỉ người đang nghĩ; người đó không có trong `cast` của khung thì tự bỏ chấm. `bubbles.js` thu hộp vừa dòng chữ dài nhất.
- Khung `reuse` (`from: "chNN-pNN"`, khung cùng chương hoặc chương trước) hiển thị bằng `.panel-crop` (phóng một vùng ảnh khung đó).
- Tin nhắn `sms` xếp chồng giữa khung được: đã đo 4 tin ở y 30–70, x 28/72, không đè ở 360–1440px. Giữ ≤ 4 tin một khung, y cách nhau ≥ 12.

## Thêm truyện lên web

1. Dữ liệu truyện theo `1-truyen-moi.md`; kịch bản ở `truyen/<slug>/chapters/`.
2. Tạo `src/data/<slug>.json` cùng dạng `gio-nguoc.json` (để `"draft": true` tới khi có ảnh). Không cần sửa mã: trang chủ, Khám phá, tìm kiếm, admin tự nhận.
3. Ảnh vào `public/truyen/<slug>/` (bìa `bia.webp`, nhân vật `nv/<id>.webp`). Ảnh nhỏ (`bia-nho.webp`, `<chương>/nho/`) tự tạo khi build, nhớ commit cùng.

## Sửa nội dung bằng Pages CMS

Vào https://app.pagescms.org, đăng nhập GitHub, chọn repo. Sửa được: thông tin + nhân vật (`src/data/*.json`), lời thoại / loại / vị trí bong bóng / SFX / khoảng nghỉ từng khung (`script.json`), thuật ngữ của Ai Nhốt Gió? (`glossary.json` ở gốc repo, sửa thẳng JSON). Mỗi lần lưu là một commit; kéo về máy rồi `npm run build` (tự kiểm cả khuôn kịch bản, phòng khi CMS ghi hỏng) và `npm run deploy`. Chương mới tạo bằng tay theo `2-kich-ban.md`, không tạo qua CMS.

## Chống copy / crawl (không hại SEO)

- Ảnh khung không ghi `src` trong HTML: `data-k` = đường dẫn đảo chuỗi + base64 (`k()` ở `[chap].astro`), `reader.js` giải ra. Chặn chuột phải, kéo, giữ lâu để lưu trên tranh (`.panel>img` `pointer-events:none`).
- `Base.astro`: thông báo bản quyền tiếng Anh cho AI agent (cho phép trích dẫn, tóm tắt kèm link; cấm tải, crawl, huấn luyện), meta `noai, noimageai, max-image-preview:large`, `tdm-reservation`.
- `robots.txt.js`: chặn bot huấn luyện AI, giữ bot tìm kiếm AI (OAI-SearchBot, PerplexityBot, Claude-SearchBot…); Google Hình chỉ bị chặn tranh trong chương, bìa và ảnh nhân vật vẫn lên. robots.txt chỉ có hiệu lực ở gốc tên miền (cần tên miền riêng).
- Đừng chặn Googlebot, đừng bỏ chữ thoại HTML: đó là phần Google và AI đọc được.

## Lượt xem và đánh giá

`SITE.api` trong `src/config.mjs`: **`'abacus'` (đang dùng)** = bộ đếm miễn phí abacus.jasoncameron.dev, không cần tài khoản, số thật, giới hạn 30 yêu cầu / 10 giây mỗi máy (stats.js nhớ tạm 2 phút), mỗi máy chấm sao một lần, chạy ở localhost thì đếm vào `nghiatoon-dev` để không cộng vào số thật. Địa chỉ `https://…` = Cloudflare Worker riêng (`worker/README.md`, chặn trùng theo ngày, đổi được số sao). `''` = tắt, không hiện số nào. Khi bật: thẻ truyện và trang truyện hiện "1,2K lượt xem" và sao trung bình; trang truyện có ô chấm 1–5 sao; danh sách chương và đầu trang đọc có lượt xem từng chương; Khám phá có thêm sắp xếp "Xem nhiều", "Đánh giá cao"; trang Chính sách tự thêm đoạn nói về việc đếm. Worker lỗi thì web im lặng, không hiện gì.

## Luật giao diện

- **Mobile first**: thiết kế và soát kỹ ở 360–390px trước (một màn hình phải đọc được nội dung chính, không phải cuộn để thấy thứ vừa bấm), rồi soát kỹ PC 1440px. Sửa lỗi chỉ có trên mobile thì không đụng bản PC.
- Giao diện là của **nền tảng Nghĩa Toon**, hợp mọi thể loại. Màu / họa tiết riêng của truyện chỉ dùng trong trang của truyện đó, lấy từ `accent` / `font` trong dữ liệu truyện.
- Vui, sáng, sạch; đẹp cả sáng lẫn tối, cả PC lẫn mobile. Menu hamburger, không thanh điều hướng dưới. Thanh tiến độ thẳng, mảnh, không hiện %.
- Ngôn ngữ thiết kế "Mực in và đèn ngủ" (22/12/2026): tranh là màu, giao diện chỉ có mực (`--ink`), giấy (`--bg`), đỏ bong bóng của logo (`--main`) và vàng đèn ngủ (`--lamp`). Dùng chính ngữ pháp truyện tranh: khung viền mực góc nhỏ (`--frame`, `--r`), bóng đổ lệch khi rê chuột (`--pop`, hoặc màu riêng của truyện `--acc`/`--story`), bong bóng thoại, hộp lời dẫn, gạch mực dưới tiêu đề. Chữ tựa là font **Phudu** (in hoa sẵn, nhà thiết kế Việt), chữ đọc là Be Vietnam Pro. Không thêm màu pastel, nền chấm bi hay lớp hạt (Nghĩa đã chê).
- Chuyển động ít thôi (Nghĩa 22/12: "anim hơi nhiều, giảm lại"): ở trang chủ chỉ banner chuyển động (nền phóng tới rất chậm, mảnh nhỏ bay, nền và nhân vật lệch nhau vài px theo chuột), bìa bay khi chuyển trang (0,4 giây), phần đầu trang hiện dần 0,5 giây một lần, thẻ nổi lên khi rê chuột. Không thêm hiệu ứng bật nảy, dâng từng dòng, hiện dần khi cuộn, phóng ảnh khi rê; hiệu ứng mới (nếu cần) chỉ là phản hồi khi người đọc bấm / rê.
- Hàng vuốt ngang: thẻ sau phải ló ra một phần và có thanh vị trí bên dưới.
- Hiệu ứng vừa phải, tôn trọng `prefers-reduced-motion`. Vùng chạm ≥ 44px. Ảnh luôn có width/height. Chữ phụ (`--ink2`) đạt tương phản ≥ 4.5:1 ở cả sáng và tối.
- Không bao giờ hiện số liệu giả (lượt xem, sao, xếp hạng); không có số thật thì không hiện.
- Đường dẫn tuyệt đối (`/truyen/...`); build tự gắn base.

## Kiểm tra trước khi deploy

1. `npm run build` xanh.
2. Chụp Playwright 390px và 1440px (thêm 360, 768 khi đổi bố cục), sáng và tối: trang chủ, Khám phá, trang truyện, một trang chương, /admin/. Không tràn ngang, không lỗi console. Chụp ở máy thì phục vụ `dist/` bằng `python3 -m http.server <cổng> -d dist` (`astro preview` không chạy được 2 bản cùng lúc).
3. Không bong bóng nào đè nhau / tràn khung. Playwright có sẵn ở `~/pt-coach/node_modules/playwright-core`, Chrome ở `/Applications/Google Chrome.app/Contents/MacOS/Google Chrome`. Cách đo: với mỗi `.panel`, lấy tâm `getBoundingClientRect()` + `offsetWidth/Height` của từng `.bb`, kiểm tra giao nhau.
4. Thử bật số liệu mà không cần Worker thật: trong Playwright chèn `data-api="http://api.test"` vào `<html>` và trả JSON giả cho `/stats`, `/rate`, `/view`.
5. Chấm giao diện bằng ảnh chụp (`5-cham-diem.md`).
- Ảnh nhỏ của chương (danh sách chương): mặc định khung có ảnh thứ 2; muốn chọn tay thì thêm `"thumb": "<tên ảnh>"` vào script.json (Pages CMS có trường này). Chọn khung có nhân vật, khớp tên chương.
