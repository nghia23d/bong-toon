# Gói trinh thám ga đêm (phá án hiện đại Việt)

Dành cho: phá án suy luận, mỗi vụ là một câu đố chơi đẹp với người đọc, có một bí ẩn dài chạy phía sau. 16+, không máu me. Đang dùng: Ngày Mai Có Án (`ngay-mai-co-an`).
Bản máy đọc của mục 4 đến 6: `tools/ve-anh/goi/trinh-tham-ga-dem.mjs` (sửa ở đây thì sửa cả ở đó).
Vẽ bằng Codex. Nét chốt ngày 28/12/2026 sau khi so ba kiểu: `truyen/ngay-mai-co-an/style/anchor-A.png`.

## 1. Giọng kể

- Tỉnh, gọn, hơi dí dỏm. Câu ngắn. Thấy gì nói nấy, để người đọc tự rợn.
- **Chơi đẹp:** mọi manh mối dùng để kết luận phải *hiện trong tranh hoặc trong thoại* trước khi thám tử nói ra. Không có chuyện "tôi đã lén kiểm tra từ trước" mà người đọc không thấy.
- Suy luận nói theo thứ tự: kết luận trước (một câu), rồi vật chứng (cho thấy trong khung), rồi vì sao. Một khung một bước.
- Mỗi chương một nhịp cười nhỏ, đặt trước đoạn căng nhất.
- Hết phần gieo manh mối thì có một thẻ mời người đọc đoán.

## 2. Xưng hô

| Quan hệ | Xưng / gọi |
| --- | --- |
| Người trẻ với nhau, mới quen | tôi / anh, tôi / cô |
| Với công an, nhân viên | tôi / trung úy, tôi / cậu |
| Người trẻ với người lớn tuổi | con / ông, bác, dì |
| Hung thủ lúc bị lật mặt | giữ nguyên cách xưng hô, chỉ đổi giọng |

## 3. Từ ngữ

- Tiếng Việt đời thường, giọng Nam nhẹ. Từ nghề công an dùng tối thiểu: hiện trường, vật chứng, nghi can. Khó hơn thì đổi ra tiếng thường.
- Không nói "khám nghiệm tử thi", "chứng cứ ngoại phạm" (dùng "lúc đó tôi ở chỗ khác").
- Không teencode, không chửi tục, không tiếng lóng mạng.

## 4. STYLE BLOCK

```
Original contemporary mystery webtoon, full color 2D Japanese-anime illustration for phone reading. Crisp confident dark ink lines with tapered ends, slightly bolder outer contour, very few lines on noses and lips. Clean two-tone cel shading with large smooth shapes of deep ink-teal shadow, soft gradients only in the background, very little texture. Beautiful large luminous anime eyes, clearly open: defined dark upper lash line, big layered iris in the character's own colour, two clear catchlights. Hair in large flowing locks with a few fine loose strands and one soft sheen band. Attractive adults, natural elegant proportions, about seven and a half heads tall, each with a clearly different face shape, eyes, hair and build. Limited palette: ink teal, warm brass lamp light, ivory, and one accent colour per person. Simplified cinematic backgrounds with a few telling objects, correct perspective, calm empty space.
```

## 5. MOOD A tới E

**[A] Hồi hộp**
```
Suspense: cool ink-teal night, one warm brass light source from the side, soft rim light on hair and shoulders, long clean shadows, still posture, faces clearly readable with bright catchlights, generous negative space.
```

**[B] Hài nhẹ**
```
Light comedy: bright even warm light, simple pale background, wider eyes, one small sweat drop, lively asymmetric pose. Faces stay on-model and attractive, never chibi.
```

**[C] Suy luận**
```
Deduction: the background falls into flat ink teal, one clean beam of warm light on the face and the object, strong diagonal composition, eyes wide awake and shining, the object drawn large and exact.
```

**[D] Đời thường, mở cảnh**
```
Everyday: soft grey-white daylight after rain or cosy practical lamps, believable lived-in location, calm composition, relaxed natural body language, accurate perspective.
```

**[E] Hồi ức**
```
Memory: faded warm ivory and rose palette, lighter lineart, soft light bloom, blurred edges, faces remain clear, only the red object keeps its full colour.
```

## 6. AVOID BLOCK

```
Avoid: photorealism, 3D render, glossy plastic or airbrushed skin, heavy texture, film grain, hatching all over, grey or muddy skin, blown-out highlights, identical faces, childlike adults, chibi bodies, needle-sharp chins, huge necks or shoulders, bulging muscles, permanent frown, thick uniform outlines, stray lines, scratches or marks on faces, extra or fused fingers, stiff symmetrical standing, cluttered or neon backgrounds, any text, letters, numbers, logos, speech bubbles, watermark, nudity, blood, gore, famous existing characters.
```

## 7. SFX và giới hạn nội dung

- Mỗi khung nhiều nhất một SFX: TÁCH, CẠCH, RẦM, TÍCH, LỘP ĐỘP, RẦM RẬP, TU, PHỤT. Khung suy luận để im.
- Người chết: chỉ thấy bàn tay, chiếc dép, tấm vải phủ, hoặc vạch phấn. Không máu, không vết thương, không cận mặt người chết.
- Không dạy cách làm hại người: không nêu tên thuốc, liều lượng, cách cắt dây hay pha chế.
- Không vẽ chữ, số. Đồng hồ cần đúng giờ thì vẽ mặt trống, ghép kim bằng `tools/ve-anh/ghep-kim.py`.
- Không giống nhân vật, đồ nghề, vụ án của bộ truyện có thật nào.

## Bố cục

Khoảng 40% cận mặt, cận vật; 35% trung cảnh; 15% cảnh rộng; 10% poster. Khung vật chứng: vật chiếm ít nhất một phần ba tranh, nền gần như trống. Trước và sau khi có gì đổi (đồ bị dời, thang bị khiêng) thì hai khung cùng một góc máy.
