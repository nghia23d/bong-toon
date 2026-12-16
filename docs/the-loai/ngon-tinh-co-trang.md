# Gói ngôn tình cổ trang (truyện tình cổ đại kiểu manhua Trung, bản dịch Việt)

Dành cho: tình cảm cổ trang (phủ quan, hậu viện, nha môn, cung đình), tên Hán Việt, có thể có bí ẩn, cú lật, đấu trí. 13+, không cảnh nóng. Đang dùng: Mười Ngày Hưu Thư (`muoi-ngay-huu-thu`).
Bản máy đọc của mục 4–6: `tools/ve-anh/goi/ngon-tinh-co-trang.mjs` (sửa ở đây thì sửa cả ở đó).

## 1. Giọng kể

- Giọng bản dịch ngôn tình cổ trang: trang nhã, có câu đáng nhớ, nhưng **dễ hiểu trước**: câu ngắn, từ thường, Hán Việt chỉ ở xưng hô, chức danh, tên riêng.
- Kịch tính bằng tình thế (luật lệ, gia quy, hạn chót) và im lặng, không bằng tính từ hay than khóc dài.
- Mỗi chương một nhịp hài nhẹ (thường do vai phụ: thằng bé sai vặt, mẹ chồng khó tính, nam chính vụng).
- Tình cảm lớn dần bằng hành động nhỏ (cầm đèn, để kẹo ở cửa sổ, đứng ngoài cửa cả đêm), lời thổ lộ để cuối.
- Sáo ngữ thể loại (hưu thư, mẹ chồng ác, biểu muội, giả chết, trọng sinh…) chỉ dùng khi bẻ ngược nó và có luật trong truyện giải thích.

## 2. Xưng hô

| Quan hệ | Xưng / gọi |
| --- | --- |
| Vợ chồng | chồng: ta – nàng; vợ: thiếp – chàng; gọi cả họ tên khi giận |
| Mẹ chồng – con dâu | ta – cô / "Khúc thị"; con – mẫu thân |
| Quan, người ngoài lịch sự | tại hạ – phu nhân / cô nương; "Thôi đại nhân", "Bùi đại nhân" |
| Bạn đồng liêu | ta – huynh / đệ ("Diễn đệ", "Thôi huynh") |
| Sư tỷ đệ, người thân nhỏ tuổi | tỷ – đệ, "sư tỷ" |
| Gia nhân với chủ | tiểu nhân / nô tỳ – đại nhân, thiếu phu nhân, lão phu nhân |

- Đổi xưng hô là mốc quan hệ (tại hạ → ta là lúc lộ mặt). Chỉ đổi đúng chương ghi trong `voice.json`.
- Đúng giọng: "Thiếp bồi tranh, không trộm tranh." · "Theo luật, mười ngày." Sai giọng: "Em không lấy mà anh!" · "Ok, tôi hiểu rồi."
- Lời dẫn ngôi thứ ba, không xưng "ta" trong lời dẫn.

## 3. Từ ngữ

- Được dùng: Hán Việt thông dụng của phim cổ trang (đại nhân, phu nhân, phủ, nha môn, hưu thư, ngự vật, thượng cung, giờ Ngọ, giờ Dậu).
- Không dùng: từ hiện đại (ly hôn, cảnh sát, điện thoại, OK, đồng hồ), tiếng lóng mạng, teencode, emoji, chửi tục.
- Thuật ngữ nghề (bồi tranh, bóc lớp, lụa viền) phải giải nghĩa bằng hình hoặc một câu ở lần đầu, ghi `glossary.json`.
- Từ cấm ghi ở `glossary.json → _cam`.

## 4–6. Nét vẽ

### Đặc điểm hình ảnh

1. **Lineart:** nét số mảnh, sạch, thon đầu thon đuôi; viền ngoài dày hơn một chút.
2. **Đổ bóng:** màu nền phẳng + bóng hai lớp mềm; ánh lụa nhẹ trên áo.
3. **Dáng người:** người lớn tỉ lệ thật; mỗi nhân vật một vóc riêng (cao gầy, thấp chắc, mảnh khom…).
4. **Khuôn mặt:** đẹp nhưng **khác nhau** (lấy từ `identity_keys`).
5. **Trang phục:** hán phục nhiều lớp, tay áo rộng, mỗi người một màu chủ đạo; tóc và trâm đúng thời.
6. **Nền:** kiến trúc gỗ, cửa giấy, mái ngói, đèn lồng, hoa lê; sạch, có chiều sâu mờ.
7. **Giấy tờ:** thư, hưu thư, tranh chỉ có nét bút mờ không đọc được; chữ là HTML trên web.

