# Nghĩa Toon

Web đọc truyện tranh cuộn dọc (webtoon) tiếng Việt. Astro 7, web tĩnh, không có backend. Truyện đầu tiên: **Gió Ngược** (cổ trang huyền huyễn, 10 chương, mỗi chương 9 khung).

- Bản chạy thử: https://nghia23d.github.io/bong-toon/
- Kịch bản, nhân vật và lời thoại do nhóm viết. Tranh do AI vẽ (Codex CLI) theo bản mẫu nhân vật cố định.

## Chạy

```bash
npm install
npm run dev       # xem ở máy
npm run build     # dựng ra dist/
npm run deploy    # build rồi đẩy lên nhánh gh-pages (GitHub Pages)
```

## Cấu trúc

```
src/
  config.mjs            Tên web, mô tả, menu, tên miền. Sửa ở đây, mọi trang tự đổi.
  data/
    gio-nguoc.js        TRUYỆN: thông tin, hồ sơ nhân vật, kịch bản 10 chương (mô tả cảnh + lời thoại + chữ hiệu ứng).
    index.js            Danh sách truyện, hàm lấy ảnh khung, đường dẫn chương.
    anh.json            Do nen-anh.mjs ghi: kích thước và màu chủ đạo của từng ảnh. Không sửa tay.
  layouts/Base.astro    Khung chung + toàn bộ thẻ SEO (tiêu đề, mô tả, canonical, ảnh chia sẻ, dữ liệu cấu trúc).
  components/           Header, Footer, Logo, ChapterList.
  pages/
    index.astro                     Trang chủ: truyện nổi bật, danh sách chương, dàn nhân vật.
    truyen/[slug]/index.astro       Trang truyện: bìa, mô tả ngắn và dài, cốt truyện, chương, bản mẫu nhân vật.
    truyen/[slug]/[chap].astro      Trang đọc: dải khung cuộn dọc, lời thoại đặt đè bằng HTML.
    tu-truyen.astro                 Tủ truyện (lưu trên máy người đọc).
  scripts/
    store.js            Đọc/ghi localStorage: chỗ đang đọc dở, chương đã đọc, truyện đã lưu.
    app.js              Sáng/tối, tuyết, nút "Đọc tiếp", dấu đã đọc, tủ truyện.
    reader.js           Thanh tiến độ, nhớ vị trí, tải trước ảnh, ẩn hiện thanh trên, nút lên đầu/xuống cuối, phím ← →.
  styles/global.css     Toàn bộ CSS, chia mục theo chú thích. Biến màu ở đầu file.
public/
  assets/               Logo, ảnh chia sẻ mặc định.
  truyen/gio-nguoc/     bia.webp, nv/ (ảnh nhân vật), 01…10/ (khung từng chương).
tools/ve-anh/           Quy trình vẽ ảnh (xem dưới).
```

## Trang đọc hoạt động thế nào

- Mỗi khung là một ảnh dọc. Khoảng cách giữa các khung (`gap` trong kịch bản) dùng để tạo nhịp: 0 là dồn dập, số lớn là nín thở hoặc thời gian trôi.
- **Lời thoại và chữ hiệu ứng không nằm trong ảnh.** Chúng là HTML đặt đè lên ảnh theo tọa độ % ghi trong kịch bản, nên chữ tiếng Việt luôn nét, sửa câu thoại không phải vẽ lại, và máy đọc màn hình đọc được. Bốn loại: `say` (thoại), `think` (nghĩ), `shout` (hét), `narr` (lời dẫn).
- Cuộn mượt: mỗi khung giữ sẵn chỗ theo đúng tỉ lệ ảnh và tô sẵn màu chủ đạo của ảnh, nên không giật và không nháy trắng. Ảnh của các khung cách khoảng ba màn hình được tải trước; gần cuối chương thì tải trước chương sau.
- Web nhớ chương và vị trí đang đọc dở trên máy người đọc (localStorage), không cần tài khoản.

## Viết truyện

Sửa `src/data/gio-nguoc.js`. Mỗi khung là `P(mô tả cảnh tiếng Anh, [nhân vật], [lời thoại], { sfx, gap })`:

