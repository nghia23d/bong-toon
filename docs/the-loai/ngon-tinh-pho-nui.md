# Gói ngôn tình phố núi (tình cảm hiện đại Việt, mùa lạnh)

Dành cho: tình cảm hiện đại, người Việt, phố núi mùa lạnh, ấm và trong. Đời thường, có cái để hồi hộp và một cú lật. 16+, không cảnh nóng. Nhân vật đều từ 18 tuổi. Đang dành cho: Thuê Anh Xin Lỗi Em (`thue-anh-xin-loi-em`).
Bản máy đọc của mục 4 đến 6: `tools/ve-anh/goi/ngon-tinh-pho-nui.mjs` (sửa ở đây thì sửa cả ở đó).
Vẽ bằng Codex (`docs/quy-trinh/3-ve-anh.md` phần A). **STYLE chưa vẽ thử:** vẽ tờ mẫu nhân vật và 8 khung thử, đạt rồi mới vẽ cả chương.

## 1. Giọng kể

- Ấm, tỉnh. Câu ngắn, từ thường ngày. Không văn hoa, không sáo.
- Hài đến từ tính người (tật, sĩ diện, nói hớ), không đến từ câu đùa chế. Mỗi chương ít nhất một nhịp hài.
- Tình cảm lớn lên bằng việc nhỏ: ly sữa đậu nành nóng, củ khoai nướng, cái khuỷu áo được vá, hỏi trước khi chạm. Không tỏ tình sớm.
- Chuyện đau kể bình thản. Người ta nói sang chuyện khác khi chuyện thật khó nói.
- Thời tiết và ánh đèn nói hộ tâm trạng. Trước câu lớn để một hai khung im.

## 2. Xưng hô

| Quan hệ | Xưng / gọi |
| --- | --- |
| Mới quen, khách và người làm | tôi / cô, tôi / anh |
| Đã thân hơn | vẫn "tôi", gọi tên khi người kia cho phép |
| Thương nhau, đã nói ra | anh / em |
| Người yêu cũ | anh / em theo thói quen của người nói; người kia giữ khoảng cách được |
| Con với ba má | con / ba, má |
| Vợ chồng lớn tuổi đang giận | tôi / ông, tôi / bà |
| Người trẻ với người lớn ngoài phố | con, dạ / bác, cô, chú |

- Đổi xưng hô là đổi quan hệ. Chỉ đổi đúng chương đã ghi trong dàn ý và `voice.json`. Giận thì có thể quay về cách gọi cũ.
- Đúng giọng: "Chữ 'hả' thì đúng." · "Cổng đâu có khóa."
- Sai giọng: "Bổn cô nương không tha cho ngươi." (cổ trang) · "Bé yêu đừng dỗi anh nữa nha." (sến, giọng mạng)

### Luật thoại

1. Mỗi bong bóng một ý, tối đa khoảng 20 chữ. Mỗi khung tối đa 3 bong bóng, 2 người nói.
2. Mỗi chương nhiều nhất **ba câu được khéo**. Còn lại nói như người thật: vấp, ngắt, đổi ý giữa chừng.
3. Người ít lời thì giữ ít lời, kể cả lúc giải thích. Một tiếng "Ờ" đúng chỗ hơn một đoạn.
4. Mỗi người một tật nói, ghi trong `voice.json`. Che tên vẫn đoán được ai nói.
5. Không nói lại điều hình đã cho thấy. Không để nhân vật tự giảng cảm xúc hay chủ đề.
6. Ngập ngừng viết bằng "…". Không dùng gạch ngang dài.
7. Lời xin lỗi, lời thương nói một lần cho đáng. Lặp nhiều là mất giá.

## 3. Từ ngữ

- Tiếng Việt đời thường, giọng Nam nhẹ: ba, má, vô, bữa, nghen, nha, hả. Rải vừa đủ, không phiên âm nặng.
- Không Hán Việt cổ (ngươi, ta, tại hạ). Không tên kiểu dịch từ ngôn tình Trung.
- Từ ngoại chỉ dùng từ đã quen (cà phê, sim, app). Từ nghề phải hiểu được ngay, khó thì ghi `glossary.json`.
- Không teencode, không emoji, không chửi tục.
- Từ cấm: tổng tài, bạch nguyệt quang, "cô gái à", "anh nuôi em". Từ cấm riêng của truyện ghi ở `glossary.json → _cam`.

## 4. STYLE BLOCK

Chèn đầu mọi prompt vẽ.

```
Original contemporary hill-town romance webtoon, full color 2D illustration for phone reading. Delicate tapered lineart in warm dark brown, slightly firmer outer contour, very light lines on nose and lips. Clean cel shading in two soft tones, warm peach bounce light in skin shadows, gentle rosy blush. Expressive eyes: defined upper lash line, layered iris, one clear catchlight, visible upper eyelid. Hair in large flowing locks with fine loose strands and one soft sheen band. Attractive adults, natural elegant proportions, about seven and a half heads tall, each with a clearly different face shape, eyes, nose, hair and build. Stylish clothes with believable folds. Simplified backgrounds, clear cool air, soft depth of field, warm directional light, matte finish.
```

