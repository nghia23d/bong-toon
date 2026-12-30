# 2. Kịch bản và lời thoại

Đọc khi: viết hoặc sửa dàn ý, kịch bản, lời thoại. Quy tắc riêng của thể loại (xưng hô, từ ngữ, SFX) nằm trong file `docs/the-loai/<gói>.md` của truyện. Đọc file đó cùng file này.

## Viết một lần đạt (rút từ 8 vòng chấm truyện 3, 16/12/2026: điểm từ 6,8 lên 8,8)

Làm đủ các bảng dưới trong `story/outline.md` **trước khi** viết khung. Mỗi mục là một lỗi đã tốn một vòng sửa.

1. **Luật thế giới:** viết một câu luật trên trang (ai được gì, che khỏi cái gì, ai thi hành), dùng y một cách ở mọi chương. Truyện 3: hưu thư mâu thuẫn ở 6 chỗ.
2. **Bảng giờ:** đơn vị giờ (giờ Ngọ/Dậu, canh), cách đếm ngày, đêm tính vào ngày nào, hạn chót. Câu nào nói giờ thì dò lại bảng.
3. **Bảng "ai biết gì, lúc nào"** cho từng nhân vật chính, từng chương. Mọi câu thoại lộ thông tin phải khớp bảng. Câu chốt kiểu "Sao huynh biết?" chỉ đứng được khi chi tiết đó chỉ người trong cuộc biết.
4. **Bảng vật chứng:** ai cầm vật gì ở từng khung (tờ thư bóc mấy lớp, cuộn tranh nằm đâu). Hai vật giống nhau thì ghi dấu nhận biết bằng hình (màu viền, hộp) vào `action_en` mọi khung có nó.
5. **Phản diện ẩn:** không là người giúp duy nhất (thêm người giúp thứ hai), không tự khai ngoại phạm hay động cơ, không độc thoại kế hoạch. Lộ bằng một câu lỡ lời chỉ kẻ thủ ác mới biết. Có ít nhất một hướng nghi giả sống tới gần cuối. Đồng phạm giấu mặt (tay áo, ánh đèn) tới lúc lật.
6. **Nhân vật chính tự chứng minh:** mỗi chương một vòng đoán → thử → trả giá. Không giải bằng may mắn hay người khác trao đáp án.
7. **Nhịp:** khoảng 32–40% khung không chữ. Cao trào dồn chứng cứ thì tách khung, cho hình nói. Nhân vật ít lời giữ ít lời (≤ 12 chữ một bong bóng), kể cả lúc giải thích. Một khung tối đa 2 người nói.
8. **Câu chữ ký** gieo 2–3 lần trước lúc trả. Móc cuối truyện không được mâu thuẫn với lời giải vừa xong.
9. **Cú lật bằng hình:** chi tiết lật (đường vá, nét chữ) phải được vẽ rõ ở khung gieo, đừng nói thêm inner làm lộ.
10. **Quy trình rẻ:** tự soát theo 9 mục trên rồi mới đưa chấm. Người chấm là agent Claude mới, khắt khe (người viết tự chấm cao hơn khoảng 0,4). Mỗi vòng sửa dùng agent viết MỚI chỉ đọc danh sách sửa và chương cần sửa (rẻ hơn gọi lại agent cũ ôm ~500k token). Sửa một sự kiện thì dò mọi chỗ nhắc tới nó trong bản in thoại. **Tối đa 3 vòng chấm** (Nghĩa chốt 16/12: 8–9 vòng là không ổn); hết 3 vòng thì chốt bản tốt nhất rồi vẽ, ghi điểm còn thiếu vào thẻ truyện.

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

