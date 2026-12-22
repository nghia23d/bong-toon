# 3. Vẽ ảnh

Đọc khi: vẽ bản mẫu nhân vật, vẽ khung, sửa nét vẽ. STYLE / MOOD / AVOID của thể loại nằm ở `docs/the-loai/<gói>.md` (bản máy đọc: `tools/ve-anh/khoi.mjs`).

## Công cụ

- **Codex CLI**: `/Applications/ChatGPT.app/Contents/Resources/codex-cli/bin/codex exec -s workspace-write --skip-git-repo-check -C <thư mục> -i <ảnh>... - < prompt`. Vẽ bằng công cụ `image_gen` có sẵn, trừ vào hạn mức gói ChatGPT, không cần API key. Mất 1,5–3 phút mỗi ảnh. Không chọn được model hay chất lượng bằng cờ, chỉ dặn được trong prompt.
- Rẻ và nhanh hơn khi có khóa API trả phí: Gemini Batch (Nano Banana), khoảng 2 USD một chương, chạy qua đêm. Chưa dùng.
- Sau mỗi đợt vẽ: xóa `~/.codex/sessions` và thư mục `generated_images` của Codex để đỡ đầy ổ.

## Script (`tools/ve-anh/`)

| File | Việc | Chạy |
| --- | --- | --- |
| `khoi.mjs` | Chọn truyện (`TRUYEN=<slug>`), nạp gói thể loại `goi/<goi>.mjs` (STYLE, MOOD, AVOID, ROLE, MAU), đọc `world.json`, `characters/*/bible.json`. | (được import) |
| `ve-sheet.mjs` | In prompt vẽ bản mẫu cho nhân vật chưa có `default.png` | `node tools/ve-anh/ve-sheet.mjs \| codex exec ... -` |
| `tao-prompt.mjs` | Ghép prompt một chương từ `script.json` (bỏ qua khung đã có ảnh hoặc là `reuse`) | `node tools/ve-anh/tao-prompt.mjs 3` |
| `ve.sh` | Gửi prompt + ảnh kèm cho Codex, lặp tối đa 4 lượt tới khi đủ khung, ghi `logs/cost.csv` | `bash tools/ve-anh/ve.sh 3` |
| `ve-het.sh` | (cũ, tuần tự) Vẽ nhiều chương liền, nén sau mỗi chương. Nên dùng `ve-con-thieu.sh` | `bash tools/ve-anh/ve-het.sh 1 10` |
| `ve-con-thieu.sh` | Vẽ mọi ảnh còn thiếu của mọi truyện, **song song nhiều luồng** (khoá theo chương), rồi nén, cuối lượt tự dọn đồ Codex; hết credit/hạn mức thì dừng. `CHI="a b"` chỉ vẽ các truyện đó (truyện chưa có bản mẫu nhân vật thì loại ra). Cách vẽ nhanh nhất. | `CHI=huong-cuoi bash tools/ve-anh/ve-con-thieu.sh 5` |
| `tach-doi.mjs` | Chế độ **vẽ đôi** `DOI=1`: mỗi lần gọi vẽ 2 khung cạnh nhau (1536×1024), tốn credit bằng nửa; ve.sh tự cắt thành 2 file (khổ ~3:4, thấp hơn khung thường ~11%, đủ chi tiết và bối cảnh). Dùng khi credit eo hẹp. | `DOI=1 bash tools/ve-anh/ve-con-thieu.sh 5` |
| `nen-anh.mjs` | Hậu kỳ + khung reuse có crop được cắt riêng từ PNG gốc thành `<id>.webp` (nét hơn, dấu chìm đúng cỡ) + **dấu chìm** (logo + "Nghĩa Toon" rộng ~28% khung, độ đục 33%, vị trí ngẫu nhiên cố định theo tên ảnh) + WebP 800px vào `public/truyen/<slug>/XX/NN.webp`, ghi `src/data/anh.json`. Ảnh PNG gốc không có dấu. | `node tools/ve-anh/nen-anh.mjs [--lai]` |

Vẽ lại một khung: đổi trường `image` sang tên mới (vd `18` → `18b`, ảnh cũ để nguyên), sửa mô tả, rồi chạy `CHI=<slug> bash tools/ve-anh/ve-con-thieu.sh` (tự vẽ và nén).

## Vẽ trên máy (miễn phí, không cần Codex)

