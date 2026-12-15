# Gói murim Hàn (võ hiệp / huyền huyễn, manhwa màu)

Dành cho: truyện cổ trang võ hiệp, huyền huyễn kiểu webtoon Hàn dịch sang tiếng Việt, 16+. Đang dùng: Gió Ngược.
Bản máy đọc của mục 4–6: `tools/ve-anh/goi/murim-han.mjs` (sửa ở đây thì sửa cả ở đó).

## 1. Giọng kể

- Cổ trang, gọn, có khí thế, dễ đọc. Cảnh hài được phép đời hơn.
- Nhân vật trưởng thành, ngầu; không viết hay vẽ kiểu thiếu nhi, dễ thương.
- Câu hỏi tu từ, mỉa mai kín, câu ngắn. Nội tâm và câu chốt ngắn, ngắt bằng "…".

## 2. Xưng hô

- Ngang hàng / đối địch: ta – ngươi. Lịch sự: tại hạ – các hạ. Kính: ta – ngài.
- Người già, cao thủ: lão phu. Người đứng đầu: bổn tọa. Bà già đanh đá: lão nương.
- Gọi: tiểu tử, nha đầu, cô nương, công tử, tiền bối / vãn bối, sư phụ / đồ nhi, sư huynh / sư muội.
- Đổi cách xưng hô = quan hệ đổi; chỉ đổi khi cốt truyện cần và ghi vào voice.json.
- Đúng giọng: "Vậy, tiếp theo ngươi tính sao?" · "Lão phu đã cảnh cáo rồi." Sai giọng: "Okê, giờ mình làm gì tiếp nhỉ?" · "Bạn đang dạy tôi à?"

## 3. Từ ngữ

- Hán Việt vừa đủ (nội công, chân khí, giang hồ, môn phái…), mỗi từ một nghĩa, ghi vào glossary.json. Không hai từ Hán Việt hiếm trong một câu.
- Trong thoại ưu tiên từ thuần dễ hiểu (Gió Ngược: "dòng gió" thay "phong mạch"). Từ cấm ghi ở `glossary.json → _cam`.
- Cảnh hài được chen "Hả?!", "Cái quái gì…", "Khoan đã!". Không teencode, không emoji.

## 4–6. Nét vẽ

### Đặc điểm hình ảnh

1. **Lineart:** nét số đen, sạch, thon đầu thon đuôi, nét viền ngoài dày, nét chi tiết bên trong mảnh.
2. **Đổ bóng:** màu nền phẳng + mảng bóng cạnh cứng.
   - Mảng đen đặc ở tóc, hốc mắt, dưới cằm, nếp áo sâu.
   - Chuyển màu mềm CHỈ dùng cho lớp ánh sáng màu phủ và độ bóng của tóc.
3. **Khuôn mặt:** góc cạnh, cằm thon, mắt hẹp dài, mí trên đậm, tròng mắt nhỏ, mũi tối giản (1 nét + 1 mảng bóng).
   - Nữ: kẻ mắt sắc, môi bóng có 1 điểm sáng.
   - Nam lớn tuổi hoặc thô ráp: nét gạch và vân da trên mặt, râu vẽ thành mảng đen.
4. **Tóc:** mảng lớn, ngọn nhọn sắc, chân tóc tối, highlight dạng dải.
5. **Trang phục:** phom đơn giản.
   - Hoa văn (gấm, hoa) là họa tiết IN PHẲNG lên vải, không thêu nổi.
   - Bỏ viền vàng và trang sức thừa. Mỗi nhân vật tối đa 1–2 món phụ kiện đặc trưng.
6. **Texture:** grain nhẹ toàn ảnh.
7. **Biểu cảm:** rõ, dám cường điệu. Cảnh hài được phép méo mặt, há miệng to, mắt liếc, giọt mồ hôi.
8. **Hiệu ứng vẽ trong ảnh:** sét vẽ tay, vệt sáng dọc, dải lụa bay, khói trong mờ dạng dải, tia lấp lánh, speed lines gắn với chuyển động, giọt mồ hôi, dấu giận.

### 4. STYLE BLOCK (đầu mọi prompt)

```
Korean murim webtoon panel, modern digital manhwa style. Clean bold black digital lineart with tapered strokes and thicker outer contours. Cel coloring: flat base tones with hard-edged shadow shapes and solid black spot shadows in hair, eye sockets, under the chin and in deep cloth folds; soft gradients only for colored light overlays and hair sheen. Sharp angular faces, narrow eyes with a heavy upper lash line and small irises, minimal nose drawn with one line and a shadow shape, glossy lips with one sharp highlight. Hair in large clumps with sharp pointed tips, dark roots and crisp highlight bands. Fabric patterns such as brocade and florals applied as flat printed textures, not embossed embroidery. Rugged or older male faces get hatching lines and skin texture. Subtle film grain over the whole image. Dramatic crop designed for vertical scrolling.
```