```js
P('VY holding up an old cream envelope ...', ['vy', 'loc'],
  [['think', 34, 12, 'Phong thư này không có trong sổ.']],   // [loại, x%, y%, chữ]; x,y là tâm bong bóng
  { sfx: ['KÉTTT', 66, 58, 10], gap: 60 })                    // [chữ, x%, y%, độ nghiêng]
```

Quy ước: mỗi khung tối đa ba câu thoại ngắn; bong bóng đặt ở 12% trên hoặc 12% dưới của khung (ảnh được vẽ chừa hai vùng đó); mỗi chương kết bằng một cái móc (`hook`).

Hồ sơ nhân vật (`CAST`) có: ngoại hình, tính cách, `want` (muốn gì), `fear` (sợ gì), `voice` (cách nói). Viết thoại chương mới thì bám theo `voice` để giọng nhân vật không đổi.

## Vẽ ảnh (tools/ve-anh)

Ảnh do Codex CLI vẽ bằng công cụ vẽ có sẵn (trừ vào hạn mức gói ChatGPT, không cần API key).

| File | Việc |
| --- | --- |
| `bible.mjs` | Hồ sơ ngoại hình tiếng Anh cố định của từng nhân vật, bối cảnh, nét vẽ. **Nguồn duy nhất**, không gõ lại ở nơi khác. |
| `ref/` | Bản mẫu đã duyệt: `sheet-a.png` (Vy + Lốc, Khoa, Sấm), `sheet-b.png` (Bà Tư, Trấn, bão lang), `sheet-mat.png` (chân dung cận), `bia.png`, `logo.png`. Gửi kèm mọi lượt vẽ. |
| `mau-net/` | Ảnh mẫu nét vẽ, chỉ để ở máy (đã gitignore vì là ảnh chụp truyện của người khác). Chỉ dùng làm mẫu nét, không chép nhân vật. |
| `tao-prompt.mjs` | Ghép prompt một chương = nét vẽ + bối cảnh + hồ sơ nhân vật có mặt + mô tả từng khung. |
| `ve.sh` | Gọi Codex vẽ các khung còn thiếu của một chương, lặp tới khi đủ. |
| `nen-anh.mjs` | PNG → WebP 1000px vào `public/`, ghi `src/data/anh.json`. |

```bash
bash tools/ve-anh/ve.sh 3        # vẽ chương 3 (khung đã có thì bỏ qua)
node tools/ve-anh/nen-anh.mjs    # nén và ghi kích thước
npm run build
```

Vẽ lại một khung: xóa `tools/ve-anh/out/03/05.png` rồi chạy lại hai lệnh trên (thêm `--lai` cho `nen-anh.mjs` nếu ảnh cũ đã nén).

Giữ nhân vật nhất quán: (1) hồ sơ chữ cố định trong `bible.mjs`, (2) ba tấm bản mẫu gửi kèm mọi lượt vẽ, (3) khi đã có một khung đẹp, chép nó thành `ref/neo.png` để làm chuẩn nét cho các chương sau, (4) xem lại từng chương, khung nào lệch thì xóa và vẽ lại.

## SEO

- Mỗi trang có tiêu đề, mô tả, canonical và ảnh chia sẻ riêng (trang chương dùng khung đầu của chương).
- Dữ liệu cấu trúc: `WebSite`, `BreadcrumbList`, `ComicSeries` (trang truyện), `ComicIssue` (trang chương).
- `sitemap-index.xml` và `robots.txt` tự sinh. Tủ truyện và 404 không cho index.
- Khi có tên miền thật: sửa `SITE.url` trong `src/config.mjs`, rồi khai báo sitemap ở Google Search Console.

## Việc chưa làm

- Chưa có tìm kiếm, bảng xếp hạng, thể loại: web mới có một truyện nên các mục này sẽ trống.
- Chưa có bình luận, tài khoản, đếm lượt đọc (cần backend).
- Chưa kiểm tra lệch nhân vật tự động; hiện duyệt bằng mắt từng chương.
