# 1. Làm truyện mới

Đọc khi: bắt đầu một truyện từ con số 0. Thời gian thật của Gió Ngược (10 chương, 122 khung): chữ khoảng 1 buổi, vẽ khoảng 5 giờ máy chạy.

## Trước khi bắt đầu, chốt 4 thứ với chủ dự án

1. **Thể loại + gói văn phong**: chọn 1 file trong `docs/the-loai/` (chưa có thì tạo theo `the-loai/README.md`).
2. **Ý tưởng một câu** (logline) và chủ đề.
3. **Độ dài**: số chương, số khung mỗi chương (chủ dự án thích **20–25 khung**; 10–18 là hơi ngắn).
4. **Slug** (chữ thường, gạch nối, không dấu), ví dụ `gio-nguoc`.

## Các bước

| # | Làm gì | Ra file | Kiểm tra trước khi qua bước sau |
| --- | --- | --- | --- |
| 1 | Thế giới, từ điển thuật ngữ, nhân vật (ngoại hình + giọng), dàn ý | `world.json`, `glossary.json`, `characters/<id>/bible.json` + `voice.json`, `story/outline.md` | Làm đủ các bảng ở mục **"Viết một lần đạt"** của `2-kich-ban.md` (luật, giờ, ai biết gì, vật chứng, phản diện ẩn) rồi mới viết khung. Luật mới ghi vào `world.json → rules`. |
| 2 | Thẻ truyện | `docs/truyen/<slug>.md` (chép mẫu ở cuối file này) | Đủ mục, không mâu thuẫn với bước 1. |
| 3 | Bản mẫu nhân vật | `characters/<id>/default.png` | Từng tấm: đúng giới tính, loài, `identity_keys`. Xem `3-ve-anh.md`. |
| 4 | Kịch bản từng chương | `chapters/chXX/script.json` | Ba lượt rà chữ (`2-kich-ban.md`), chấm > 9 (Nghĩa chốt 16/12). **Rà chữ trước khi vẽ**: sửa thoại miễn phí, sửa cảnh tốn ảnh. |
| 5 | Vẽ chương 1, chọn ảnh chuẩn nét | `chapters/ch01/out/`, `style/anchor-A…E.png` | Chủ dự án xem chương 1 trước khi vẽ tiếp. |
| 6 | Vẽ các chương còn lại | `CHI=<slug> DOI=1 bash tools/ve-anh/ve-con-thieu.sh 5` | Xem tờ tổng hợp mọi khung sau mỗi chương; khung lệch thì xóa và vẽ lại. |
| 7 | Đưa lên web | `src/data/<slug>.json`, `npm run build`, `npm run deploy` | Xem `4-web.md`: chụp 390 và 1440, không tràn, không đè chữ. |
| 8 | Chấm cuối + báo cáo | | Chữ, tranh, giao diện đều > 9 (riêng ảnh 8–9 là đạt, khung dưới 8 vẽ lại); nhân vật và bối cảnh phải ổn mới duyệt vẽ. Chuẩn mẫu: Gió Ngược (Nghĩa đã ưng), truyện mới không được kém hơn. Cập nhật `docs/truyen/<slug>.md` và `bai-hoc.md`. |

Điểm DỪNG xin duyệt: sau bước 1, sau bước 3, sau chương 1 (bước 5). **Chủ dự án giao việc buổi tối / nói "làm full" / "tự quyết" thì không dừng: làm trọn gói chữ + ảnh + soát + deploy, sáng gửi báo cáo** (ghi rõ các quyết định đã tự chọn). Truyện phải mạch lạc, logic; mỗi chương có móc cuối (`2-kich-ban.md`).

## Cốt truyện phải hay (làm trước mọi thứ khác)

Chủ dự án chê Gió Ngược "làng nhàng": một chuyến giao thư qua từng chặng, trở ngại nào cũng vượt được, cái giá không đủ đau, không có cú lật. Truyện mới phải **đặc biệt, ấn tượng**:
- **Ý tưởng một câu phải lạ**: đọc logline là muốn biết tiếp. Nếu dùng mô-típ quen (mất trí nhớ, hợp đồng hôn nhân, báo thù…) thì phải bẻ nó theo cách chưa ai làm.
- **Plot twist khi hợp**: một cú lật làm người đọc nhìn lại mọi chương trước; manh mối gieo công bằng từ sớm. Có thể thêm một cú lật cảm xúc gần cuối.
- **Cái giá thật**: nhân vật mất thứ quan trọng, lựa chọn nào cũng đau; phản diện có lý do riêng.
- **Một "chữ ký" chỉ truyện này có** (một hình ảnh, một luật lệ, một cách kể lặp lại và leo thang).
- **Đồng hồ đếm ngược** cho cả truyện; mỗi chương leo thang, không có chương "đi đường".
- **Móc cuối mỗi chương** (`2-kich-ban.md`).
- Chấm dàn ý bằng agent Claude mới (khắt khe) thêm 2 tiêu chí "ấn tượng / đặc biệt" và "twist" (> 9) **trước khi viết kịch bản**. Truyện đã làm xong thì không sửa cốt truyện nữa.

## Thiết kế nhân vật (làm kỹ ở bước 1)

Nhân vật phải **nhìn vào là biết ai, biết tính**, không chung chung kiểu "AI đẹp".
- **Bóng dáng khác nhau**: vóc người, chiều cao, kiểu tóc khác hẳn nhau. Thử: tô đen cả nhân vật, vẫn đoán đúng ai.
- **Một màu chủ đạo** riêng và **1–2 món đồ đặc trưng** (sẹo, tay máy, tẩu, kính, khuyên tai…) có lý do trong truyện.
- **Tính cách lộ ra ngoài hình**: dáng đứng, nét mặt quen, cách ăn mặc (gọn / bừa / lòe loẹt) khớp với tính cách.
- **Một điểm "lệch"** làm nhân vật thật: tật xấu, thói quen buồn cười, nỗi sợ, mâu thuẫn bên trong.
- Tránh: mặt đẹp đều như nhau, tóc dài đen ai cũng có, áo không đặc điểm, tính cách chỉ là "lạnh lùng" hoặc "dễ thương".
- Mỗi nhân vật có `want` (muốn gì), `fear` (sợ gì), giọng nói riêng (`voice.json`); hai nhân vật không nói cùng một giọng.

## Nhiều truyện

- Truyện đầu (Gió Ngược) để ở gốc repo. **Truyện mới để ở `truyen/<slug>/`** với cùng bộ file, thêm `truyen.json`: `{"slug", "title", "goi", "extra_speakers": [id vai phụ không có bible]}`.
- Gói thể loại bản máy đọc: `tools/ve-anh/goi/<goi>.mjs` (ROLE, STYLE, MOOD, AVOID, MAU = thư mục ảnh mẫu nét hoặc null).
- Mọi script vẽ nhận truyện qua biến môi trường: `TRUYEN=<slug> bash tools/ve-anh/ve.sh 1`, `TRUYEN=<slug> node tools/ve-anh/nen-anh.mjs`. Ảnh ra `public/truyen/<slug>/`.
- Web: tạo `src/data/<slug>.json` (thông tin truyện + `cast`, xem `quy-trinh/4-web.md`); chương tự đọc từ `truyen/<slug>/chapters`. Đặt `"draft": true` để chưa hiện lên web.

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
