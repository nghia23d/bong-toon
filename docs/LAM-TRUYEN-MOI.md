# Làm một truyện mới trên Nghĩa Toon

Sổ tay rút từ lần làm "Gió Ngược" (12/2026). Đọc cùng `docs/PROMPT_webtoon_murim.md` (hướng dẫn nét vẽ, văn phong, định dạng kịch bản).

## Ưu tiên của chủ dự án

1. **Nhất quán là quan trọng nhất**, từ chữ tới hình: nhân vật giống nhau ở mọi khung, thuật ngữ và xưng hô giống nhau ở mọi chương, giao diện một kiểu ở mọi trang.
2. **Dễ hiểu:** người đọc lướt trên điện thoại phải hiểu ngay ai là ai, chuyện gì xảy ra, vì sao.
3. **Cốt truyện chặt chẽ:** không có chỗ phi logic hay tiện cho tác giả.
4. Điểm chấm **8–9/10 là đạt**. Không cần cố 10 nếu phải đổi bằng thời gian vẽ lại nhiều.

## Các bước, theo thứ tự

| Bước | Làm gì | File | Kiểm tra |
| --- | --- | --- | --- |
| 1 | Thế giới, từ điển, nhân vật, giọng nói, dàn ý | `world.json`, `glossary.json`, `characters/<id>/bible.json` + `voice.json`, `story/outline.md` | Codex rà logic dàn ý (chỗ hở nhân quả, động cơ, luật thế giới). Ghi luật vào `world.json → rules`. |
| 2 | Bản mẫu nhân vật | `characters/<id>/default.png` (`node tools/ve-anh/ve-sheet.mjs`) | Xem từng tấm: đúng giới tính, đúng loài, đúng các đặc điểm bắt buộc. |
| 3 | Kịch bản từng chương | `chapters/chXX/script.json` | Codex đọc như người mới (xem mục "Ba lượt rà chữ"). |
| 4 | Vẽ | `bash tools/ve-anh/ve-het.sh 1 10` | Xem tờ tổng hợp mọi khung sau mỗi chương. |
| 5 | Ảnh chuẩn nét | `style/anchor-A.png` … `anchor-E.png` | Chọn ngay sau chương 1, trước khi vẽ chương 2. |
| 6 | Hậu kỳ, đưa lên web | `node tools/ve-anh/nen-anh.mjs`, `npm run build`, `npm run deploy` | Chụp 360/390/1440, sáng và tối; không tràn ngang, không lỗi console. |
| 7 | Chấm điểm cuối | Codex chấm tranh, chữ, giao diện | Sửa tới 8–9/10. |

## Giữ nhất quán

**Hình**
- Ngoại hình mỗi nhân vật chỉ viết một lần, trong `bible.json` (tiếng Anh). Script chép nguyên văn vào mọi prompt, không ai gõ lại.
- Câu đầu mô tả luôn nói rõ giới tính và loài: "VY is a WOMAN", "LOC is a small white FOX, not a person". Thiếu câu này model hay vẽ nữ tóc dài thành nam, linh thú thành người.
- Mỗi lượt vẽ gửi kèm: bản mẫu nhân vật + 4–5 ảnh chuẩn nét của chính truyện + ảnh mẫu nét trong `tools/ve-anh/mau-net/` (chỉ để ở máy).
- Vẽ bản mẫu từng tấm một và lưu ngay. Vẽ cả loạt một lần dễ kẹt và lẫn tấm của nhau.
- Thêm "clean, simple background, only details that matter" vào prompt: chủ dự án không thích ảnh rối, nhiều chi tiết.

**Chữ**
- Thuật ngữ: một từ một nghĩa, ghi trong `glossary.json`. Đổi từ nào thì đổi ở mọi chương và mọi file cùng lúc.
- Trong lời thoại dùng từ dễ hiểu: "dòng gió" thay "phong mạch", "dấu sáp" thay "con ấn", "sói bão" thay "bão lang". Tên riêng như Mộc Điểu, Diều Tín phải kèm nghĩa ở lần đầu.
- Xưng hô theo `voice.json`. Đổi cách xưng hô chỉ khi quan hệ đổi, và ghi lại.
- Mỗi nhân vật lần đầu xuất hiện có thẻ tên: hộp lời dẫn "Tên — vai trò ngắn".
- Bước nhảy cảnh (đổi nơi, đổi thời gian, nhân vật thoát nạn) luôn có một câu lời dẫn nối.

**Giao diện**
- Một bộ quy chuẩn chung: bo góc, khoảng cách, nút, icon, cỡ chữ, màu, tốc độ chuyển động. Sáng và tối đều phải đẹp.

## Ba lượt rà chữ (làm trước khi vẽ, vì sửa thoại không tốn ảnh nhưng sửa cảnh thì tốn)

1. **Logic:** Codex liệt kê mọi lỗ hổng cốt truyện. Vá bằng thoại trước, sửa cảnh chỉ khi chưa vẽ.
2. **Dễ hiểu:** Codex chấm độ dễ hiểu và viết lại câu khó. Lần Gió Ngược: 6 → 9/10.
3. **Đọc như người mới:** Codex đọc lần lượt từng khung như người chưa biết gì, ghi mọi chỗ khựng lại. Đây là lượt tìm ra nhiều lỗi nhất (thiếu tên nhân vật, thiếu nhịp nối cảnh, mâu thuẫn giữa thư và tranh).

## Độ dài và chi phí

- Bản thử: 10–18 khung một chương. Bản thật: 25–40 khung, khoảng 60–70% là ảnh mới, còn lại cắt cận từ ảnh có sẵn (`reuse`).
- Vẽ qua Codex CLI: 1,5–3 phút mỗi ảnh, trừ vào hạn mức gói ChatGPT. 116 ảnh mất khoảng 5 tiếng.
- Nhanh và rẻ hơn: Gemini Batch API (Nano Banana 3), khoảng 2 USD một chương, chạy qua đêm; cần khóa API có thanh toán.

## Lỗi đã gặp, đừng lặp lại

- Nét vẽ: tả chung chung ("đẹp", "xịn") thì model trượt sang tranh minh họa anime nhiều chi tiết hoặc bóng bẩy. Dùng STYLE BLOCK cố định trong file hướng dẫn.
- Bong bóng thoại phải nằm ở 12% trên hoặc dưới khung; đã dặn model chừa chỗ đó.
- Kiểm tra bố cục thì đừng tắt `transform` của bong bóng trong script chụp màn hình (sẽ tưởng bong bóng bị tràn).
- Tên web và tên truyện viết ở `src/config.mjs` và `src/data/<truyện>.js`, không viết cứng trong trang.

## Thêm truyện thứ hai vào web

1. Tạo bộ file như bước 1–3 cho truyện mới (nên để trong thư mục riêng, ví dụ `truyen/<slug>/`, rồi sửa đường dẫn trong `tools/ve-anh/*`).
2. Thêm file dữ liệu `src/data/<slug>.js` cùng dạng `gio-nguoc.js`, rồi thêm vào mảng `STORIES` trong `src/data/index.js`.
3. Ảnh vào `public/truyen/<slug>/`.