### 4. STYLE BLOCK (đầu mọi prompt)

```
Chinese historical romance manhua webtoon panel (guzhuang), full color, made for vertical scrolling. Clean fine digital lineart with smooth tapered strokes and slightly thicker outer contours. Soft cel shading: clean flat base colors, gentle two-tone shadows, soft gradient light on skin, hair and silk, subtle blush and glossy eye highlights. Graceful adult characters with realistic proportions, each with the distinct body type, face, hairstyle and signature colour from their description; refined but individual faces, detailed irises, small delicate nose, natural lips. Hair in flowing strand groups with glossy highlight bands; accurate period hairstyles and hairpins. Layered hanfu robes with wide sleeves, sashes and realistic silk and linen folds that move with the pose. Clean, simplified backgrounds of traditional Chinese wooden architecture: lattice paper windows, tiled roofs, lanterns, pear blossoms, ink-and-paper workshops, with soft depth of field. Harmonious muted jewel palette (vermilion, indigo, celadon, plum, ochre, gold) on warm ivory light. Paper, letters and scrolls show only abstract illegible brush marks. Polished but not photorealistic.
```

### 5. MOOD (mỗi khung chọn 1)

**[A] CĂNG**
```
Tense drama: cold moonlight blue and deep shadow with one warm lantern or candle accent, clean strong contrast, rim light on hair, hairpins and silk edges, still composed figures, dramatic low or high camera angle.
```

**[B] HÀI NHẸ**
```
Light comedy: bright clean pastel colors and a flat simple background with soft sparkles or speed lines. Light comedic deformation allowed: round eyes, flustered blush, puffed cheeks, sweat drops, small anger marks, but characters stay on-model and attractive, never chibi.
```

**[C] LÃNG MẠN**
```
Romance: warm golden lantern glow or soft spring backlight, drifting white pear blossom petals, gentle bokeh and bloom, blushing cheeks, tender eye contact, close intimate framing with shallow depth of field. Linework stays crisp.
```

**[D] CẢNH THIẾT LẬP**
```
Establishing view: wide shot of the location with clean accurate perspective, traditional Chinese courtyards, halls, streets or river, layered roofs and soft atmospheric haze, calm airy composition, characters small in the frame.
```

**[E] HỒI ỨC**
```
Memory: faded flashback look, desaturated warm sepia palette with soft rice-paper grain, light leaks, blurred dreamy edges and vignette, figures partly dissolving into light.
```

**Color script theo cảnh:** cùng một cảnh, mọi khung dùng chung 1 tông (`scene_tint`); mặc định lấy từ `world.json → places[].tint`.

### 6. AVOID BLOCK (cuối mọi prompt)

```
Avoid: modern clothing, modern objects or furniture, Japanese kimono or Korean hanbok details, Western fantasy armour, heavy murim action-manhwa look, gritty or horror tone, heavy solid black spot shadows, chibi or super-deformed bodies, childish proportions, same-face characters, thick sketchy outlines, oil-painting or watercolor rendering, photorealistic or 3D render look, plastic airbrushed skin, cluttered backgrounds, neon colors, stiff symmetrical standing pose, any readable text, letters, Chinese characters, numbers, readable seals or calligraphy, logos, speech bubbles, watermark or signature, nudity, gore.
```

### Bố cục và góc máy

1. Khoảng 50% cận mặt / cận tay / cận vật (giấy, ấn, que bóc giấy), 30% trung cảnh, 10% cảnh rộng, 10% poster.
2. Cảnh hai người: dùng khoảng cách, cửa giấy, rèm, cây cột để kể quan hệ.
3. Khung thư từ: cận tay cầm thư, nét chữ mờ, chừa trên và dưới cho lời dẫn đọc thư.
4. Khung im (không thoại) trước mỗi cú lật.

## 7. SFX và giới hạn nội dung

| Nhóm | SFX | Cách hiển thị |
|---|---|---|
| Giấy | soạt, xoẹt, sột soạt | Nhỏ, mảnh |
| Ấn, gậy, cửa | cộp, cạch, két | Vừa |
| Tim, căng thẳng | thịch | Vừa, đỏ |
| Vỡ, rạch | choang, xoẹt | To, nghiêng, chỉ ở cảnh căng |
| Hài | ực, hắt xì, ọc ọc | Sặc sỡ, nghiêng |

- Ôm, hôn được; không cảnh nóng.
- Án mạng, tra tấn chỉ nhắc hoặc vẽ xa (không máu, không vết thương rõ).
- Phản diện thua bằng chứng cứ và công đường, không bằng đánh đấm kéo dài.