- `TRUYEN=<slug> bash tools/ve-anh/ve-may.sh <chương>`: vẽ mọi khung còn thiếu bằng FLUX.2 klein 4B ngay trên Mac M4 16 GB, 60–100 giây/khung 832×1248, ~4–5 GB RAM. Tờ mẫu tự thu còn 640px trước khi gửi: thời gian vẽ tăng theo cỡ ảnh mẫu, thu nhỏ thì nhanh gần gấp đôi mà vẫn đúng mặt. Lần đầu tự tải vào `.may-ve/` (~5 GB, không lên git); xong truyện thì xoá.
- `RA=<thư mục>` để vẽ thử ra chỗ khác, `HAT=<số>` đổi hạt giống khi vẽ lại.
- Chỉ dùng cho **truyện mới có nét riêng** (Nghĩa chốt 22/12). Truyện cũ giữ nét Codex.
- Model nhỏ: chỉ đọc ~512 token, nên `tao-prompt.mjs` (`MAY=1`) gửi prompt ngắn: hành động, `identity_keys`, 2 câu đầu của STYLE. Mỗi khung một hành động, tối đa 2 người có bản mẫu (người khác tả thẳng trong `action_en`). Bản trang phục khác `default` thì prompt lấy mô tả trong `versions` thay cho `identity_keys`.
- Ảnh gốc của truyện vẽ bằng máy không đưa lên git (`.gitignore`): vẽ lại được miễn phí, chỉ giữ bản nén trong `public/`. Xong truyện thì xoá `out/` và `.may-ve/`.

## Giữ nhân vật nhất quán

1. Ngoại hình viết **một lần** trong `characters/<id>/bible.json`: `appearance_en` (câu đầu nói giới tính/loài), `identity_keys` (3–5 điểm bắt buộc), `versions` (`{"default": "ch1-10", "<tên>": "chX-Y: mô tả trang phục tiếng Anh"}`: phần trước dấu `:` là chương áp dụng, script chỉ đưa phần mô tả vào prompt), thêm `want`, `fear`, `flaw`, `color` cho nhân vật chính. Script chèn nguyên văn.
2. **Câu đầu mô tả nói rõ giới tính và loài**: "VY is a WOMAN", "LOC is a small white FOX, not a person". Thiếu câu này model vẽ nữ tóc dài thành nam, linh thú thành người.
3. Mỗi khung có dòng `Refs:` (do `tao-prompt.mjs` tạo): chỉ bản mẫu của nhân vật có trong khung + 1 ảnh chuẩn nét `style/anchor-<mood>.png`. Codex đưa đúng các đường dẫn đó cho công cụ vẽ. **Không** đính kèm ảnh bằng `-i`: ảnh đính kèm bị gửi lại ở mọi lượt hội thoại.
4. Vẽ bản mẫu **từng tấm một**, lưu ngay. Vẽ cả loạt dễ kẹt và lẫn tấm.
5. Sau chương 1, chọn 1 khung đẹp nhất cho mỗi mood làm `style/anchor-<mood>.png`, gửi kèm mọi chương sau.
6. Prompt ghi STYLE/MOOD/AVOID **một lần ở đầu** và dặn Codex chép nguyên văn vào từng ảnh (đỡ token). Thêm dòng CLEAN: "large simple shapes, only the details that matter, simple uncluttered background". Chủ dự án không thích ảnh rối.
7. Chừa 12% trên và dưới khung không có mặt người, để đặt bong bóng.

## Bản mẫu nhân vật

Nền trắng phẳng, ánh sáng trung tính, khổ ngang 3:2: mặt trước, nghiêng, 3/4, 6 biểu cảm (thường, giận, cười, sốc, hài, đỏ mặt), 1 toàn thân. Thiết kế cũ để tham khảo ở `characters/_cu/`, không dùng làm mẫu nét.

## Hậu kỳ (đã có trong `nen-anh.mjs`)

**Không thêm hạt nhiễu** (cả hậu kỳ lẫn prompt): ở 800px WebP hạt thành gai lợn cợn và làm ảnh nặng gấp ~4. Mood E giảm bão hòa; A, D tăng tương phản; B, C tăng nhẹ bão hòa. WebP chất lượng 82. Không làm mịn, không blur. Giữ bản gốc PNG.

## Kiểm tra ảnh (dính ≥ 2 lỗi thì vẽ lại)

- [ ] Sai `identity_keys` (giới tính, tóc, sẹo, tay máy, món đồ đặc trưng)
- [ ] Da bóng airbrush, bóng đổ mềm, kiểu concept art
- [ ] Chi tiết đều khắp khung, nền rối
- [ ] Sai mood hoặc sai `scene_tint`
- [ ] Có chữ, watermark
- [ ] Tay, ngón tay lỗi

Cách xem nhanh: ghép tờ tổng hợp mọi khung của chương (contact sheet) rồi nhìn một lượt.

## Chi phí thực tế

`logs/cost.csv`. Gió Ngược: chương 1 18/18 khung trong 4 lượt, chương 2 13/13 trong 2 lượt.
