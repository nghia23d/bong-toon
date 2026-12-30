# Gói ngôn tình hiện đại (truyện tình đô thị kiểu manhua Trung, bản dịch Việt)

Dành cho: tình cảm đô thị hiện đại, phong vị ngôn tình Trung Quốc (tên Hán Việt, thành phố lớn, tập đoàn, gia tộc), có thể có bí ẩn, cú lật. 16+, không cảnh nóng. Đang dùng: Tin Nhắn Lúc 23 Giờ 11 (`huong-cuoi`, từ 30/12/2026 dùng tên Việt).
Bản máy đọc của mục 4–6: `tools/ve-anh/goi/ngon-tinh-hien-dai.mjs` (sửa ở đây thì sửa cả ở đó).

## 1. Giọng kể

- Giọng bản dịch ngôn tình: thanh lịch, hơi kịch, có câu đáng nhớ, nhưng **dễ hiểu trước**: câu ngắn, từ thường ngày, không văn hoa chồng chất.
- Ngầu khi cần (đối đầu, lật bài) bằng câu ngắn và im lặng, không bằng tính từ.
- Mỗi chương một nhịp hài nhẹ (thường là nhân vật phụ hoặc phản ứng ngượng). Hài nhưng không phá không khí.
- Tình cảm lớn dần bằng hành động nhỏ (cầm ô, gọi đúng món, nhớ một thói quen), không bằng lời tỏ tình sớm.
- Sáo ngữ thể loại (tổng tài, hợp đồng, mất trí nhớ, bạch nguyệt quang…) chỉ dùng khi bẻ ngược nó.

## 2. Xưng hô

| Quan hệ | Xưng / gọi |
| --- | --- |
| Người yêu, vợ chồng sắp cưới | anh – em; gọi thân bằng tên ("Quỳnh à") |
| Mới quen, đối đầu, công việc | tôi – cô / tôi – anh; trang trọng: "chủ tịch Bách", "cô Quỳnh" |
| Chị em thân, đồng nghiệp nhỏ tuổi | chị – em |
| Bác sĩ, nhân viên với khách | tôi – cô / anh; "Cô Quỳnh", "chủ tịch" |
| Bạn rất thân cùng tuổi | tao – mày (chỉ khi cả hai thân, không dùng với người lớn hơn) |

- Đổi xưng hô = quan hệ đổi (tôi → anh/em là mốc tình cảm). Chỉ đổi đúng chương đã ghi trong `voice.json`.
- Đúng giọng: "Tôi tới để dặn cô đừng ký bán tiệm." · "Em không cần anh hiểu. Em cần anh tránh ra." Sai giọng: "Ủa chị ơi ký hông?" · "Ta không cho phép ngươi đi."

## 3. Từ ngữ

- Tên người, tên công ty là tên Việt có hình ảnh (Dạ Quỳnh, Hoàng Bách, Hương Xưa); thoại dùng từ hiện đại thường ngày. Không Hán Việt cổ (ngươi, ta, tại hạ).
- Từ ngoại thông dụng được dùng vừa phải (cà phê, email, camera). Thuật ngữ nghề phải dịch dễ hiểu và ghi `glossary.json`.
- Tiếng lóng nhẹ chỉ cho nhân vật trẻ ("trời ơi", "xỉu", "thôi xong"); không teencode, không emoji, không chửi tục.
- Từ cấm ghi ở `glossary.json → _cam` (ví dụ "tổng tài": nghe sáo, dùng "chủ tịch").

## 4–6. Nét vẽ

### Đặc điểm hình ảnh

1. **Lineart:** nét số mảnh, sạch, thon đầu thon đuôi; viền ngoài dày hơn một chút.
2. **Đổ bóng:** màu nền phẳng + bóng hai lớp mềm; chuyển màu nhẹ trên da và tóc; má hồng nhẹ.
3. **Dáng người:** người lớn cao, chân dài, tỉ lệ khoảng 8 đầu; mỗi nhân vật một vóc dáng riêng (không ai giống ai).
4. **Khuôn mặt:** đẹp nhưng **khác nhau** (lấy từ `identity_keys`); mắt có chi tiết, mũi nhỏ, môi tự nhiên.
5. **Trang phục:** thời trang hiện đại, nếp vải thật, mỗi người một màu chủ đạo.
6. **Nền:** thành phố, kính, nội thất tối giản, chiều sâu mờ; sạch, không rối.
7. **Biểu cảm:** tinh tế ở cảnh tình cảm; cảnh hài được méo mặt nhẹ (mắt tròn, đỏ mặt, giọt mồ hôi) nhưng vẫn đúng mặt nhân vật, không chibi.
8. **Màn hình điện thoại:** chỉ vẽ ô chat mờ, không có chữ đọc được (tin nhắn hiện bằng HTML trên web).

