# 2. Kịch bản và lời thoại

Đọc khi: viết hoặc sửa dàn ý, kịch bản, lời thoại. Quy tắc riêng của thể loại (xưng hô, từ ngữ, SFX) nằm trong file `docs/the-loai/<gói>.md` của truyện. Đọc file đó cùng file này.

## Cấu trúc truyện

1. Dàn ý cả bộ → arc → beat sheet từng chương → kịch bản từng khung (`story/outline.md` giữ ba tầng đầu).
2. Chuỗi nhân quả phải liền: mỗi chương trả lời "vì sao nhân vật làm vậy" bằng động cơ đã gieo trước, không nhờ trùng hợp.
3. Mở chương bằng một khung mạnh hoặc nối thẳng cliffhanger chương trước. Kết chương bằng một cái móc (xem mục "Móc cuối chương").
4. Độ dài: **20–25 khung một chương** (chủ dự án chọn: 10–18 hơi ngắn, quá dài thì ngán). **Ít nhất 75% là ảnh mới**; `reuse` (phóng một vùng ảnh có sẵn) chỉ cho khung phản ứng, cận mắt, cận tay ngay sau khung gốc. Luật cứng: reuse ≤ 25%, mỗi ảnh nguồn dùng lại tối đa 1 lần, không reuse chéo chương (trừ hồi tưởng), không 2 khung reuse liền nhau; cảnh nhắn tin dài phải đổi góc máy mỗi 2–3 tin (xem `docs/bai-hoc.md`).

## Móc cuối chương (bắt buộc)

Khung cuối mỗi chương phải làm người đọc **muốn bấm chương sau ngay**. Chọn một kiểu, đừng lặp một kiểu hai chương liền:
- **Tiết lộ nửa chừng:** thấy một phần sự thật, phần còn lại để chương sau.
- **Nguy hiểm ập tới:** nhân vật vừa thắng thì mối đe dọa mới xuất hiện ở khung cuối.
- **Câu hỏi mở:** một chi tiết lạ không ai giải thích (một dấu sáp lạ nữa, tin nhắn lúc 23:11).
- **Lựa chọn khó:** nhân vật phải chọn, chương dừng ngay trước lúc chọn.
- **Cú lật nhỏ:** điều người đọc tin bị đảo ngược ở khung cuối.

Cách làm: khung kế cuối im lặng hoặc `gap_after: "long"`, khung cuối cận mặt hoặc cận vật, câu ngắn. Ghi câu móc vào trường `hook` của chương (hiện ở cuối trang đọc). Chương cuối của phần: khép chuyện chính nhưng để lại một móc cho phần sau.

## Nhịp cuộn dọc

- Khoảng 40% số khung không có thoại (khung chỉ có lời dẫn `narr` vẫn tính là không thoại): để hình kể.
- Trước khoảnh khắc lớn: 1–2 khung im + khoảng trắng dài (`gap_after: "long"`).
- Mỗi chương có ít nhất 1 khung poster và 1 nhịp hài (trừ chương bi kịch).
- Hội thoại dài: cận A → cận B → hai người → phản ứng người thứ ba. Không quá 2 khung liền cùng góc máy.
- Bố cục một chương: khoảng 50% cận mặt, 30% trung cảnh, 10% cảnh rộng, 10% nhóm/poster.

## Định dạng `chapters/chXX/script.json`

```json
{ "n": 1, "title": "Ngày gió tắt", "panels": [
  { "id": "ch01-p05", "mood": "A", "place": "san-phong", "scene_tint": "cold blue",
    "shot": "close-up, low angle, ponytail cut off at the top edge",
    "cast": [{ "id": "vy", "version": "default", "position": "fg", "expression": "cold glare" }],
    "action_en": "...", "background_en": "...", "technique": null,
    "dialogue": [{ "who": "vy", "type": "say", "text": "Ừ. Tránh ra.", "x": 55, "y": 10 }],
    "sfx": [{ "text": "XOẸT", "size": "L", "x": 30, "y": 60, "rotate": -12 }],
    "gap_after": "short", "reuse": null, "image": null }
]}
```

