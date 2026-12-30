# Ai Nhốt Gió? (`gio-nguoc`, tên cũ: Gió Ngược)

Thể loại: hành động, cổ trang, huyền huyễn · Gói văn phong: `docs/the-loai/murim-han.md` · 16+ · Phần một: 10 chương, 20–21 khung một chương

## Một câu

Ngày gió của Vân Đô tắt, tín sứ tập sự Nagi nhặt được một lá thư không tên người nhận và phải mang nó lên tầng chín Tháp Gió, nơi có người đã nhốt gió của cả thành.

## Chủ đề và giọng kể

- Chữ tín và lời xin lỗi muộn: một lá thư trễ mười năm, một người cha chờ, một người đưa thư mang lỗi.
- Hành động trưởng thành, ít lời; mỗi chương có một nhịp hài nhỏ (Mochi, Rai, Kaji).
- Hình kể chuyện, lời dẫn chỉ để nối cảnh.

## Nhân vật

| id | Tên | Vai | Xưng / gọi | Tật nói |
| --- | --- | --- | --- | --- |
| vy | Nagi | Nữ chính, tín sứ tập sự, dân tầng đáy | ta / ngươi; bà, ông với người già | Lém, lì, đùa khô mà mặt tỉnh; "Nhìn cũng gần. Không bay được thì ta đi bộ." |
| loc | Mochi | Cáo trắng, là gió trốn khỏi tháp (chương 5 mới lộ) | không nói | Tai, đuôi, mắt sáng xanh |
| sam | Rai | Tín sứ hạng nhất | ta; gọi Nagi "tân binh" (ch9 mới gọi "tín sứ") | Nói to, hay la, khoe (chữ "hạng nhất" tối đa ba lần cả truyện), làm việc tốt xong là chối |
| khoa | Kaji | Thợ máy, tay phải bằng đồng | ta / ngươi | Nói bằng con số, tiền |
| batu | Bà Ume | Chủ quán trà, từng là tín sứ, chân trái bằng đồng | già này; gọi Nagi "nhóc" | Gõ tẩu trước khi nói điều quan trọng |
| tran | Lão Genzo | Người trông gió ở tầng chín Tháp Gió | lão phu (suốt truyện) | Câu ngắn, im một nhịp rồi mới đáp |
| hound | Sói bão | Đàn sói mây giông canh tháp | không nói | |

Ngoại hình: `characters/<id>/bible.json` (vẽ) và `src/data/gio-nguoc.json → cast` (hiện trên web) phải khớp nhau.

## Thuật ngữ dùng trong thoại

dòng gió (luồng gió giữa các đỉnh núi, tín sứ cưỡi đao trên đó) · tín sứ · tầng đáy · dấu sáp (dấu trên thư, tự kéo về phía người nhận, càng gần càng sáng; chỉ hướng, không cho biết tên) · sói bão · tường bão (vòng bão quanh tháp) · Tháp Gió · hội đưa thư · chút sức gió trong người · Chim Gỗ (máy bay bằng gỗ của Kaji) · Diều Thư (diều của tín sứ ngày xưa) · thuyền gạo (hết gió thì không về được, gạo trong thành đủ ăn bảy ngày).
Từ cấm và từ thay: `glossary.json → _cam` (`npm run check` tự bắt).

## Luật thế giới đã chốt

`world.json → rules` và cuối `story/outline.md`. Tóm tắt: gió không tắt mà bị lão Genzo nhốt trong tháp sau đủ mười năm không có thư của con gái; tín sứ chỉ còn chút sức gió trong người; sói bão săn Mochi (gió trốn khỏi tháp), không săn lá thư; cổng dưới tháp đóng, đường còn lại là cửa tầng chín.

## Chương

| Số | Tên | Khung |
| --- | --- | --- |
| 1 | Ngày gió tắt | 21 |
| 2 | Lá thư không tên | 20 |
| 3 | Kẻ giật thư | 20 |
| 4 | Chim Gỗ | 20 |
| 5 | Trong mắt bão | 20 |
| 6 | Kẻ nhốt gió | 20 |
| 7 | Trà nguội | 20 |
| 8 | Diều Thư | 20 |
| 9 | Giao tận tay | 20 |
| 10 | Gió về | 20 |

## File dữ liệu

`world.json`, `glossary.json`, `characters/<id>/`, `story/outline.md`, `chapters/chXX/script.json`, `style/anchor-*.png`, `src/data/gio-nguoc.json`, ảnh ở `public/truyen/gio-nguoc/`.

## Việc còn dở
- Phần hai: chưa viết. Khung cuối 10.10 khép chuyện cha con lão Genzo (con gái gửi thư về sau một tháng), không để móc mở.

Điểm và nhật ký sửa từng vòng: `logs/cham-gio-nguoc/diem.md`. Khung còn thiếu: `node tools/ve-anh/con-thieu.mjs`.
