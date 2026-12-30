# Mục lục tài liệu Nghĩa Toon

> AI mới vào dự án: đọc `AGENTS.md` (luật cứng) và trang này, rồi **chỉ mở những file mà bảng dưới chỉ tới**.

## Việc cần làm → đọc gì, sửa gì, chạy gì

`<truyện>` = gốc repo với Ai Nhốt Gió?, `truyen/<slug>/` với mọi truyện khác. Thẻ truyện là file khác, ở `docs/truyen/<slug>.md`.

Chạy web trên máy: `npm install`, rồi `npm run dev` (`DRAFT=1 npm run dev` để thấy cả truyện nháp và chương chưa đăng). Đẩy `main` không làm web đổi, phải `npm run deploy`; chạy `git pull` trước, kẻo đè mất bài vừa sửa qua Pages CMS.

| Việc | Đọc | Sửa ở | Lệnh |
| --- | --- | --- | --- |
| Làm **truyện mới** | `quy-trinh/1a-nhanh-va-chuan.md` (bảy cửa, chốt gì trước để khỏi làm lại) → `quy-trinh/1-truyen-moi.md` (nhân vật đẹp, chấm đạt 9,5 rồi mới viết) → một gói trong `the-loai/` → `quy-trinh/2-kich-ban.md` | `docs/truyen/<slug>.md`, `truyen/<slug>/` | theo file 1 |
| Viết **chương mới** cho truyện đang có | `docs/truyen/<slug>.md`, `<truyện>/story/outline.md` → `quy-trinh/2-kich-ban.md` | `<truyện>/chapters/chXX/script.json` | `npm run check`, rồi lần lượt các dòng Chấm, Vẽ, Người lạ đọc thử, Đăng thêm chương bên dưới |
| Đặt **tên nhân vật, tên truyện**; viết và rà **lời thoại** cho đạt 9 trở lên | `quy-trinh/2c-ten-va-loi.md` (chuẩn, thang đếm lỗi, cách làm từng bước) | `chapters/chXX/script.json` qua `tools/loi/` | `TRUYEN=<slug> python3 tools/loi/in-loi.py`, ghi `chNN.txt`, `tools/loi/vong.sh <slug> <vòng>` |
| Sửa **lời thoại, vị trí bong bóng, kịch bản** | `docs/truyen/<slug>.md` → `quy-trinh/2-kich-ban.md` | `<truyện>/chapters/chXX/script.json` (`text`, `x`, `y` tính theo % khung) | `npm run check`, xem bằng `npm run dev`, commit, `npm run deploy` |
| **Vẽ, vẽ lại** khung bằng Codex | `quy-trinh/3-ve-anh.md` phần A | `<truyện>/chapters/`, `characters/` | `CHI=<slug> XEM=0 DOI=1 bash tools/ve-anh/ve-con-thieu.sh 5` |
| **Viết prompt** cho khung tranh (mọi truyện) | `quy-trinh/3a-mau-prompt.md` | `truyen/<slug>/ta-anh.json`, luật riêng ở `world.json → anime.soat` | `python3 tools/ve-anh/xuong/soat-prompt.py <chương>` |
| **Thiết kế nhân vật, nét, màu** cho truyện mới (vai stylist) | `quy-trinh/2b-stylist.md` | `truyen/<slug>/characters/*/bible.json`, `world.json → anime` | vẽ thử 4 kiểu nét, xếp cạnh truyện cũ, chọn kiểu khác nhất |
| **Vẽ, vẽ lại** khung bằng máy Mac (Dấu Giày Dưới Đáy Biển) | `quy-trinh/3b-anime-may-mac.md` | `truyen/<slug>/ta-anh.json` | `python3 tools/ve-anh/xuong/ra-hang.py <chương>`, rồi các bước trong file đó |
| **Chấm** ảnh, chữ, giao diện | `quy-trinh/5-cham-diem.md` | (chỉ đọc) | `TRUYEN=<slug> node tools/ve-anh/cham-anh.mjs <chương>` |
| **Soát mạch**: bùn, ướt, rách, đồ đã mất có giữ đúng qua các khung không (trước khi chấm) | `quy-trinh/5-cham-diem.md` mục SOÁT MẠCH | `ta-anh.json` hoặc `script.json` | `TRUYEN=<slug> .may-ve/venv/bin/python tools/ve-anh/xuong/soat-mach.py <chương…>` |
| **Gom theo nhân vật**: mọi khung có một người đứng cạnh nhau, soi áo, tóc, giày, dây chuyền có lệch không | `quy-trinh/3a-mau-prompt.md` mục 6 | `ta-anh.json` | `TRUYEN=<slug> .may-ve/venv/bin/python tools/ve-anh/xuong/gom.py <id nhân vật> [chương từ-đến]` |
| **Bảng mặt lớn**: soi thứ nhỏ trên mặt (bông tai, sẹo, băng dán, tàn nhang, màu mắt) của cả truyện trong vài tấm | `quy-trinh/3a-mau-prompt.md` mục 6 | | `TRUYEN=<slug> .may-ve/venv/bin/python tools/ve-anh/xuong/bang_mat.py [chương từ-đến]` |
| **Công cụ xem tranh, sửa lời, đăng web** dùng cho mọi truyện | `quy-trinh/1a-nhanh-va-chuan.md` mục 6 | | bảng lệnh ở mục đó |
| **Dò bóng thoại hỏng**: chữ tràn mép, hai bóng đè nhau, đo trên trang thật ở ba cỡ màn hình | `quy-trinh/5-cham-diem.md` | | `TRUYEN=<slug> node tools/ve-anh/soat-bong.mjs [chương…]` |
| **Người lạ đọc bản chữ** trước khi vẽ (thoại cạnh lời tả tranh) | `quy-trinh/1a-nhanh-va-chuan.md` cửa 5 | `script.json`, `ta-anh.json` | `TRUYEN=<slug> python3 tools/ve-anh/doc-chu.py <chương…>` |
| **Người lạ đọc thử** một chương (bắt buộc trước khi đăng) | `quy-trinh/5-cham-diem.md` mục ĐỌC THỬ | `<truyện>/story/da-ke.json` | `TRUYEN=<slug> node tools/ve-anh/doc-thu.mjs <chương>` |
| **Đăng thêm chương** của truyện đang ra | thẻ truyện, `quy-trinh/5-cham-diem.md` | `ra` và `updated` trong `src/data/<slug>.json`; đủ chương thì bỏ `ra`, `status` thành "Trọn bộ" | `TRUYEN=<slug> node tools/ve-anh/nen-anh.mjs`, `npm run build`, commit, push, `npm run deploy` |
| **Giao diện web**, ẩn / hiện truyện, chống copy | `quy-trinh/4-web.md` | `src/` | `npm run build`, `npm run deploy` |
| Deploy khi agent khác đang sửa dở | `quy-trinh/0-phan-vai.md` | commit phần mình trước | `bash scripts/deploy-sach.sh` |
| Chia việc cho nhiều AI | `quy-trinh/0-phan-vai.md` | | |
| Thêm **thể loại** mới | `the-loai/README.md` | `the-loai/<gói>.md` + `tools/ve-anh/goi/<gói>.mjs` | |
| Tránh lỗi cũ, gu của Nghĩa | `bai-hoc.md` | | |

