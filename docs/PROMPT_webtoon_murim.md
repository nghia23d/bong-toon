# Hướng dẫn làm webtoon murim (bản sống)

> Gửi nguyên file này cho AI làm dự án (Claude Code / Codex).
> Đây là **hướng dẫn sống, không phải luật cứng**. Sau mỗi chương, AI tự rà lại: chỗ nào làm ra ảnh hoặc chữ chưa tốt thì sửa luôn file này và ghi vào mục "Nhật ký thay đổi" ở cuối. Phần nào ghi "tùy chọn" thì làm khi cần.

---

## PHẦN 0 — NHIỆM VỤ VÀ NGUYÊN TẮC CHUNG

**Nhiệm vụ:** Làm truyện tranh cuộn dọc theo chuẩn **webtoon võ hiệp Hàn Quốc (murim) hiện đại, dịch sang tiếng Việt**: tranh đẹp, nhân vật nhất quán, cốt truyện chặt chẽ, lời thoại tự nhiên, đọc mượt trên web.

**Vấn đề hiện tại cần sửa:** Ảnh đang ra kiểu "AI fantasy concept art":
- Render mượt như sơn dầu, da bóng, bóng đổ mềm.
- Chi tiết đều khắp khung, viền vàng thêu khắp người.
- Đứng thẳng toàn thân, nền xám studio.

Character sheet hiện tại cũng bị như vậy và đang kéo mọi khung sau theo.

**Nguyên tắc:**
1. ĐƯỢC dùng ảnh chụp truyện đã xuất bản làm ảnh mẫu NÉT VẼ (Nghĩa cho phép 15/12/2026). Ảnh lưu ở `tools/ve-anh/mau-net/` (chỉ trên máy, không đưa lên git), gửi kèm mỗi lượt vẽ cùng character sheet và ảnh chuẩn nét của dự án. Chỉ học nét, màu, cách đổ bóng và dựng mặt; KHÔNG chép nhân vật, trang phục, bố cục hay chữ của truyện đó. Không dùng làm dữ liệu huấn luyện model.
2. Không bắt chước một họa sĩ hay một bộ truyện cụ thể. Chỉ theo đặc điểm chung của thể loại.
3. AI KHÔNG BAO GIỜ vẽ chữ vào ảnh. Mọi chữ (thoại, lời dẫn, SFX) làm bằng code trên web.
4. Làm theo **THỨ TỰ LÀM** (Phần 22). Các điểm "DỪNG" là để chủ dự án duyệt; nếu chủ dự án đã cho phép tự quyết thì làm tiếp, nhưng vẫn gửi kết quả từng bước để xem.
5. Mọi việc về hình và chữ đều qua vòng **chấm điểm** (Phần 23) trước khi coi là xong.

---

## PHẦN 1 — STYLE BIBLE (đặc điểm hình ảnh bắt buộc)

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

---

## PHẦN 2 — STYLE BLOCK (chèn nguyên văn vào ĐẦU mọi prompt vẽ)

```
Korean murim webtoon panel, modern digital manhwa style. Clean bold black digital lineart with tapered strokes and thicker outer contours. Cel coloring: flat base tones with hard-edged shadow shapes and solid black spot shadows in hair, eye sockets, under the chin and in deep cloth folds; soft gradients only for colored light overlays and hair sheen. Sharp angular faces, narrow eyes with a heavy upper lash line and small irises, minimal nose drawn with one line and a shadow shape, glossy lips with one sharp highlight. Hair in large clumps with sharp pointed tips, dark roots and crisp highlight bands. Fabric patterns such as brocade and florals applied as flat printed textures, not embossed embroidery. Rugged or older male faces get hatching lines and skin texture. Subtle film grain over the whole image. Dramatic crop designed for vertical scrolling.
```

---

## PHẦN 3 — MOOD PRESET (chọn đúng 1 cho mỗi khung, chèn ngay sau STYLE BLOCK)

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

---

## PHẦN 4 — BỐ CỤC VÀ GÓC MÁY