## 5. MOOD A tới E

Mỗi khung chọn một. Giờ và thời tiết ghi ở `scene_tint`, không nằm trong mood.

**[A] Căng, buồn**
```
Quiet tension: cool blue-grey light with one small warm light source, soft rim light on hair and shoulders, still posture, eyes partly shaded but catchlight kept, generous negative space.
```

**[B] Hài nhẹ**
```
Bright airy light in soft pastels, simple background. Light comic reaction: wider eyes, pink ears and cheeks, one small sweat drop, lively asymmetric pose. Faces stay on-model and pretty, never chibi.
```

**[C] Rung động**
```
Golden sun or lamp backlight, glowing hair edges, soft bokeh, blush on cheeks and ears, close framing, shallow depth of field, small space between the two, crisp eyes.
```

**[D] Đời thường, mở cảnh**
```
Clear soft daylight or cosy practical lamps, believable lived-in location with a few telling objects, calm composition, natural relaxed body language, accurate perspective.
```

**[E] Hồi ức**
```
Gentle memory: faded warm cream and lilac palette, soft light leaks, lighter lineart, blurred vignette edges, faces remain clear.
```

## 6. AVOID BLOCK

Chèn cuối mọi prompt vẽ.

```
Avoid: photorealism, 3D render, glossy plastic or airbrushed skin, wet-looking highlights all over the face, grey or muddy skin, identical faces, childlike adults, chibi bodies, oversized eyes, needle-sharp chins, huge necks or shoulders, permanent frown, thick uniform outlines, harsh black shadows, stray lines, scratches or X marks on faces, extra or fused fingers, stiff symmetrical standing, cluttered or neon backgrounds, any text, letters, logos, speech bubbles, watermark, nudity, gore.
```

## 7. SFX và giới hạn nội dung

Mỗi khung nhiều nhất một SFX. Khung tình cảm thường để im.

| Nhóm | SFX | Cách hiển thị |
| --- | --- | --- |
| Cổng, khóa, đồ vật | TÁCH, CẠCH, KÉT, RẮC, SỘT SOẠT | Nhỏ, mảnh; TÁCH của ổ khóa được to hơn |
| Điện thoại | TING, RÈ RÈ | Nhỏ, gọn |
| Tiếng đàn, chuông | TINH, TƯNG, BOONG | Nhỏ, thoáng, màu ấm |
| Mưa, gió, xe | LỘP ĐỘP, ÙÙ, BÍP | Nhẹ, không che mặt |
| Tim | THỊCH | Vừa, hồng đỏ |

- Ôm, hôn được. Không cảnh nóng, không hở hang. Áo ướt mưa vẫn kín, không dính lộ người. Không cảnh tắm, thay đồ.
- Nhân vật đều là người lớn. Trẻ con chỉ có trong hồi ức gia đình (mood E), không dính gì tới chuyện tình cảm.
- Không máu me, không bạo lực. Đốt thư, đốt giấy trong lò được.
- Không tên họa sĩ, tác phẩm, thương hiệu có thật trong prompt và trong truyện.
- Không vẽ chữ. Tin nhắn, thư, lịch: chữ là HTML trên web; trong tranh chỉ có vệt mờ.

## Phụ lục A. Mười luật thiết kế nhân vật đẹp (dùng cùng mục 4)

Người phải đẹp, mỗi người một vẻ, nhìn là thích.

1. **Mắt trước hết.** Mí trên rõ, viền mi đậm, tròng hai tông, một điểm sáng cùng phía với đèn. Mắt nữ tròn hơn, mi dài hơn. Mắt nam hẹp và dài hơn, mi mảnh.
2. **Mũi, môi vẽ ít.** Một nét sống mũi nhẹ, bóng nhỏ dưới đầu mũi. Môi có màu, không viền đen.
3. **Mỗi người khác ở ít nhất bốn thứ:** dáng mặt, dáng mắt, chân mày, mũi, miệng, kiểu tóc. Đổi màu tóc thôi chưa tính.
4. **Che màu vẫn nhận ra.** Bóng đầu tóc và dáng người của hai nhân vật chính không được trùng nhau.
5. **Mỗi người một dấu duyên, dễ vẽ lại:** nốt ruồi, má lúm một bên, răng khểnh, một lọn tóc. Không dùng sẹo mảnh, tàn nhang dày, tật nhăn mũi (dễ thành vết xước).
6. **Tỉ lệ người lớn, vừa phải.** Khoảng 7,5 đầu. Nam vai rộng hơn hông, cằm có góc, cổ vừa. Nữ đường hàm mềm, cổ thanh. Không kéo chân quá. Người lớn tuổi có nét tuổi nhẹ, vẫn ưa nhìn.
7. **Tóc là nửa vẻ đẹp.** Ba đến năm mảng lớn, vài sợi bay, một dải bóng. Có ngôi rõ, lệch trái hay phải. Tóc không che mắt.
8. **Nét mặt mặc định dễ mến,** kể cả người lạnh lùng: mày thả lỏng, mắt nhìn có ý. Cau mày chỉ ghi ở khung cần. Cảm xúc nhỏ: mắt liếc, môi mím nhẹ, tai đỏ, ngón tay siết.
9. **Một màu chủ, đồ có gu.** Mỗi người một màu cộng hai màu trung tính, một món nhận diện. Đồ vừa người, lớp áo mùa lạnh, không logo, ít hoạ tiết để khung nào cũng vẽ giống.
10. **Ánh sáng và máy quay làm người đẹp.** Đèn chính chếch trước, viền sáng nhẹ sau tóc, bóng da ấm. Cận mặt dùng góc 3/4, máy ngang mắt hoặc hơi cao. Nhìn từ dưới lên chỉ khi cần uy. Cảnh hai người cho thấy khoảng cách giữa họ.

