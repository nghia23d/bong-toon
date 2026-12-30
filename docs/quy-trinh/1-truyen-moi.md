# 1. Làm truyện mới

Đọc khi: bắt đầu một truyện từ con số 0. Đọc `1a-nhanh-va-chuan.md` trước: bảy cửa phải qua, kèm lý do.

**Mọi file của truyện mới nằm trong `truyen/<slug>/`.** Bộ file ở gốc repo là của Ai Nhốt Gió?, ghi vào đó là đè mất.

## Trước khi bắt đầu, chốt 4 thứ với chủ dự án

1. **Thể loại + gói văn phong**: chọn 1 file trong `docs/the-loai/` (chưa có thì tạo theo `the-loai/README.md`).
2. **Ý tưởng một câu** (logline) và chủ đề.
3. **Độ dài**: số chương, số khung mỗi chương (chủ dự án thích **20–25 khung**; 10–18 là hơi ngắn).
4. **Slug** (chữ thường, gạch nối, không dấu), ví dụ `gio-nguoc`.

## Nhân vật đẹp trước, rồi mới viết truyện (Nghĩa chốt 24/12/2026)

Bản đầu của Dấu Giày Dưới Đáy Biển có cốt truyện hay mà Nghĩa không muốn đọc, vì nhân vật xấu, nhân vật chính nhìn không ra nam hay nữ. Từ nay:

1. Có ý tưởng một câu là lên danh sách **mọi nhân vật có tên**: vai chính, phản diện, người già, trẻ con, vai phụ. Viết ngoại hình theo mục "Thiết kế nhân vật" bên dưới.
2. **Codex vẽ** mỗi người một tờ mẫu và một chân dung có ánh sáng, bối cảnh của truyện. Không dùng model trên máy cho tờ mẫu.
3. Hai agent mới chấm bằng câu lệnh "Nhân vật đẹp" ở `5-cham-diem.md`. Đạt khi **vai chính và phản diện từ 9,5, mọi người còn lại từ 9**, và người chấm chưa đọc hồ sơ vẫn đoán đúng nam nữ, tuổi, tính cách.
4. Ai chưa đạt thì vẽ lại người đó. **Còn một người chưa đạt thì chưa viết dàn ý, kịch bản.**

Vai phản diện cũng phải đẹp: lạnh, nguy hiểm, có sức hút. Người già thì đẹp lão, trẻ con thì dễ thương.

## Các bước

Đường dẫn dưới đây tính từ `truyen/<slug>/`, trừ khi ghi rõ `docs/` hoặc `src/`.

| # | Làm gì | Ra file | Kiểm tra trước khi qua bước sau |
| --- | --- | --- | --- |
| 0 | Khai báo truyện | `truyen.json`: `{"slug", "title", "goi", "main": "<id nhân vật chính>", "extra_speakers": [id vai phụ không có bible]}` | `goi` trùng tên một file trong `tools/ve-anh/goi/`. |
| 1 | Nhân vật: ngoại hình, tờ mẫu, chân dung | `characters/<id>/bible.json`, `default.png`, `portrait.png` | Đạt mục "Nhân vật đẹp trước" ở trên. Từng tấm: đúng giới tính, tuổi, `identity_keys`. Xem `3-ve-anh.md`. |
| 2 | Thế giới, từ điển thuật ngữ, giọng nhân vật, dàn ý | `world.json`, `glossary.json`, `characters/<id>/voice.json`, `story/outline.md` | Làm đủ các bảng ở mục **"Viết một lần đạt"** của `2-kich-ban.md` (luật, giờ, ai biết gì, vật chứng, phản diện ẩn) rồi mới viết khung. Luật mới ghi vào `world.json → rules`; nơi chốn vào `places` (`id`, `visual_en`), luật cho mọi khung hình vào `draw_rules_en`. |
| 3 | Thẻ truyện; mẫu đồ vật, nơi chốn lặp lại; quần áo khác của nhân vật | `docs/truyen/<slug>.md` (chép mẫu ở cuối file này), `props/<id>.json` + `.png`, `places/<id>.png`, `characters/<id>/<bộ đồ>.png` | Đủ mục, không mâu thuẫn với bước 1, 2. |
| 4 | Kịch bản từng chương | `chapters/chXX/script.json` | Ba lượt rà chữ (`2-kich-ban.md`), chấm đạt (`5-cham-diem.md`). **Rà chữ trước khi vẽ**: sửa thoại miễn phí, sửa cảnh tốn ảnh. |
| 5 | Vẽ chương 1, chọn ảnh chuẩn nét | `chapters/ch01/out/`, `style/anchor-A…E.png` | Chủ dự án xem chương 1 trước khi vẽ tiếp. |
| 6 | Vẽ các chương còn lại | Viết lời tả theo `3a-mau-prompt.md` (mục 2 làm ngay từ bước 1), rồi `3-ve-anh.md`: Codex (phần A) hoặc máy Mac (phần B) | Xem tờ tổng hợp mọi khung sau mỗi chương; khung lệch thì xóa và vẽ lại. |
| 7 | Đưa lên web | `src/data/<slug>.json` (`draft`, `ra`: xem `4-web.md`), bìa (`ve-bia.mjs`), chân dung mọi người trong `cast` (`ve-bia.mjs`, hoặc cắt từ khung đẹp bằng `cat-chan-dung.py`), `story/da-ke.json` cho đọc thử, thêm dòng ở bảng "Truyện đang có" của `docs/README.md` và ở `README.md`; `npm run build`, `npm run deploy` | Xem `4-web.md`: chụp 390 và 1440, không tràn, không đè chữ. |
| 8 | Chấm cuối + báo cáo | | Đạt theo bảng ngưỡng ở `5-cham-diem.md`; nhân vật và bối cảnh phải ổn mới duyệt vẽ. Chuẩn mẫu: Ai Nhốt Gió? (Nghĩa đã ưng), truyện mới không được kém hơn. Cập nhật `docs/truyen/<slug>.md` và `bai-hoc.md`. |