### 4. STYLE BLOCK (đầu mọi prompt)

```
Modern Chinese manhua urban romance webtoon panel, full color, made for vertical scrolling. Clean fine digital lineart with smooth tapered strokes and slightly thicker outer contours. Soft cel shading: clean flat base colors with gentle two-tone shadows, soft gradient light on skin and hair, subtle blush and glossy eye highlights. Tall elegant adult characters with long legs and realistic proportions, each with a distinct body type, face and hairstyle taken from their description; refined but individual faces, detailed irises, small delicate nose, natural lips. Hair drawn in soft flowing strand groups with glossy highlight bands. Fashionable contemporary clothing with realistic fabric folds and clean silhouettes. Clean simplified modern backgrounds with soft depth of field. Soft cinematic lighting, polished but not photorealistic.
```

### 5. MOOD (mỗi khung chọn 1)

**[A] CĂNG / NGẦU**
```
Cool cinematic lighting in blue-teal and steel grey with one warm accent light, clean strong contrast, rim light on hair and shoulders, glass reflections or blurred city lights behind. Characters composed and still, dramatic low or high camera angle.
```

**[B] HÀI NHẸ**
```
Bright clean pastel colors and a flat simple background with soft sparkles. Light comedic deformation allowed: wide round eyes, flustered blush, puffed cheeks, sweat drops, small anger marks, but characters stay on-model and attractive, never chibi.
```

**[C] LÃNG MẠN**
```
Warm golden or rose backlight, soft bokeh and floating light particles, gentle bloom on highlights, blushing cheeks, tender eye contact, close intimate framing with shallow depth of field. Linework stays crisp.
```

**[D] CẢNH THIẾT LẬP / NỘI THẤT**
```
Wide establishing view of the location with clean accurate perspective: modern city architecture or a minimal elegant interior. Soft natural or practical lighting, calm airy composition, characters small in the frame.
```

**[E] HỒI ỨC**
```
Faded memory look: desaturated sepia-lilac palette, soft light leaks, blurred dreamy edges and vignette, figures partly dissolving into light.
```

**Color script theo cảnh:** cùng một cảnh, mọi khung dùng chung 1 tông chủ đạo (trường `scene_tint`); mặc định lấy từ `world.json → places[].tint`.

### 6. AVOID BLOCK (cuối mọi prompt)

```
Avoid: gritty or horror tone, heavy solid black spot shadows, historical or murim costumes, fantasy elements, Korean action-manhwa look, chibi or super-deformed bodies, childish proportions, same-face characters, thick sketchy outlines, painterly or watercolor rendering, photorealistic or 3D render look, plastic airbrushed skin, cluttered backgrounds, neon overload, stiff symmetrical standing pose, any text, letters, numbers, logos, readable phone screens, speech bubbles, watermark or signature, nudity, gore.
```

### Bố cục và góc máy

1. Tỉ lệ trong một chương: khoảng 50% cận mặt / cận tay / cận vật, 30% trung cảnh, 10% cảnh rộng, 10% poster.
2. Cảnh hai người: dùng khoảng cách trong khung để kể quan hệ (xa, qua vai, rồi sát dần).
3. Khung điện thoại: cận tay cầm máy, màn hình sáng, phần trên và dưới khung để trống cho bong bóng tin nhắn.
4. Không quá 2 khung liền cùng góc máy; khung im (không thoại) trước mỗi cú lật.

## 7. SFX và giới hạn nội dung

| Nhóm | SFX | Cách hiển thị |
|---|---|---|
| Điện thoại | ting, rè rè | Nhỏ, gọn, màu trắng hoặc xanh |
| Tim, căng thẳng | thịch, thịch thịch | Vừa, màu hồng đỏ |
| Cửa, đồ vật | cạch, tách, sột soạt | Nhỏ, mảnh |
| Vỡ, ngã | choang, rầm | To, nghiêng, chỉ ở cảnh căng |
| Hài | giật mình, hắt xì | Sặc sỡ, nghiêng |

- Hôn được, ôm được; không cảnh nóng, không khỏa thân.
- Tai nạn, thuốc ngủ, lừa đảo: được nhắc và vẽ nhẹ (không máu, không vết thương rõ).
- Không bạo lực kéo dài; phản diện thua bằng bằng chứng và pháp luật, không bằng đánh đấm.