1. **Tỉ lệ trong một chương:** khoảng 50% cận mặt, 30% trung cảnh, 10% cảnh rộng/thiết lập, 10% ảnh nhóm hoặc khung poster.
2. **Chồng lớp:** nhân vật tiền cảnh to, bị cắt ở mép khung (qua vai), nhân vật kia ở trung cảnh. Có thể thêm nhân vật nhỏ phía sau đang phản ứng.
3. **Ảnh nhóm / poster:** xếp chéo nhiều tầng, mỗi người một hướng sáng, nối với nhau bằng hiệu ứng (lụa, sét, khói).
4. **Góc máy:** luân phiên thấp, cao, nhìn từ trên xuống, qua vai, nghiêng. Không để quá 2 khung liền cùng một góc máy.
5. **Cắt khung mạnh:** đầu chạm mép trên, vai bị cắt, khuôn mặt chỉ thấy nửa khi cần tạo căng thẳng.
6. **Cảnh ngồi / hội thoại tĩnh:** hai nhân vật ở hai bên khung, khoảng trống phía trên để đặt bong bóng.

---

## PHẦN 5 — AVOID BLOCK (chèn nguyên văn vào CUỐI mọi prompt vẽ)

```
Avoid: painterly or semi-realistic rendering, soft airbrushed shading on skin, glossy plastic skin, glow haze over everything, gold trim and ornaments on every garment, embossed embroidery, evenly distributed detail, generic fantasy concept-art look, 3D render look on characters, stiff symmetrical standing pose, gray studio background, any text, letters, sound-effect lettering, speech bubbles, watermark or signature, gore, nudity.
```

---

## PHẦN 6 — TEMPLATE PROMPT MỖI KHUNG

```
[STYLE BLOCK]
[MOOD PRESET A/B/C/D/E]
Shot: {extreme close-up | close-up | medium | wide | top-down}, {camera angle}, {crop}.
Characters: {đặc điểm nhận dạng lấy từ bible tiếng Anh; ghi rõ ai ở tiền cảnh, ai ở trung cảnh}.
Expression and action: {...}.
Lighting: {màu, hướng nguồn sáng} + scene tint: {tông chủ đạo của cảnh}.
Background: {đơn giản, khớp mood}.
Technique effect (nếu có chiêu thức): {mô tả hình ảnh cố định từ world.json}.
[AVOID BLOCK]
```

**Ví dụ 1 — mood A**
```
[STYLE BLOCK] [MOOD A]
Shot: close-up, slight low angle, the top of her ponytail cut off by the frame edge.
Characters: young swordswoman, long black hair in a high ponytail tied with a red cord, sharp golden eyes, crimson robe with a black collar and a flat floral print, small white spirit fox on her shoulder.
Expression and action: cold glare straight at the viewer, jaw clenched, strands of hair whipping across her face.
Lighting: orange sunset key light from the left, deep violet shadows on the right half of her face, thin gold rim light. Scene tint: violet-orange dusk.
Background: dark violet gradient with vertical light streaks.
[AVOID BLOCK]
```

**Ví dụ 2 — mood B**
```
[STYLE BLOCK] [MOOD B]
Shot: medium two-shot, over-the-shoulder, the blacksmith huge in the foreground cropped at the right edge.
Characters: foreground: burly blacksmith, messy black hair with a headband, leather apron, brass mechanical right arm; mid-ground: the swordswoman in her crimson robe.
Expression and action: the blacksmith sweating heavily, mouth wide open in panic; the swordswoman smirking with half-lidded eyes, poking his chest with her sword sheath.
Lighting: flat bright light. Scene tint: none.
Background: hot pink radial speed lines.
[AVOID BLOCK]
```

**Ví dụ 3 — mood D**
```
[STYLE BLOCK] [MOOD D]
Shot: wide, eye level, both characters seated on a long low bench, empty space above for dialogue.
Characters: left: the swordswoman, relaxed, legs crossed, holding a long thin smoking pipe; right: a young man with shoulder-length black hair in a dark gray robe over a navy inner robe, sitting with elbows on knees.
Expression and action: she smirks while exhaling a thin translucent ribbon of smoke; he glances at her skeptically.
Lighting: warm lantern light from above. Scene tint: deep red over everything.
Background: carved red wooden lattice windows with repeating geometric patterns, heavy red curtains.
[AVOID BLOCK]
```

---

## PHẦN 7 — CHARACTER BIBLE VÀ CHARACTER SHEET (làm đầu tiên)