- `sfx`: web chỉ hiện chữ đầu tiên, mỗi khung ghi một.
- `mood`: A–E, định nghĩa trong gói thể loại. `position`: `fg` (tiền cảnh) / `mid` hoặc `mg` (trung cảnh) / `bg` (hậu cảnh, nhỏ).
- `hook` (tùy chọn, ở cấp chương): câu móc, hiện ở cuối trang đọc của chương. `group_with`, `inset_portrait`: chưa dùng, để `null`.
- `type`: `say` thoại · `shout` hét (viền gai) · `yell` gào (vẽ giống `shout`) · `inner` nội tâm / câu chốt · `narr` lời dẫn · `vong` tiếng vọng, tiếng ma, tiếng cũ phát lại (viền sóng, chữ nghiêng, không đuôi) · `sms` tin nhắn điện thoại (`x` < 50 = tin đến, xám, bên trái; `x` ≥ 50 = tin mình gửi, xanh, bên phải; xếp chồng giữa khung màn hình điện thoại được). Thêm `"nhap": true` = tin gõ rồi mà chưa gửi (viền đứt, có chữ "chưa gửi"). · `card` thẻ gõ máy: giấy kem, chữ tím, chữ m đỏ tụt xuống (Thuê Anh Xin Lỗi Em, dùng cho mọi câu đọc từ thẻ).
- `narr` dạng `"Tên — vai trò"` tự hiện thành **thẻ tên** sát mép trái (`x` trên 60 thì sát mép phải, đặt cạnh đúng người): dùng cho lần đầu mỗi nhân vật xuất hiện.
- `"off": true` (tùy chọn) = người nói **không có trong khung**: đuôi bong bóng quay ra mép khung gần nó (`x` < 50 là mép trái), khỏi chỉ nhầm vào người đang đứng đó.
- `"ten": "An"` (tùy chọn, đi kèm `off`) = thẻ tên nhỏ trong bong bóng. Người nói không có trong khung mà thiếu thẻ này thì người đọc luôn hỏi "ai nói vậy?", nên cứ `off` là ghi `ten`.
- `"than": <x%>` (tùy chọn) = **thân** bong bóng nằm ở chỗ khác, đuôi vẫn chỉ vào `x`: dùng khi đặt ngay trên người nói thì che mặt. Đừng xa quá nửa bề ngang bong bóng.
- `"nhoe": true` = **chữ nhòe**: vẫn ghi lời thật vào `text`, web làm nhòe để thấy có người nói mà nhân vật chính không nghe được (Dấu Giày Dưới Đáy Biển chương 14). Đừng để bong bóng trống: người đọc tưởng web lỗi chữ.
- `x`, `y`: theo % khung. **`x` = vị trí ngang của người nói trong tranh** (đuôi bong bóng chỉ vào đó; web tự dịch thân bong bóng cho vừa khung). Viết trước khi vẽ thì chỉ là ước lượng: vẽ xong phải đối chiếu tranh và sửa lại. Bong bóng đặt ở dải trên (y ≈ 8–20) hoặc dải dưới (y ≈ 80–92); `narr` đặt y = 2 hoặc 98. Câu cùng hàng bị đè thì web tự tách (`src/scripts/bubbles.js`), nhưng vẫn nên đặt so le.
- `gap_after`: `short` cùng cảnh · `mid` đổi góc · `long` thời gian trôi / chuyển cảnh.
- `ne` (tùy chọn): `[trái, trên, rộng, cao]` theo %, vùng có chi tiết quan trọng mà dấu chìm không được đè lên.
- `image`: tên file ảnh của khung (`"05"` → `out/05.png`, web `05.webp`); khung reuse để `null`. Khung chèn thêm sau này lấy id + chữ cái (`ch01-p05a`, image `"05a"`), nên chèn khung không làm lệch ảnh cũ.
- `reuse`: `{ "from": "ch01-p05", "crop": [x, y, w, h] }` theo %, không vẽ ảnh mới. `from` được trỏ sang **chương trước** nhưng phải là khung có ảnh vẽ thật (không trỏ vào một khung reuse khác).
- Prompt vẽ được ghép tự động từ các trường này. **Không ai viết prompt vẽ tay.**

## Tả hình cho máy vẽ hiểu

Máy chỉ đọc chữ và vẽ một ảnh đứng yên. Mỗi dòng dưới đây là một kiểu hỏng đã gặp nhiều lần.

1. Một khung một động tác. "Đứng dậy rồi quay lại" là hai khung.
2. Không viết câu phủ định trong `action_en`: viết thứ có trong hình, đừng viết thứ không có.
3. Ai cũng phải ghi đứng LEFT hay RIGHT và quay mặt về đâu. Nơi có góc máy cố định (cổng xanh) thì nhìn từ trong ra mọi thứ lật ngược, cả đèn lẫn nắng.
4. Tối đa hai, ba bàn tay một khung. Cận tay thì ghi tay nào, tay áo màu gì.
5. Dấu riêng ở một bên người (miếng vá khuỷu trái, mực ở ngón cái tay phải) phải nhắc lại ở mọi khung nhìn thấy chỗ đó.
6. Có bong bóng nằm trên đầu thì ghi thêm "the head starts one quarter down from the top".
7. Màn hình điện thoại ghi "seen from her own eyes" kèm màu ốp máy.
8. Khung đáng nhớ nhất chương ghi "key visual" và nói rõ thứ nào sáng nhất trong tranh.

## Lời thoại