Bố cục một chương: khoảng 50% cận mặt, cận tay, cận vật; 30% trung cảnh; 10% cảnh rộng; 10% poster. Không quá 2 khung liền cùng góc máy.

## Phụ lục B. Mẫu câu tiếng Anh

Chỉ đưa thứ cố định vào `appearance_en`. Biểu cảm ghi ở khung. Câu đầu nói rõ giới tính và tuổi.

**Mặt**
```
NAME is a [WOMAN/MAN], Vietnamese, [age], [height and build], [warm skin tone]. [Face shape] face, [jaw/chin], [eye shape and tilt] [colour] eyes, [brow shape], [nose], [mouth], [one charm mark + the character's own side, e.g. "a tiny mole under her LEFT eye"].
```

**Tóc**
```
[colour] [length] hair, parted on the [LEFT/RIGHT], [texture: straight / loose waves / soft curls], [fringe type], [how tied or tucked], one recognisable feature: [..]. Eyes stay unobstructed.
```

**Quần áo**
```
Wears a [fit] [main colour] [garment + fabric] with [neckline/sleeve detail], [bottom], [shoes], and one signature item: [item, which side]. No logos, no busy patterns.
```

**Ví dụ ba người khác hẳn nhau** (chỉ để thấy độ khác cần có, không phải nhân vật của truyện nào):
```
MAI is a WOMAN, 24, petite and soft-built, warm light skin. Heart-shaped face with full cheeks, large round dark brown eyes, softly curved brows, small button nose, full upper lip, one dimple in her LEFT cheek. Shoulder-length black hair in loose waves, parted on the RIGHT, airy see-through fringe. Wears a butter-yellow knit cardigan over a white tee, straight blue jeans, white canvas shoes, a tortoiseshell hair claw.
```
```
KHANG is a MAN, 27, tall and lean with relaxed broad shoulders, warm tan skin. Long oval face with a defined square chin, narrow gently downturned amber-brown eyes, straight thick brows, straight high-bridged nose, wide mouth, a tiny mole under his RIGHT eye. Short dark brown hair with a soft side part and lifted front. Wears an olive overshirt with rolled sleeves over a cream tee, dark trousers, brown leather shoes, a plain steel watch on his LEFT wrist.
```
```
VY is a WOMAN, 26, tall and athletic, golden tan skin. Angular face with high cheekbones, long upswept black-brown eyes, sharp arched brows, slim straight nose, thin wide lips, a mole above her lip on the LEFT. Sleek chin-length bob, deep LEFT side part, tucked behind one ear. Wears a fitted terracotta blazer, black top, wide cream trousers, small gold hoop earrings.
```

## Phụ lục C. Giữ giống nhau qua hàng trăm khung

Nhất quán là số một.

1. Vẽ tờ mẫu từng người, chấm đẹp rồi mới vẽ khung. Chữ trong `bible.json` phải khớp ảnh.
2. `identity_keys` 3 đến 5 ý: mặt (dáng mặt và mắt), tóc, dấu duyên, món đồ. Ghi rõ bên trái hay phải.
3. Vẽ thử hai nhân vật chính đứng cạnh nhau và một khung cận mặt mỗi người. Giống mặt nhau thì sửa ngay.
4. Sau chương 1 chọn `style/anchor-<mood>.png` từ khung đẹp nhất.
5. Mỗi bộ đồ ghi vào `versions`. Bộ dùng từ 10 khung trở lên có tờ riêng.
6. Đồ vật và nơi chốn lặp lại có mẫu riêng (`props/`, `places/`). Khung chữ ký lặp mỗi chương thì giữ đúng một góc máy.
7. Mỗi lệnh vẽ tối đa 5 ảnh mẫu. Thêm vào `world.json → draw_rules_en`: `Do not redesign any character; match the sheet's face shape, eye shape and hair parting exactly.` Luật hình riêng của truyện cũng ghi ở đó.
8. Không thêm "8K, masterpiece, flawless skin": dễ ra da nhựa.