**7.1. Bible ngoại hình** (`characters/<id>/bible.json`), mỗi nhân vật có:
- `appearance_en`: 1 đoạn tiếng Anh cố định (tóc, mắt, vóc dáng, sẹo, trang phục chính, 1–2 phụ kiện đặc trưng). Script chèn NGUYÊN VĂN vào prompt, không ai sửa tay.
- `identity_keys`: 3–5 đặc điểm bắt buộc phải đúng ở mọi khung (dùng cho kiểm tra lệch).
- `versions`: các phiên bản trang phục theo arc + chương áp dụng (ví dụ `default` chương 1–12, `armor` từ chương 13).

**7.2. Vẽ lại TẤT CẢ character sheet** theo STYLE BLOCK, nền trắng phẳng, ánh sáng trung tính:
- Mặt trước, mặt nghiêng, góc 3/4.
- 6 biểu cảm cận mặt: bình thường, giận, cười, sốc, hài méo mặt, đỏ mặt.
- 1 toàn thân.

**7.3. Quy tắc:**
- Gửi kèm ảnh mẫu nét trong `tools/ve-anh/mau-net/` làm chuẩn nét vẽ.
- Giữ thiết kế cũ (kiểu tóc, màu sắc, món đồ đặc trưng). Trang phục giản lược, hoa văn chuyển thành họa tiết in phẳng.
- Sheet cũ chỉ dùng để tham khảo thiết kế, KHÔNG dùng làm ảnh mẫu nét vẽ.
- Mỗi lần vẽ khung chỉ gửi kèm sheet của nhân vật CÓ MẶT trong khung (tối đa 4). Nếu công cụ chỉ cho gửi ảnh theo cả lượt (như Codex CLI), gửi đủ sheet một lần ở đầu lượt.
- Ghi rõ giới tính và loài ngay đầu mô tả ("VY is a WOMAN", "LOC is a FOX, not a person"): model hay vẽ nhầm nhân vật nữ tóc dài thành nam, và vẽ linh thú thành người.
- Vẽ từng sheet một rồi lưu ngay; vẽ cả loạt cùng lúc dễ bị kẹt và lẫn sheet của nhau.

**→ DỪNG: gửi tôi duyệt toàn bộ sheet trước khi vẽ khung truyện.**

---

## PHẦN 8 — ẢNH CHUẨN NÉT VẼ (STYLE ANCHOR)

- Sau vòng test, chọn **1 khung đạt nhất cho MỖI mood (A–E)**, lưu vào `style/anchor-A.png` … `style/anchor-E.png`.
- Từ đó mỗi lần vẽ gửi kèm: sheet nhân vật trong khung + ảnh chuẩn của đúng mood khung đó.

---

## PHẦN 9 — MODEL, THIẾT LẬP VÀ TEST

- **GPT Image:** quality `high` (khung poster dùng `xhigh`), khổ dọc 1024x1536 trở lên.
  - Vẽ qua Codex CLI (công cụ `image_gen` có sẵn, trừ vào hạn mức gói ChatGPT, không cần API key): mỗi ảnh khoảng 1,5–3 phút; không chọn được model hay quality bằng cờ, chỉ dặn trong prompt. Prompt dài nên ghi STYLE/MOOD/AVOID một lần ở đầu và dặn Codex chép nguyên văn vào từng ảnh, đừng lặp lại mỗi khung (đỡ tốn token).
  - Muốn chọn đúng model `gpt-image-2` và quality thì phải gọi API bằng OPENAI_API_KEY (tốn tiền riêng).
- **Nano Banana 3:** 2K, tỉ lệ 3:4, 9:16 hoặc 1:4.
- **Test A/B — 8 khung trên CẢ HAI model:** 2 khung mood A, 2 khung B, 1 khung C, 1 khung D (nội thất), 1 khung E, 1 ảnh nhóm 3 người. Ghép thành bảng so sánh.

**→ DỪNG: gửi tôi bảng so sánh để chọn model. CHƯA chạy cả chương.**

- Vẽ hàng loạt: chạy Batch API (giảm 50%), chặn gửi trùng job, lưu log chi phí từng chương.

---

## PHẦN 10 — HẬU KỲ ẢNH (script Python, Pillow/OpenCV)