Điểm DỪNG xin duyệt: sau bước 1 (gửi ảnh cả dàn nhân vật kèm điểm), sau bước 2, sau chương 1 (bước 5). **Chủ dự án giao việc buổi tối / nói "làm full" / "tự quyết" thì không dừng: làm trọn gói chữ + ảnh + soát + deploy, sáng gửi báo cáo** (ghi rõ các quyết định đã tự chọn). Truyện phải mạch lạc, logic; mỗi chương có móc cuối (`2-kich-ban.md`).

## Cốt truyện phải hay (làm trước mọi thứ khác)

Chủ dự án chê Ai Nhốt Gió? "làng nhàng": một chuyến giao thư qua từng chặng, trở ngại nào cũng vượt được, cái giá không đủ đau, không có cú lật. Truyện mới phải **đặc biệt, ấn tượng**:
- **Ý tưởng một câu phải lạ**: đọc logline là muốn biết tiếp. Nếu dùng mô-típ quen (mất trí nhớ, hợp đồng hôn nhân, báo thù…) thì phải bẻ nó theo cách chưa ai làm.
- **Plot twist khi hợp**: một cú lật làm người đọc nhìn lại mọi chương trước; manh mối gieo công bằng từ sớm. Có thể thêm một cú lật cảm xúc gần cuối.
- **Cái giá thật**: nhân vật mất thứ quan trọng, lựa chọn nào cũng đau; phản diện có lý do riêng.
- **Một "chữ ký" chỉ truyện này có** (một hình ảnh, một luật lệ, một cách kể lặp lại và leo thang).
- **Đồng hồ đếm ngược** cho cả truyện; mỗi chương leo thang, không có chương "đi đường".
- **Móc cuối mỗi chương** (`2-kich-ban.md`).
- Chấm dàn ý bằng agent Claude mới (khắt khe) thêm 2 tiêu chí "ấn tượng / đặc biệt" và "twist" (> 9) **trước khi viết kịch bản**. Truyện đã làm xong thì không sửa cốt truyện nữa.

## Thiết kế nhân vật (làm kỹ ở bước 1)

Nhân vật phải **đẹp**, và **nhìn vào là biết nam hay nữ, biết ai, biết tính**, không chung chung kiểu "AI đẹp".
- **Mặt đẹp kiểu webtoon đang ăn khách**: mắt có hồn, tóc có khối và ánh sáng, nét mảnh, da có đổ bóng mềm. Vẻ mặt ở tờ mẫu là vẻ mặt thường ngày của người đó, đừng để cả dàn cùng cau mày.
- **Bóng dáng khác nhau**: vóc người, chiều cao, kiểu tóc khác hẳn nhau. Thử: tô đen cả nhân vật, vẫn đoán đúng ai.
- **Một màu chủ đạo** riêng và **1–2 món đồ đặc trưng** (sẹo, tay máy, tẩu, kính, khuyên tai…) có lý do trong truyện.
- **Tính cách lộ ra ngoài hình**: dáng đứng, nét mặt quen, cách ăn mặc (gọn / bừa / lòe loẹt) khớp với tính cách.
- **Một điểm "lệch"** làm nhân vật thật: tật xấu, thói quen buồn cười, nỗi sợ, mâu thuẫn bên trong.
- Tránh: mặt đẹp đều như nhau, tóc dài đen ai cũng có, áo không đặc điểm, tính cách chỉ là "lạnh lùng" hoặc "dễ thương".
- Mỗi nhân vật có `want` (muốn gì), `fear` (sợ gì), giọng nói riêng (`voice.json`); hai nhân vật không nói cùng một giọng.

## Mẫu thẻ truyện (`docs/truyen/<slug>.md`)

```markdown
# <Tên truyện> (`<slug>`)
Thể loại: <...> · Gói văn phong: `docs/the-loai/<file>.md` · Độ tuổi: <...> · Trạng thái: <...>

## Một câu
## Chủ đề và giọng kể
## Nhân vật (bảng: id · tên · vai trò · xưng / gọi người khác · tật nói)
## Thuật ngữ dùng trong thoại (từ dễ hiểu → nghĩa) · Từ cấm
## Luật thế giới đã chốt
## Chương (bảng: số · tên · số khung · ảnh đã vẽ · điểm chữ)
## File dữ liệu
## Việc còn dở
```