### 5. MOOD (mỗi khung chọn 1)

**[A] NGHIÊM / HÀNH ĐỘNG**
```
High-contrast cinematic lighting from one colored key light, cold blue or warm orange, with a thin rim light. Deep black shadows, limited palette of 2-3 hues. Background: vertical light streaks, hand-drawn lightning, swirling silk ribbons or a dark gradient.
```

**[B] HÀI**
```
Bright saturated flat colors with minimal shading. Exaggerated simplified expressions: huge open mouth, side-eye, smug half-lidded eyes, sweat drops, anger marks. Background: radial speed lines or focus lines in one bright color such as pink, red or purple.
```

**[C] ĐẸP / LÃNG MẠN / TƯƠI SÁNG**
```
Soft bright pastel palette, warm backlight, sparkles and small light dots, gentle blush. Lighter shadows but linework stays crisp. Wink, soft smile or confident gaze.
```

**[D] CẢNH THIẾT LẬP / NỘI THẤT**
```
Wide shot or top-down high-angle view of the location. Clean perspective background with a simplified cel-shaded 3D-model look: carved wooden lattice windows with repeating geometric patterns, heavy curtains, wooden floors, lanterns. Warm practical lighting from lanterns or candles. Characters smaller and simply rendered.
```

**[E] HỒI TƯỞNG**
```
Desaturated palette, heavy grain and noise texture, translucent ghostly figures layered behind the main character, starry or misty background.
```

**Color script theo cảnh:** cùng một cảnh, mọi khung dùng chung **1 tông chủ đạo phủ lên cả nhân vật lẫn nền** (ví dụ: phòng đỏ → mọi thứ ngả đỏ; đêm trăng → xanh lạnh; hoàng hôn → cam tím). Ghi tông này trong kịch bản (trường `scene_tint`) và chèn vào dòng Lighting của prompt.

### 6. AVOID BLOCK (cuối mọi prompt)

```
Avoid: painterly or semi-realistic rendering, soft airbrushed shading on skin, glossy plastic skin, glow haze over everything, gold trim and ornaments on every garment, embossed embroidery, evenly distributed detail, generic fantasy concept-art look, 3D render look on characters, stiff symmetrical standing pose, gray studio background, any text, letters, sound-effect lettering, speech bubbles, watermark or signature, gore, nudity.
```

### Bố cục và góc máy

1. **Tỉ lệ trong một chương:** khoảng 50% cận mặt, 30% trung cảnh, 10% cảnh rộng/thiết lập, 10% ảnh nhóm hoặc khung poster.
2. **Chồng lớp:** nhân vật tiền cảnh to, bị cắt ở mép khung (qua vai), nhân vật kia ở trung cảnh. Có thể thêm nhân vật nhỏ phía sau đang phản ứng.
3. **Ảnh nhóm / poster:** xếp chéo nhiều tầng, mỗi người một hướng sáng, nối với nhau bằng hiệu ứng (lụa, sét, khói).
4. **Góc máy:** luân phiên thấp, cao, nhìn từ trên xuống, qua vai, nghiêng. Không để quá 2 khung liền cùng một góc máy.
5. **Cắt khung mạnh:** đầu chạm mép trên, vai bị cắt, khuôn mặt chỉ thấy nửa khi cần tạo căng thẳng.
6. **Cảnh ngồi / hội thoại tĩnh:** hai nhân vật ở hai bên khung, khoảng trống phía trên để đặt bong bóng.

## 7. SFX và giới hạn nội dung

| Nhóm | SFX | Cách hiển thị |
|---|---|---|
| Va chạm, đánh mạnh | RẦM, ẦM, BỤP, HỰ | Rất to, đỏ hoặc đen viền trắng, nghiêng, có thể rung |
| Kiếm, chém | XOẸT, KENG, VÚT, PHẬP | To, nghiêng theo hướng chém |
| Gãy, vỡ | RẮC, CHOANG | Vừa, nét sắc |
| Nhỏ, tinh tế | tách, sột soạt, xào xạc, ực, hừ | Nhỏ, mảnh, màu nhạt |
| Năng lượng, khí | ù ù, rì rầm, uỳnh | Kéo dài, có hiệu ứng mờ |
| Hài | giật thót, phụt, toát mồ hôi | Sặc sỡ, nghiêng |

Mỗi SFX có 3 cỡ (S/M/L). Màu theo mood của khung.

- Đánh nhau, máu: được, nhưng vẽ cách điệu (vệt máu, vũng máu nhỏ). Không vẽ chi tiết vết thương ghê rợn.
- Nhân vật nữ quyến rũ: được ở mức trang phục và thần thái. Không khỏa thân, không cảnh tình dục.
- Không có nhân vật vị thành niên trong tình huống gợi cảm.
- Khung bị model từ chối vì nội dung: viết lại prompt nhẹ hơn, không tìm cách lách bộ lọc.