1. Grain đơn sắc 3–6%. Mood E: 10–15% và giảm bão hòa.
2. Mood A, D: curves tăng tương phản nhẹ, kéo vùng tối về gần đen. Mood B, C: chỉ tăng nhẹ độ bão hòa.
3. KHÔNG làm mịn, không denoise, không blur.
4. Ảnh gộp nhiều khung: cắt theo viền trắng giữa các khung.
5. Xuất WebP chất lượng 85, rộng 800px cho web. Luôn giữ bản gốc.

---

## PHẦN 11 — KIỂM TRA ẢNH (dính từ 2 lỗi trở lên thì vẽ lại hoặc sửa)

- [ ] Da bóng mượt kiểu airbrush
- [ ] Bóng đổ mềm, không có cạnh rõ
- [ ] Chi tiết đều khắp khung, không có điểm nhấn
- [ ] Nền xám studio hoặc kiểu concept art
- [ ] Viền vàng, hoa văn thêu nổi
- [ ] Sai mood (cảnh hài mà tối, cảnh nghiêm mà tươi) hoặc sai scene tint
- [ ] Có chữ hoặc watermark
- [ ] Sai `identity_keys` so với bible
- [ ] Tay hoặc ngón tay lỗi

Lỗi nhỏ (tay, phụ kiện, biểu cảm) → **sửa bằng chức năng edit**, không vẽ lại cả khung.

---

## PHẦN 12 — VĂN PHONG LỜI THOẠI

Giọng chuẩn: **truyện võ hiệp Hàn dịch sang tiếng Việt**. Cổ trang, gọn, có khí thế, dễ đọc. Cảnh hài được phép đời hơn.

1. **Xưng hô thể hiện vai vế:**
   - Ngang hàng hoặc đối địch: ta / ngươi. Lịch sự: tại hạ / các hạ. Kính trọng: ta / ngài.
   - Người già, cao thủ: lão phu. Người đứng đầu: bổn tọa. Bà già đanh đá: lão nương.
   - Gọi người khác: tiểu tử, nha đầu, cô nương, công tử, tiền bối / vãn bối, sư phụ / đồ nhi, sư huynh / sư đệ / sư tỷ / sư muội.
   - Đổi cách xưng hô = quan hệ thay đổi. Chỉ đổi khi cốt truyện cần, và phải ghi vào voice sheet.
2. **Từ Hán Việt vừa đủ:** nội công, chân khí, kiếm khí, đan điền, cảnh giới, môn phái, tông chủ, cốc chủ, tôn vương, giang hồ, chính phái, tà phái, ma giáo. Mỗi từ một nghĩa thống nhất, ghi vào `glossary.json`. Không nhồi từ hiếm.
3. **Kiểu câu đặc trưng:** câu hỏi tu từ, mỉa mai kín đáo, câu ngắn đầy khí thế.
   - Đúng giọng: "Vậy, tiếp theo ngươi tính sao?" / "Ngươi đang dạy đời ta đấy à?" / "Lão phu đã cảnh cáo rồi."
   - Sai giọng: "Okê, giờ mình làm gì tiếp nhỉ?" / "Bạn đang dạy tôi à?"
4. **Độ dài:** mỗi bong bóng tối đa khoảng 20 chữ, mỗi khung tối đa 3 bong bóng. Câu dài thì tách thành nhiều bóng liên tiếp.
5. **Không giải thích** những gì hình đã cho thấy. Lời dẫn ngắn, giọng kể trầm.
6. **Dễ hiểu trước, hay sau.** Người đọc lướt nhanh trên điện thoại: mỗi bong bóng một ý, chủ ngữ rõ, không đảo ngữ khó đọc, không dùng hai từ Hán Việt hiếm trong một câu. Đọc to lên mà vấp thì viết lại.
7. **Nội tâm hoặc câu "chốt" kịch tính:** ngắn, ngắt quãng bằng "…", đặt trong bóng viền gai đen.
8. **Dấu câu:** "?!" khi vừa hỏi vừa sốc, "…" khi ngập ngừng. Không dùng emoji.
9. **Cảnh hài:** được chen từ hiện đại nhẹ ("Hả?!", "Cái quái gì…", "Khoan đã!"). Không dùng teencode hay tiếng lóng mạng.

---

## PHẦN 13 — VOICE SHEET TỪNG NHÂN VẬT (`characters/<id>/voice.json`)