## Truyện đang có

| Truyện | Thẻ | Vẽ bằng | Trên web |
| --- | --- | --- | --- |
| Ai Nhốt Gió? | `docs/truyen/gio-nguoc.md` | Codex, đủ | trọn bộ 10 chương |
| Tin Nhắn Lúc 23 Giờ 11 | `docs/truyen/huong-cuoi.md` | Codex, đủ | trọn bộ 10 chương |
| Hổ Phải Thua | `docs/truyen/ho-phai-thua.md` | Codex, đủ | trọn bộ 10 chương |
| Mười Ngày Cuối Làm Vợ Chàng | `docs/truyen/muoi-ngay-huu-thu.md` | Codex, đủ | trọn bộ 10 chương |
| Dấu Giày Dưới Đáy Biển | `docs/truyen/chay-truoc-bien.md` | máy Mac (Anima vẽ, klein sửa); đã vẽ lại đủ 14 chương 26/12 | trọn bộ 14 chương |
| Thuê Anh Xin Lỗi Em | `docs/truyen/thue-anh-xin-loi-em.md` | Codex, đủ | trọn bộ 10 chương |
| Ngày Mai Có Án | `docs/truyen/ngay-mai-co-an.md` | Codex, vẽ đủ 10 chương | trọn bộ 10 chương (29/12/2026) |
| Kẻ Mượn Bóng | `docs/truyen/ke-muon-bong.md` | máy Mac (Anima), đang vẽ | chương 1 tới 6 (30/12/2026) |
| Đừng Hứa Với Sói | `docs/truyen/soi-khong-that-hua.md` | máy Mac (Anima), đang vẽ | chương 1 tới 3 (30/12/2026) |
| Hải Tặc Đi Xin | `docs/truyen/hai-tac-di-xin.md` | máy Mac (Anima) | chương 1 (29/12/2026) |
| Tiệm Mất Gì Cũng Tìm | `docs/truyen/lac-oi-tim-gium.md` | máy Mac (Anima), kịch bản đã khoá lời, chờ vẽ | chưa đăng |
| Thiên Hạ Đệ Nhất Té | `docs/truyen/phai-te.md` | máy Mac (Anima), kịch bản đã chốt, chờ vẽ | chưa đăng |
| Trứng Không Chịu Nở | `docs/truyen/trung-khong-chiu-no.md` | máy Mac (Anima), kịch bản đã chốt, đang chọn nét | chưa đăng |
| Hát Trúng Tim Đen | `docs/truyen/hat-trung-thi-ve.md` | máy Mac (Anima), kịch bản đã chốt, đang chọn nét | chưa đăng |

