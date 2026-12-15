# Gió Ngược (`gio-nguoc`)

Thể loại: hành động, cổ trang, huyền huyễn · Gói văn phong: `docs/the-loai/murim-han.md` · 16+ · Phần một: 10 chương (bản thử, 10–18 khung một chương)

## Một câu

Ngày gió của Vân Đô tắt, tín sứ tập sự Vy nhặt được một lá thư không tên người nhận và phải mang nó lên tầng chín Tháp Phong, nơi kẻ giữ gió đã nhốt cả bầu trời.

## Chủ đề và giọng kể

- Chữ tín và lời xin lỗi muộn: một lá thư trễ mười năm, một người cha chờ, một người đưa thư mang lỗi.
- Hành động trưởng thành, ít lời; mỗi chương có một nhịp hài nhỏ (Lốc, Sấm, Khoa).
- Hình kể chuyện, lời dẫn chỉ để nối cảnh.

## Nhân vật

| id | Tên | Vai | Xưng / gọi | Tật nói |
| --- | --- | --- | --- | --- |
| vy | Vy | Nữ chính, tín sứ tập sự tuyến Bắc, dân tầng đáy | ta / ngươi; bà, ông với người già | Câu cụt; "Thư đã nhận là thư phải tới." |
| loc | Lốc | Cáo gió trắng, mang một mảnh gió | không nói | Tai, đuôi, mắt sáng xanh |
| sam | Sấm | Tín sứ hạng nhất, hiệu Lôi Điện | ta; gọi Vy "tân binh" (ch9 mới gọi "tín sứ"), Khoa "thợ" | Mở bằng "Hừ." |
| khoa | Khoa | Thợ máy, tay phải bằng đồng | ta / ngươi; gọi Sấm "hạng nhất" khi trêu | Nói bằng con số |
| batu | Bà Tư | Chủ trà quán, cựu tín sứ, chân trái bằng đồng | lão nương; gọi Vy "nha đầu" | Gõ tẩu trước khi nói điều quan trọng |
| tran | Lão Trấn | Người giữ gió ở tầng chín Tháp Phong | lão phu | Câu cụt, im một nhịp rồi mới đáp |
| hound | Sói bão | Đàn sói mây giông canh tháp | không nói | |

Ngoại hình: `characters/<id>/bible.json` (vẽ) và `src/data/gio-nguoc.json → cast` (hiện trên web) phải khớp nhau.

## Thuật ngữ dùng trong thoại

dòng gió (luồng gió giữa các đỉnh núi, tín sứ cưỡi đao trên đó) · tín sứ · tầng đáy · dấu sáp (dấu trên thư, tự kéo về phía người nhận, càng gần càng sáng) · sói bão · tường bão (vòng bão quanh tháp) · Tháp Phong · sức gió dự trữ · Mộc Điểu (máy bay gỗ của Khoa) · Diều Tín (diều đưa thư đời cũ) · mảnh gió (Lốc).
Từ cấm và từ thay: `glossary.json → _cam` (`npm run check` tự bắt).

## Luật thế giới đã chốt

`world.json → rules` và cuối `story/outline.md`. Tóm tắt: gió không tắt mà bị lão Trấn khóa trong tháp đúng ngày tròn mười năm không có thư của con gái; tín sứ chỉ còn chút sức gió dự trữ; sói bão săn mảnh gió (Lốc), không săn lá thư; cổng dưới tháp đóng, đường còn lại là cửa tầng chín.

## Chương

| # | Tên | Khung | Ảnh mới cần vẽ |
| --- | --- | --- | --- |
| 1 | Ngày gió tắt | 18 | 18 |
| 2 | Dấu sáp mười năm | 14 | 13 |
| 3 | Lôi Điện | 15 | 14 |
| 4 | Mộc Điểu | 13 | 12 |
| 5 | Mắt bão | 11 | 11 |
| 6 | Kẻ giữ gió | 10 | 9 |
| 7 | Trà nguội | 10 | 9 |
| 8 | Diều Tín | 11 | 11 |
| 9 | Giao tận tay | 10 | 9 |
| 10 | Gió về | 10 | 10 |

Đã vẽ đủ 116/116 ảnh (16/12/2026). Số lượt vẽ từng chương: `logs/cost.csv`.

## Điểm đã chấm (Codex)

- Logic cốt truyện: 5 → khoảng 8 sau khi vá.
- Lời thoại (16/12/2026): 7,5 → 8,5 → 8,5 (vòng 3 chỉ còn lỗi vặt, đã sửa). Góp ý bỏ qua: "Gọi ngươi là Lốc nhé" (sai giọng Vy).
- Tranh 10 chương (16/12/2026): 8/10 (nhất quán 8, nét 9, sạch 9, kể chuyện 7). Hai khung bị nêu (6.05 Trấn không mũ, 10.08 Trấn cầm mũ) là cố ý: hồi tưởng dùng phiên bản `tre`, cảnh trà quán là cử chỉ hạ mình.
- Vị trí bong bóng: soát bằng mắt từng khung có thoại chương 1–10, sửa khoảng 30 bong bóng sai người nói.

## File dữ liệu

`world.json`, `glossary.json`, `characters/<id>/`, `story/outline.md`, `chapters/chXX/script.json`, `style/anchor-*.png`, `src/data/gio-nguoc.json`, ảnh ở `public/truyen/gio-nguoc/`.

## Việc còn dở

- Vẽ lại bìa và chân dung nhân vật theo nét mới (`node tools/ve-anh/ve-bia.mjs --bia | codex …`).
- Ảnh nhân vật tách nền (`characters/_cutout/<id>.png`) cho hiệu ứng "bước ra khỏi khung": chưa có.
- Kể chuyện bằng hình mới 7/10: chương đang 10–18 khung, ngắn so với chuẩn mới 20–25. Muốn kéo dài phải đổi cách đặt tên ảnh (đang theo số thứ tự khung) trước khi chèn khung.
- Phần hai: kéo dài mỗi chương lên 25–40 khung (chèn khung, dùng `reuse`), móc ở 10.10: một dấu sáp lạ nữa.