Mỗi nhân vật có:
- Bảng xưng hô với từng nhân vật khác.
- Độ dài câu quen dùng (cụt / vừa / dài dòng).
- 1–2 câu cửa miệng và 1 tật nói (ví dụ "Hừ." trước khi đáp, hay gọi người khác bằng biệt danh).
- Từ KHÔNG bao giờ dùng.
- 3 câu thoại mẫu: lúc bình thường, lúc giận, lúc bị trêu.

Viết thoại phải đối chiếu voice sheet. **Hai nhân vật không được nói cùng một giọng.**

---

## PHẦN 14 — WORLD BIBLE (`world.json`)

- **Cảnh giới tu luyện:** tên, thứ tự, dấu hiệu hình ảnh (màu khí, cường độ hào quang).
- **Môn phái:** tên, màu trang phục chủ đạo, biểu tượng, tính cách chung của đệ tử.
- **Địa danh:** mô tả hình ảnh cố định (để mood D vẽ nhất quán), kèm scene tint mặc định.
- **Chiêu thức:** tên Hán Việt (thường 4 chữ) + MÀU và HÌNH hiệu ứng cố định. Ví dụ: `"Huyết Long Trảm": "crimson slash arc curling into a dragon shape, black sparks"`. Mỗi lần chiêu xuất hiện, chèn đúng mô tả này vào dòng Technique effect của prompt.
- **Vũ khí, vật phẩm quan trọng:** mô tả tiếng Anh cố định, giống cách làm bible nhân vật.

---

## PHẦN 15 — CẤU TRÚC TRUYỆN VÀ NHỊP KỂ CUỘN DỌC

**Cấu trúc:**
1. Dàn ý cả bộ → dàn ý từng arc → beat sheet từng chương → kịch bản khung.
2. **Độ dài chương:**
   - Bản thử (pilot) được phép ngắn, 10–18 khung, để chạy trọn quy trình.
   - **Bản thật: 25–40 khung mỗi chương** (đọc khoảng 4–6 phút), gần với webtoon Hàn thương mại (40–70 khung).
   - Không cần vẽ ảnh mới cho mọi khung. Dùng `reuse` (cắt cận một vùng từ ảnh đã có) cho khung phản ứng, cận mắt, cận tay, khung im lặng. Mục tiêu: khoảng 60–70% số khung là ảnh mới.
   - Khi kéo dài một chương đã có: chèn khung vào giữa, giữ ảnh cũ. Ưu tiên chèn nhịp phản ứng, nhịp im lặng trước cao trào, đánh nhau nhiều nhịp hơn, và một nhịp hài.
3. Mở chương bằng một khung mạnh, hoặc nối thẳng vào cliffhanger chương trước.
4. Kết chương bằng cliffhanger hoặc một câu thoại "móc".

**Nhịp:**
1. Khoảng 40% số khung KHÔNG có thoại. Hình kể chuyện.
2. Trước khoảnh khắc lớn: 1–2 khung im lặng + khoảng trắng dài để tạo căng thẳng.
3. Reveal: khung trước cắt mặt nhân vật ở mép dưới, cuộn xuống mới thấy toàn bộ.
4. Mỗi chương có ít nhất 1 khung poster và 1 nhịp hài để giảm căng (trừ chương bi kịch).
5. Hội thoại dài: luân phiên cận A → cận B → khung hai người → khung phản ứng của người thứ ba.
6. Khoảng trắng giữa các khung (`gap_after`): ngắn = cùng cảnh liền mạch; vừa = đổi góc; dài = thời gian trôi hoặc chuyển cảnh.

---

## PHẦN 16 — ĐỊNH DẠNG KỊCH BẢN (`chapters/chXX/script.json`)

Mỗi khung là một object:

```json
{
  "id": "ch01-p05",
  "mood": "A",
  "scene_tint": "deep red",
  "shot": "close-up, low angle, ponytail cut off at the top edge",
  "group_with": null,
  "cast": [
    { "id": "swordswoman", "version": "default", "position": "foreground", "expression": "cold glare" }
  ],
  "action_en": "strands of hair whipping across her face as she grips her sword",
  "background_en": "dark violet gradient with vertical light streaks",
  "technique": null,
  "dialogue": [
    { "who": "swordswoman", "type": "say", "text": "Vậy, tiếp theo ngươi tính sao?", "x": 55, "y": 8 }
  ],
  "sfx": [
    { "text": "XOẸT", "size": "L", "x": 10, "y": 60, "rotate": -12 }
  ],
  "inset_portrait": null,
  "gap_after": "short",
  "image": null
}
```