**Tên cũ → tên mới (đổi 30/12/2026, nhật ký cũ trong `logs/` còn dùng tên cũ, slug và id nhân vật không đổi):** Gió Ngược → Ai Nhốt Gió? · Hương Cuối → Tin Nhắn Lúc 23 Giờ 11 · Mười Ngày Hưu Thư → Mười Ngày Cuối Làm Vợ Chàng · Chạy Trước Biển → Dấu Giày Dưới Đáy Biển · Sói Không Thất Hứa → Đừng Hứa Với Sói · Lạc Ơi, Tìm Giùm! → Tiệm Mất Gì Cũng Tìm · Phái Té → Thiên Hạ Đệ Nhất Té · Hát Trúng Thì Về → Hát Trúng Tim Đen. Tên nhân vật mới xem `characters/<id>/bible.json → name`.

Số khung còn thiếu của mọi truyện: `node tools/ve-anh/con-thieu.mjs`. Đừng chép số này vào tài liệu.

## Bản đồ thư mục

```
AGENTS.md, CLAUDE.md     Luật cứng cho AI (CLAUDE.md chỉ nạp AGENTS.md).
docs/
  quy-trinh/             Cách làm chung cho mọi truyện: 0 phân vai, 1a nhanh và chuẩn (đọc trước), 1 truyện mới, 2 kịch bản, 3 vẽ ảnh, 3a mẫu prompt, 3b vẽ cả chương bằng Anima, 4 web, 5 chấm điểm.
  the-loai/              Gói văn phong + nét vẽ. Mỗi truyện chọn một gói.
  truyen/<slug>.md       Thẻ truyện: tóm tắt, nhân vật, thuật ngữ, luật, việc còn dở.
  y-tuong/               Ý tưởng truyện chưa làm.
  bai-hoc.md             Lỗi sẽ lặp lại và gu của Nghĩa.
truyen/<slug>/           Dữ liệu một truyện: truyen.json, world.json, glossary.json, story/outline.md, story/da-ke.json (tóm tắt cho đọc thử),
                         characters/<id>/ (bible.json, voice.json, default.png), props/ và places/ (ảnh mẫu đồ vật, nơi chốn),
                         ref/bia.png, chapters/chXX/ (script.json, out/ = PNG gốc).
world.json, glossary.json, characters/, story/, chapters/, style/   Cùng bộ file đó của Ai Nhốt Gió?, nằm ở gốc repo.
public/truyen/<slug>/    Ảnh đã nén cho web. public/assets/: logo, ảnh chia sẻ.
src/                     Mã web. Thông tin truyện hiện trên web: src/data/<slug>.json.
tools/kiem-tra.mjs       npm run check. tools/web/: ảnh nhỏ cho web.
tools/ve-anh/            Vẽ, nén, chấm ảnh. goi/ = gói thể loại bản máy đọc, ref/ = logo và bìa mẫu.
                         out/, log/, mau-net/, mau-ui/ là đồ tạm, không lên git.
worker/, .pages.yml      Bộ đếm lượt xem riêng (chưa bật) và cấu hình Pages CMS.
scripts/                 deploy.sh, deploy-sach.sh.
logs/                    Nhật ký vẽ, điểm chấm từng vòng (cham-<slug>/), credit (cost.csv, token.csv). Không cần đọc.
.may-ve/                 Model vẽ trên máy, ~5 GB, không lên git. Xóa được khi không vẽ nữa.
```

## Giao việc cho AI khác (câu mẫu)

```
Dự án ở ~/bong-toon. Đọc AGENTS.md và docs/README.md rồi chỉ đọc các file nó chỉ cho việc này.
Việc: <ví dụ: viết kịch bản chương 11 của truyện gio-nguoc, 20–25 khung>.
Làm xong tự soát theo docs/quy-trinh/5-cham-diem.md, chạy npm run build, báo lại: đã làm gì, điểm, còn thiếu gì.
Không commit/deploy nếu tôi chưa nói.
```