- `mood`: A–E, định nghĩa trong gói thể loại. `position`: `fg` (tiền cảnh) / `mid` hoặc `mg` (trung cảnh) / `bg` (hậu cảnh, nhỏ).
- `hook` (tùy chọn, ở cấp chương): câu móc, hiện ở cuối trang đọc của chương. `group_with`, `inset_portrait`: chưa dùng, để `null`.
- `type`: `say` thoại · `shout` hét (viền gai) · `yell` gào (khung méo) · `inner` nội tâm / câu chốt · `narr` lời dẫn · `sms` tin nhắn điện thoại (`x` < 50 = tin đến, xám, bên trái; `x` ≥ 50 = tin mình gửi, xanh, bên phải; xếp chồng giữa khung màn hình điện thoại được).
- `narr` dạng `"Tên — vai trò"` tự hiện thành **thẻ tên** góc trên trái: dùng cho lần đầu mỗi nhân vật xuất hiện.
- `x`, `y`: theo % khung. **`x` = vị trí ngang của người nói trong tranh** (đuôi bong bóng chỉ vào đó; web tự dịch thân bong bóng cho vừa khung). Viết trước khi vẽ thì chỉ là ước lượng: vẽ xong phải đối chiếu tranh và sửa lại. Bong bóng đặt ở dải trên (y ≈ 8–20) hoặc dải dưới (y ≈ 80–92); `narr` đặt y = 2 hoặc 98. Câu cùng hàng bị đè thì web tự tách (`src/scripts/bubbles.js`), nhưng vẫn nên đặt so le.
- `gap_after`: `short` cùng cảnh · `mid` đổi góc · `long` thời gian trôi / chuyển cảnh.
- `image`: tên file ảnh của khung (`"05"` → `out/05.png`, web `05.webp`); khung reuse để `null`. Khung chèn thêm sau này lấy id + chữ cái (`ch01-p05a`, image `"05a"`), nên chèn khung không làm lệch ảnh cũ.
- `reuse`: `{ "from": "ch01-p05", "crop": [x, y, w, h] }` theo %, không vẽ ảnh mới. `from` được trỏ sang **chương trước** nhưng phải là khung có ảnh vẽ thật (không trỏ vào một khung reuse khác).
- Prompt vẽ được ghép tự động từ các trường này. **Không ai viết prompt vẽ tay.**

## Lời thoại

1. **Dễ hiểu trước, hay sau.** Mỗi bong bóng một ý, chủ ngữ rõ, không đảo ngữ. Đọc to mà vấp thì viết lại.
2. Tối đa khoảng 20 chữ một bong bóng, 3 bong bóng một khung.
3. **Không giải thích điều hình đã cho thấy.** Lời dẫn ngắn, chỉ để nối cảnh, đổi thời gian, giới thiệu tên.
4. Mỗi nhân vật nói đúng `voice.json` của mình (xưng hô, độ dài câu, tật nói, từ cấm). Hai nhân vật không được nói cùng một giọng.
5. Thuật ngữ đúng `glossary.json`. Tên riêng lạ phải kèm nghĩa ở lần đầu ("Mộc Điểu, máy bay gỗ của Khoa").
6. Bước nhảy cảnh (đổi nơi, đổi giờ, thoát nạn) luôn có một câu dẫn nối. Lời dẫn luôn ở ngôi thứ ba (không dùng "lão nương", "ta" trong lời dẫn).
7. Không lặp một thông tin quá 2 lần trong cả truyện (lỗi hay gặp: nhân vật xin lỗi đi xin lỗi lại).
8. Thứ tự đọc: bong bóng nói trước nằm cao hơn / bên trái, câu đáp thấp hơn / bên phải.
9. Câu đáp phải khớp câu hỏi ngay trước nó ("Gửi cho ai?" → "Gửi lão Trấn…", không phải "Lão Trấn.").

## Ba lượt rà chữ (trước khi vẽ)

1. **Logic**: liệt kê lỗ hổng nhân quả, động cơ, thời gian, luật thế giới. Vá bằng thoại trước.
2. **Dễ hiểu**: chấm và viết lại câu khó.
3. **Đọc như người mới**: đọc từng khung như người chưa biết gì, ghi mọi chỗ khựng lại. Lượt này tìm ra nhiều lỗi nhất.

Prompt cho cả ba lượt có trong `5-cham-diem.md`.

## Checklist chốt chương

- [ ] Xưng hô đúng voice sheet; không câu nào sai giọng thể loại
- [ ] Không bong bóng > 20 chữ, không khung > 3 bong bóng
- [ ] Không thoại giải thích lại hình; không lặp thông tin
- [ ] Thuật ngữ đúng glossary; nhân vật mới có thẻ tên
- [ ] Có móc cuối chương, có khung poster
- [ ] Chính tả, dấu tiếng Việt
- [ ] Đổi thuật ngữ nào thì đã đổi cả `src/data/<slug>.js`, `world.json`, `story/outline.md`, tên chương