- `group_with`: id các khung thoại vẽ chung một ảnh (gộp tối đa 3 khung) rồi cắt ra; `null` nếu vẽ riêng.
- `type` của thoại: `say` | `shout` | `yell` | `inner` | `narr`.
- `x`, `y`: vị trí bong bóng theo % khung.
- `image`: đường dẫn ảnh đã chọn; `null` thì web hiện khung tạm.
- `reuse`: `{ "from": "ch01-p05", "crop": [x, y, w, h] }` (tính theo %): khung này không vẽ ảnh mới mà phóng to một vùng của ảnh khung khác. `null` nếu vẽ riêng.
- Prompt vẽ được script tự ghép từ các trường trên theo template Phần 6. Không ai viết prompt tay.

---

## PHẦN 17 — CHỮ VÀ BONG BÓNG TRÊN WEB (LETTERING)

1. **Font thoại:** font viết tay đủ dấu tiếng Việt (thử Patrick Hand, Pangolin, Itim; kiểm tra kỹ các dấu như ặ, ữ, ỗ, ỷ).
   - IN HOA bằng CSS (kịch bản vẫn viết chữ thường), căn giữa.
   - Line-height khoảng 1.25, cỡ 15–17px trên điện thoại.
2. **Ngắt dòng có chủ ý** để bong bóng tròn đều (khoảng 3–5 chữ một dòng).
3. **Loại bong bóng:**
   - `say`: oval trắng, viền đen mảnh, đuôi nhọn chỉ về người nói.
   - `shout`: viền răng cưa hoặc gai.
   - `yell`: hình chữ nhật méo, viền run.
   - `inner`: tròn, viền gai đen dày lan ra ngoài (nội tâm hoặc câu chốt kịch tính).
   - `narr`: hộp chữ nhật, nền nhạt.
   - `inset_portrait`: khung tròn nhỏ chèn chân dung, dính vào bong bóng, cắt từ ảnh có sẵn.
4. Bong bóng được phép đè lên viền khung và tràn ra khoảng trắng. **Không che mặt nhân vật.**
5. **Hiệu ứng làm bằng CSS (tùy chọn):** focus lines, rung khung, zoom vào một phần ảnh, để tái dùng một ảnh cho 2–3 nhịp cuộn.

---

## PHẦN 18 — TỪ ĐIỂN SFX TIẾNG VIỆT (làm bằng code)

| Nhóm | SFX | Cách hiển thị |
|---|---|---|
| Va chạm, đánh mạnh | RẦM, ẦM, BỤP, HỰ | Rất to, đỏ hoặc đen viền trắng, nghiêng, có thể rung |
| Kiếm, chém | XOẸT, KENG, VÚT, PHẬP | To, nghiêng theo hướng chém |
| Gãy, vỡ | RẮC, CHOANG | Vừa, nét sắc |
| Nhỏ, tinh tế | tách, sột soạt, xào xạc, ực, hừ | Nhỏ, mảnh, màu nhạt |
| Năng lượng, khí | ù ù, rì rầm, uỳnh | Kéo dài, có hiệu ứng mờ |
| Hài | giật thót, phụt, toát mồ hôi | Sặc sỡ, nghiêng |

Mỗi SFX có 3 cỡ (S/M/L). Màu theo mood của khung.

---

## PHẦN 19 — GIỚI HẠN NỘI DUNG (16+)

- Đánh nhau, máu: được, nhưng vẽ cách điệu (vệt máu, vũng máu nhỏ). Không vẽ chi tiết vết thương ghê rợn.
- Nhân vật nữ quyến rũ: được ở mức trang phục và thần thái. Không khỏa thân, không cảnh tình dục.
- Không có nhân vật vị thành niên trong tình huống gợi cảm.
- Khung bị model từ chối vì nội dung: viết lại prompt nhẹ hơn, không tìm cách lách bộ lọc.

---

## PHẦN 20 — KIỂM TRA THOẠI (trước khi chốt mỗi chương)

