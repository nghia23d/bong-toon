# Gói cung đình Việt (sơn mài)

Dành cho: cổ trang Việt, cung đình / triều đấu, bối cảnh phỏng theo Huế thế kỷ 19 (triều vua hư cấu), có thú, mưu kế, cú lật. Nguồn gốc Việt, 13+. Đang dùng: Hổ Phải Thua (`ho-phai-thua`).
Bản máy đọc của mục 4–6: `tools/ve-anh/goi/cung-dinh-viet.mjs` (sửa ở đây thì sửa cả ở đó).
Khác ba gói cũ: không nét mực Hàn của `murim-han`, không lụa pastel Trung của `ngon-tinh-co-trang`, không đô thị của `ngon-tinh-hien-dai`. Chữ ký là **bảng màu sơn mài** (đen son, đỏ son, vàng lá, trắng vỏ trứng) trên **nét webtoon sạch**.

## 1. Giọng kể

- Giọng cổ trang Việt đọc được ngay: câu ngắn, từ thuần là chính; Hán Việt chỉ ở xưng hô cung đình (trẫm, khanh, thần, nô tì, lão phu), chức danh, tên lệ.
- Kịch tính bằng luật lệ, hạn chót và im lặng; quyền lực nói nhỏ, không gào.
- Thú không nói, nhưng hình của thú kể chuyện: độ gầy, móng, xích là "thanh máu" thấy được.
- Mỗi chương một nhịp hài nhẹ (thường từ quản tượng, con voi, ông quan già ăn hạt sen).
- Giọng Huế điểm xuyết ở vai bình dân (tui, rứa, răng, chi, mô, ni), tối đa một từ địa phương một bong bóng để vẫn dễ đọc.

## 2. Xưng hô

| Quan hệ | Xưng / gọi |
| --- | --- |
| Vua với người dưới | trẫm – ngươi; với quan đầu triều: trẫm – Phụ chính |
| Người dưới với vua | nô tì / thần – Hoàng thượng; mở lời "Bẩm" |
| Quan già với người dưới | lão phu – ngươi |
| Người dưới với quan | nô tì – đại nhân / ngài |
| Thái giám với người hầu | ta – ngươi |
| Bình dân ngang hàng (Huế) | tui / tôi – anh / cô |
| Với thú | mi (Huế, thân), "em" khi cưng |

- Đúng giọng: "Bẩm, nó gầy sẵn rồi." · "Đi chậm thì về được." Sai giọng: "Thưa bệ hạ, thần thiếp…" (phi tần, sai truyện) · "Ok, để tôi lo." (hiện đại).
- Đổi xưng hô là mốc quan hệ; chỉ đổi đúng chương ghi trong `voice.json`.
- Lời dẫn ngôi thứ ba, không xưng "ta" trong lời dẫn.

## 3. Từ ngữ

- Được dùng: Hán Việt thông dụng của phim cổ trang Việt (Hoàng thượng, trẫm, Phụ chính, mật lệnh, lệnh bài, thái giám, Khâm Thiên giám, giờ Thìn, canh hai).
- Không dùng: từ hiện đại (cảnh sát, đồng hồ, OK), tiếng lóng mạng, chửi tục, sáo ngữ cung đấu Trung (bổn cung, thần thiếp, nương nương, hoàng hậu tranh sủng).
- Từ cấm ghi ở `glossary.json → _cam`.

## 4–6. Nét vẽ

### Đặc điểm hình ảnh

1. **Lineart:** nét webtoon số sạch, thon đầu thon đuôi, viền ngoài dày hơn, ít nét trong.
2. **Đổ bóng:** màu phẳng + bóng hai lớp gọn, không phun mờ. Bóng loáng nhẹ như mặt sơn mài trên mảng lớn.
3. **Bảng màu sơn mài:** đen son và đỏ son làm nền, vàng lá cho điểm sáng, trắng vỏ trứng, đất son; tím Huế cho cảnh triều.
4. **Vân rạn vỏ trứng:** CHỈ ở nền (tường, trời, mảng trang trí) và viền khung hồi ức; không bao giờ trên mặt, da, thú, áo. **Không hạt nhiễu** (chủ dự án ghét ảnh gai).
5. **Trang phục Nguyễn:** áo ngũ thân cổ đứng cài bên phải, tay hẹp, dài qua gối; quần ống rộng; khăn vấn cho cả nam lẫn nữ; quan mặc áo màu trơn có bổ tử thêu trước ngực. Cấm áo giao lĩnh tay rộng kiểu Trung, hanbok, kimono.
6. **Kiến trúc Huế:** mái thấp cong nhẹ, ngói men vàng chỉ ở nhà vua, đầu đao hình mây rồng cong vừa (không vểnh nhọn kiểu chùa Trung), cột sơn đỏ vẽ vàng, nhà rường, hồ sen, cau, tường thành gạch, sông rộng lặng.
7. **Thú:** giải phẫu thật, luôn là khối màu mạnh nhất khung. Không vẽ cảnh hành hạ, không máu trên thú.
8. **Giấy tờ:** mật lệnh, án văn chỉ có nét mờ không đọc được; chữ là HTML trên web.

### 4. STYLE BLOCK (đầu mọi prompt)