1. **Dễ hiểu trước, hay sau.** Mỗi bong bóng một ý, chủ ngữ rõ, không đảo ngữ. Đọc to mà vấp thì viết lại.
2. Tối đa khoảng 20 chữ một bong bóng, 3 bong bóng một khung.
3. **Không giải thích điều hình đã cho thấy.** Lời dẫn ngắn, để nối cảnh, đổi thời gian, giới thiệu tên, và giải thích luật lạ của thế giới ngay lần đầu nó xuất hiện (câu đủ chủ ngữ, không bắt người đọc làm toán giờ).
4. Mỗi nhân vật nói đúng `voice.json` của mình (xưng hô, độ dài câu, tật nói, từ cấm). Hai nhân vật không được nói cùng một giọng.
5. Thuật ngữ đúng `glossary.json`. Tên riêng lạ phải kèm nghĩa ở lần đầu ("Mộc Điểu, máy bay gỗ của Khoa").
6. Bước nhảy cảnh (đổi nơi, đổi giờ, thoát nạn) luôn có một câu dẫn nối. Lời dẫn luôn ở ngôi thứ ba (không dùng "lão nương", "ta" trong lời dẫn).
7. Không lặp một thông tin quá 2 lần trong cả truyện (lỗi hay gặp: nhân vật xin lỗi đi xin lỗi lại).
8. Thứ tự đọc: bong bóng nói trước nằm cao hơn / bên trái, câu đáp thấp hơn / bên phải.
9. Câu đáp phải khớp câu hỏi ngay trước nó ("Gửi cho ai?" → "Gửi lão Trấn…", không phải "Lão Trấn.").
10. Bốn chỗ người đọc lạ hay vấp (đọc thử 8 lượt, 24/12/2026):
    - Câu lửng mất chủ ngữ: "Đâu chắc tới tay cổ." → "Chắc gì tấm của cổ là từ tiệm mình."
    - Đồ vật đổi chỗ giữa hai khung mà không ai thấy: thêm lời dẫn ngắn ("Ổ khóa sập. Cái áo tuột móc.").
    - Tiếng trong điện thoại, tin nhắn đọc lên: lời dẫn báo trước, không thì tưởng người trong khung nói.
    - Câu hỏi "Rồi sao?" đặt lên khung cận mặt người kia: tưởng người trong khung nói. Để dành cho khung có mặt người hỏi.

## Ba lượt rà chữ (trước khi vẽ)

1. **Logic**: liệt kê lỗ hổng nhân quả, động cơ, thời gian, luật thế giới. Vá bằng thoại trước.
2. **Dễ hiểu**: chấm và viết lại câu khó.
3. **Đọc như người mới**: đọc từng khung như người chưa biết gì, ghi mọi chỗ khựng lại. Lượt này tìm ra nhiều lỗi nhất.
   Có tranh rồi thì đọc thử lần nữa bằng ảnh màn hình điện thoại: mục "ĐỌC THỬ" trong `5-cham-diem.md`.

Prompt cho cả ba lượt có trong `5-cham-diem.md`.

## Checklist chốt chương

- [ ] Xưng hô đúng voice sheet; không câu nào sai giọng thể loại
- [ ] Không bong bóng > 20 chữ, không khung > 3 bong bóng
- [ ] Không thoại giải thích lại hình; không lặp thông tin
- [ ] Thuật ngữ đúng glossary; nhân vật mới có thẻ tên
- [ ] Có móc cuối chương, có khung poster
- [ ] Chính tả, dấu tiếng Việt
- [ ] Đổi thuật ngữ nào thì đã đổi cả `src/data/<slug>.json`, `world.json`, `story/outline.md`, tên chương

## Ba lỗi hay làm người đọc bỏ truyện (rút từ Mười Ngày Cuối Làm Vợ Chàng, Ngày Mai Có Án)

- **Đừng mở chương bằng màn giới thiệu từng người.** Năm khung thẻ tên liền nhau là người đọc lướt. Mở bằng chuyện đã xảy ra (câu "Bức này là giả" ở khung hai), ai chen vào chuyện thì lúc đó mới gắn thẻ tên.
- **Nhân vật chính phải cãi lại được, tìm ra được một thứ trong mỗi cảnh.** Cảnh chỉ nghe kẻ kia nói rồi đi về là cảnh chán. Hết cảnh mà không có gì đổi thì bỏ cảnh.
- **Đồ vật là manh mối thì ghi vào lời dặn vẽ của mọi khung có nó**: áo khoác đang treo trên móc thì ghi "không mặc áo khoác", ai ngồi cạnh cửa sổ thì khung nào cũng ghi chỗ ngồi. Để máy tự nhớ là sai.