- [ ] Xưng hô đúng bảng trong voice sheet
- [ ] Có câu sai giọng (hiện đại quá, teencode)
- [ ] Bong bóng dài quá 20 chữ hoặc khung quá 3 bong bóng
- [ ] Thoại giải thích lại điều hình đã cho thấy
- [ ] Từ Hán Việt dùng sai nghĩa so với glossary
- [ ] Hai nhân vật nói cùng một giọng
- [ ] Chương thiếu cliffhanger hoặc thiếu khung poster
- [ ] Chính tả, dấu tiếng Việt
- [ ] Câu đọc một lần là hiểu (không phải đọc lại)

**Kiểm tra logic cốt truyện (trước khi vẽ mỗi arc):** cho một AI khác đọc `story/outline.md`, `world.json` và kịch bản, liệt kê mọi lỗ hổng nhân quả, động cơ, thời gian, luật thế giới, chỗ nhân vật hành động tiện cho tác giả. Vá bằng thoại trước; chỉ sửa cảnh nếu chưa vẽ. Ghi luật mới vào `world.json → rules` để chương sau không phạm.

---

## PHẦN 21 — CẤU TRÚC THƯ MỤC

```
characters/<id>/bible.json      # ngoại hình (EN), identity_keys, versions
characters/<id>/voice.json      # voice sheet
characters/<id>/<version>.png   # character sheet theo từng phiên bản
style/anchor-A.png ... anchor-E.png
world.json
glossary.json
story/outline.md                # dàn ý bộ, arc, beat sheet
chapters/chXX/script.json
chapters/chXX/out/              # ảnh batch trả về (giữ hết các bản)
chapters/chXX/picked/           # ảnh đã chọn, đã cắt, đã hậu kỳ
logs/cost.csv                   # chi phí từng chương
```

---

## PHẦN 22 — THỨ TỰ LÀM

1. Viết `world.json`, `glossary.json`, `bible.json` + `voice.json` cho từng nhân vật, dàn ý 10 chương.
   **→ DỪNG, gửi duyệt.**
2. Vẽ lại toàn bộ character sheet (Phần 7).
   **→ DỪNG, gửi duyệt.**
3. Vẽ 8 khung test trên cả hai model (Phần 9).
   **→ DỪNG, gửi bảng so sánh.** Chỉnh STYLE BLOCK hoặc MOOD nếu cần, rồi chọn ảnh chuẩn (Phần 8).
4. Viết kịch bản chương 1 (Phần 15–16), tự kiểm tra thoại (Phần 20).
5. Vẽ chương 1 bằng batch, hậu kỳ, kiểm tra ảnh (Phần 10–11), đưa lên web với bong bóng và SFX (Phần 17–18).
   **→ DỪNG, gửi link chương 1 + chi phí thực tế + số lần vẽ trung bình mỗi khung.**
6. Chạy chương 2–10 bằng batch mỗi đêm. Mỗi chương xong thì cập nhật `logs/cost.csv`.

---

## PHẦN 23 — CHẤM ĐIỂM VÀ VÒNG SỬA

- Sau mỗi việc lớn (bản mẫu nhân vật, mỗi chương, giao diện web, kịch bản), cho một AI khác (Codex) chấm theo rubric 6–8 tiêu chí do nó tự đặt, điểm /10, kèm danh sách lỗi cụ thể và cách sửa.
- Mục tiêu 9/10. Sửa theo danh sách rồi chấm lại; dừng khi đạt 9 hoặc sau 3 vòng mà không lên thêm (khi đó ghi rõ còn thiếu gì).
- Chấm trên ảnh chụp thật: tranh (cận mặt, toàn thân, góc nghiêng), trang web ở 360px, 390px và 1440px, sáng và tối.

---

## NHẬT KÝ THAY ĐỔI

- **15/12/2026:** cho phép dùng ảnh chụp truyện đã xuất bản làm mẫu nét (Phần 0). Thêm độ dài chương bản thật 25–40 khung và cơ chế `reuse` (Phần 15, 16). Ghi kinh nghiệm vẽ qua Codex CLI (Phần 7, 9). Thêm quy tắc văn phong dễ hiểu (Phần 12), bước rà logic (Phần 20), vòng chấm điểm (Phần 23). Đổi file thành hướng dẫn sống, AI được tự cập nhật.