```
Vietnamese historical court drama webtoon panel (Nguyen-era-inspired, 19th century Hue), full color, made for vertical scrolling. Clean confident digital lineart in Korean webtoon style: smooth tapered strokes, slightly thicker outer contours, few interior lines. Flat cel shading with crisp two-tone shadows, no soft airbrush. Limited palette inspired by Vietnamese lacquer painting (son mai): deep lacquer black and cinnabar red as the base, warm gold-leaf highlights, eggshell ivory, earthy ochre, with royal Hue purple for court scenes. The lacquer feel comes from the colours and from large smooth flat areas with a soft glossy sheen; a fine eggshell-crackle mosaic texture may appear only in background walls, skies or flat decorative areas, never on faces, skin, animals or clothing. Characters are Vietnamese, with realistic proportions and individual faces, each with the body type, face, hairstyle and signature colour from their description. Accurate Vietnamese Nguyen-era clothing: ao ngu than (knee-length five-panel tunic with a small stand-up collar closing on the right side, narrow sleeves) over wide trousers, khan van wrapped turbans for men and women, officials in plain coloured tunics with a square embroidered badge on the chest. Hue architecture: low curved roofs of clay or glazed tiles (yellow glaze only on royal buildings), ridge ends with gently curving stylised cloud and dragon tips (never sharply upswept), red-lacquered wooden columns with gold patterns, nha ruong wooden houses, lotus ponds, areca palms, thick citadel brick walls, a wide calm river. Animals are drawn with realistic anatomy; the tiger and the elephant are always the strongest, most saturated colour masses in the panel. Simple uncluttered backgrounds with soft depth of field. Paper shows only abstract illegible marks. Polished, graphic and clean, not photorealistic.
```

### 5. MOOD (mỗi khung chọn 1)

**[A] CĂNG**
```
Tense court drama: lacquer-black night or deep shade with one warm lamp or gold accent, cinnabar red highlights, strong clean contrast, rim light on turbans and fur, still composed figures, dramatic low or high camera angle.
```

**[B] HÀI NHẸ**
```
Light comedy: bright clean ivory and ochre background, flat and simple, small speed lines or sweat drops; light comedic expressions (round eyes, puffed cheeks) but characters stay on-model and never chibi; animals stay realistic.
```

**[C] ẤM**
```
Warm tender moment: soft golden dusk or lamp glow, small gold-leaf sparkle accents, gentle eggshell ivory light, close framing, calm faces; linework stays crisp.
```

**[D] CẢNH THIẾT LẬP**
```
Establishing view: wide shot with clean accurate perspective of a Hue-style citadel, river, animal yards or arena, layered curved roofs and soft morning haze, calm airy composition, characters small in the frame.
```

**[E] HỒI ỨC**
```
Memory: faded flashback in muted gold-leaf and sepia tones over lacquer black, soft vignette with a fine eggshell-crackle border only at the frame edges, figures simplified and partly dissolving into gold.
```

**Color script theo cảnh:** cùng một cảnh, mọi khung dùng chung 1 tông (`scene_tint`); mặc định lấy từ `world.json → places[].tint`.

### 6. AVOID BLOCK (cuối mọi prompt)

```
Avoid: Chinese hanfu cross-collar robes with huge wide sleeves, Chinese hair buns with hairpins or crowns, Chinese pagoda roofs with sharply upswept eaves, Korean hanbok, gat hats or Joseon palaces, Japanese kimono, samurai or torii gates, Thai or Khmer pointed crowns and temples, Western fantasy armour, modern clothing or objects, film grain, noise, gritty or dirty texture, crackle texture on faces, skin, animals or clothes, heavy solid black spot shadows, oil-painting, watercolor or 3D render look, photorealism, plastic airbrushed skin, same-face characters, chibi bodies, cartoon animals, neon colors, cluttered backgrounds, gore, visible wounds or blood on animals, animal cruelty shown in detail, nudity, any readable text, letters, Chinese characters, numbers, readable seals, logos, speech bubbles, watermark or signature.
```

### Bố cục và góc máy

1. Khoảng 50% cận mặt / cận tay / cận vật (dao, móng, xích, bàn tay ngửa), 30% trung cảnh, 10% cảnh rộng, 10% poster.
2. Cảnh đông người (khán đài, triều): tối đa 1–2 khung một chương, góc thấp, đám đông mờ, nhân vật chính rõ.
3. Thú lớn và người: đặt thú chiếm nửa khung để thấy tương quan kích thước.
4. Khung im (không thoại) trước mỗi cú lật.

## 7. SFX và giới hạn nội dung

| Nhóm | SFX | Cách hiển thị |
|---|---|---|
| Hổ | gừ, GRÀO | Gừ nhỏ; gầm to, nghiêng |
| Voi | RẦM, khịt, PHỤT (phun nước) | Vừa – to |
| Sắt, then cửa | cạch, kẹt, xoảng | Vừa |
| Trống, pháo | TÙNG, ĐÙNG | To, đỏ |
| Hài | ực, phì, khịt | Nhỏ, nghiêng |

- 13+: chém, đánh chỉ nhắc hoặc vẽ xa; không máu me. Vết thương người chỉ là vệt đỏ mảnh, không mô tả.
- Thú bị bỏ đói, cắt móng: gợi bằng độ gầy và móng, không vẽ cảnh làm đau.
- Triều đại hư cấu, không dùng tên vua hay niên hiệu thật.
