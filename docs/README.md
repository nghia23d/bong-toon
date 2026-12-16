# Mục lục tài liệu Nghĩa Toon

> **AI mới vào dự án: đọc hết trang này (khoảng 2 phút), rồi CHỈ mở những file mà bảng "Việc cần làm" chỉ tới.** Không đọc cả thư mục `docs/` một lượt: tốn token và không cần.

Nghĩa Toon là web đọc truyện tranh cuộn dọc tiếng Việt, chứa **nhiều truyện, nhiều thể loại** (manhwa Hàn, manhua Trung, manga Nhật, hiện đại, cổ trang…). Web tĩnh Astro 7, deploy GitHub Pages, không có backend. Chữ do AI viết theo quy trình ở đây, tranh do Codex CLI vẽ.

## Việc cần làm → đọc gì

| Việc | Đọc (theo thứ tự) | Sửa ở đâu | Lệnh |
| --- | --- | --- | --- |
| **Phối hợp Claude + Codex**, chia việc song song | `quy-trinh/0-phan-vai.md` | | |
| Làm **truyện mới** từ đầu | `quy-trinh/1-truyen-moi.md` → file thể loại trong `the-loai/` → `quy-trinh/2-kich-ban.md` | `docs/truyen/<slug>.md` + bộ dữ liệu truyện | xem file 1 |
| Viết / sửa **lời thoại, kịch bản** | `truyen/<slug>.md` → `quy-trinh/2-kich-ban.md` | `chapters/chXX/script.json` | `npm run build` |
| **Vẽ** chương / bản mẫu nhân vật | `quy-trinh/3-ve-anh.md` | `characters/`, `style/`, `tools/ve-anh/` | `CHI=<slug> bash tools/ve-anh/ve-con-thieu.sh 5` (song song; thêm `DOI=1` để tiết kiệm credit) |
| Sửa **giao diện web**, thêm truyện vào web, chống copy | `quy-trinh/4-web.md` | `src/` | `npm run build`, `npm run deploy` (agent khác đang sửa dở: `bash scripts/deploy-sach.sh`) |
| **Chấm điểm** chữ / tranh / giao diện | `quy-trinh/5-cham-diem.md` | (chỉ đọc) | prompt mẫu có sẵn |
| Thêm **thể loại / văn phong mới** | `the-loai/README.md` | `the-loai/<ten>.md`, `tools/ve-anh/khoi.mjs` | |
| Tránh lỗi cũ | `bai-hoc.md` | thêm dòng mới khi gặp lỗi mới | |

## Bản đồ thư mục

```
CLAUDE.md, AGENTS.md     Lối vào cho AI: luật cứng + trỏ về trang này.
docs/
  README.md              Trang này (mục lục).
  quy-trinh/             Cách làm, chung cho MỌI truyện: 0 phân vai, 1 truyện mới, 2 kịch bản, 3 vẽ ảnh, 4 web, 5 chấm điểm.
  the-loai/              Gói văn phong + nét vẽ theo thể loại (murim-han.md, …). Truyện chọn 1 gói.
  truyen/<slug>.md       Thẻ truyện: tóm tắt, nhân vật, thuật ngữ, luật, tiến độ. Đọc file này thay vì đọc hết dữ liệu.
  bai-hoc.md             Lỗi đã gặp và cách tránh.
world.json, glossary.json, characters/, story/, chapters/, style/   Dữ liệu truyện đầu (Gió Ngược), để ở gốc repo.
truyen/<slug>/           Dữ liệu các truyện sau, cùng bộ file + truyen.json (slug, goi, extra_speakers).
tools/ve-anh/            Script ghép prompt, gọi Codex vẽ, hậu kỳ ảnh. Truyện khác truyện gốc: thêm TRUYEN=<slug> trước lệnh.
tools/ve-anh/goi/        Gói thể loại bản máy đọc (STYLE/MOOD/AVOID/ROLE/MAU).
tools/kiem-tra.mjs       Kiểm tra nhất quán mọi truyện (npm run check).
src/                     Mã web. public/truyen/<slug>/ là ảnh đã nén. Thông tin truyện trên web: src/data/<slug>.json.
worker/, .pages.yml      Lượt xem + đánh giá (Cloudflare Worker, tùy chọn) và cấu hình Pages CMS. Xem quy-trinh/4-web.md.
logs/                    Log vẽ, chi phí (cost.csv).
scripts/                 deploy.sh (npm run deploy), deploy-sach.sh (deploy từ bản sạch khi có agent đang sửa).
```

## Luật cứng (mọi việc)

1. **Nhất quán là ưu tiên số 1**, từ chữ tới hình: nhân vật, thuật ngữ, xưng hô, giao diện giống nhau ở mọi nơi. Đổi một thứ thì đổi ở mọi file.
2. **Dễ hiểu trước, hay sau.** Người đọc lướt trên điện thoại phải hiểu ngay.
3. Mỗi thông tin chỉ có **một nguồn**: ngoại hình ở `bible.json`, giọng ở `voice.json`, thuật ngữ ở `glossary.json`, kịch bản ở `script.json`. Không chép tay sang nơi khác.
4. AI vẽ **không bao giờ vẽ chữ vào ảnh**. Mọi chữ là HTML trên web.
5. Không bịa lượt đọc, đánh giá, xếp hạng. Không đưa ảnh chụp truyện của người khác lên git (`tools/ve-anh/mau-net/`, `mau-ui/` chỉ để ở máy).
6. Việc lớn xong phải **chấm điểm** (file 5). 8–9/10 là đạt.
7. Giao diện web là của **nền tảng**, không gắn vào một truyện. Màu, họa tiết riêng của truyện chỉ nằm trong trang của truyện đó.
8. Ảnh dùng lại (`reuse`) ≤ 25% số khung, mỗi ảnh nguồn dùng lại tối đa 1 lần (chi tiết `quy-trinh/2-kich-ban.md`).
9. Ảnh lên web luôn có dấu chìm (tự động ở `nen-anh.mjs`); chống copy không được làm hỏng SEO (`quy-trinh/4-web.md`).
10. Trước việc nặng (vẽ, build, sao chép) xem `df -h /`, cần > 3 GB; không tạo bản sao repo đầy đủ.
11. Sau mỗi bài học mới: thêm 1 dòng vào `bai-hoc.md`. Quy trình sai thì sửa thẳng file quy trình.

## Giao việc cho AI khác (prompt mẫu)

Dán nguyên khối, thay phần trong `<>`:

```
Dự án ở ~/bong-toon. Đọc docs/README.md rồi chỉ đọc các file nó chỉ cho việc này.
Việc: <ví dụ: viết kịch bản chương 11 của truyện gio-nguoc, 20–25 khung>.
Ràng buộc: giữ nhất quán với docs/truyen/<slug>.md; làm xong tự chấm theo docs/quy-trinh/5-cham-diem.md;
chạy npm run build; báo lại: đã làm gì, điểm, còn thiếu gì. Không commit/deploy nếu tôi chưa nói.
```
