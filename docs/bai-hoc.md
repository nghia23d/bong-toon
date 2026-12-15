# Bài học

Mỗi dòng: lỗi đã gặp → cách tránh. Gặp lỗi mới thì cập nhật ngay. **Giữ gọn:** chỉ ghi điều sẽ lặp lại ở truyện khác; trùng thì gộp; đã thành luật trong `quy-trinh/` thì xóa ở đây; tối đa khoảng 40 dòng.

## Chữ

- Lời thoại do AI viết hay giải thích thừa, lặp ý, câu cứng → chạy đủ ba lượt rà (`quy-trinh/2-kich-ban.md`), lượt "đọc như người mới" bắt nhiều lỗi nhất.
- Tự chấm cao hơn thật khoảng 1 điểm (mình tự chấm 8,5, Codex chấm 7,5) → luôn cho AI khác chấm.
- Đổi thuật ngữ nhưng sót ở tên chương, phần giới thiệu truyện, hồ sơ nhân vật (16/12/2026: "Con ấn", "phong mạch", "tín sứ số một" còn sót) → ghi từ cũ vào `glossary.json → _cam`; `npm run build` tự chặn.
- Hồ sơ nhân vật trên web lệch bản mô tả vẽ (nón lá, áo thêu chớp không có trong tranh) → viết `cast[].look` (`src/data/<slug>.json`) từ `bible.json`, không viết từ trí nhớ.
- Lời dẫn dùng ngôi của nhân vật ("lão nương" trong lời dẫn) → lời dẫn luôn ở ngôi thứ ba.
- Thuật ngữ Hán Việt hiếm làm người đọc khựng → trong thoại dùng từ thuần ("dòng gió", "dấu sáp", "sói bão").
- Lời dẫn to che giữa tranh → lời dẫn là hộp nhỏ ở mép trên/dưới (y = 2 hoặc 98).
- **Bong bóng đặt sai người nói** (16/12/2026, khung 2.6: câu của Bà Tư nằm phía Vy) vì tọa độ viết trước khi có tranh → `x` của bong bóng = vị trí ngang của **người nói trong tranh đã vẽ**; sau khi vẽ xong mỗi chương phải chụp từng khung có thoại (đánh số bong bóng) và đối chiếu người nói, sửa `x`/`y` theo tranh thật.
- Thứ tự đọc: bong bóng nói trước nằm cao hơn / bên trái; câu đáp nằm dưới hoặc bên phải.
- Câu đáp lệch câu hỏi ("Gửi cho ai?" → "Lão Trấn.") → câu đáp phải trả lời đúng câu hỏi.
- Cùng một thông tin nhắc 3 lần (Bà Tư xin lỗi 3 lần) → mỗi thông tin tối đa 2 lần trong cả truyện.

## Hình

- Tả chung chung ("đẹp", "ngầu") → model ra concept art bóng bẩy, nhiều chi tiết. Dùng STYLE BLOCK cố định + ảnh mẫu nét + dòng CLEAN.
- Model vẽ nữ tóc dài thành nam, linh thú thành người → câu đầu mô tả nói rõ "X is a WOMAN", "Y is a FOX, not a person".
- Vẽ cả loạt bản mẫu một lần → kẹt, lẫn tấm. Vẽ từng tấm, lưu ngay.
- Chân dung linh thú vẽ thành người (Lốc) → prompt ghi rõ "ANIMAL PORTRAIT: only the creature, no human" (script tự thêm khi câu đầu bible là con vật). Bìa phải chỉ định nhân vật bằng `--main=` / `truyen.json → main`, đừng để script tự chọn.
- Codex `image_gen` không chọn được model hay chất lượng bằng cờ → chỉ dặn được trong prompt; muốn chọn model phải gọi API có khóa.
- Ổ đầy vì Codex lưu phiên và ảnh → xóa `~/.codex/sessions`, `generated_images` sau mỗi đợt.

## Web

- Bong bóng cùng hàng đè nhau trên mobile (16/12/2026) vì CSS kẹp vị trí ngang mà bong bóng lại rộng → `src/scripts/bubbles.js` tự tách; vẫn đo bằng Playwright trước khi deploy.
- Đuôi bong bóng chỉ lệch người nói khi bong bóng bị đẩy cho vừa màn hình → `bubbles.js` dịch thân bong bóng vào trong khung còn đuôi (`--tx`) giữ nguyên chỗ người nói.
- Bong bóng quá to so với khung trên điện thoại → cỡ chữ thoại hiện tại `clamp(13.5px, 2.48cqw, 19.8px)` (đã giảm 10% theo chủ dự án).
- Chuyển hồ sơ / tab bị nháy, giật → luôn có chuyển cảnh mềm (mờ dần + trượt nhẹ), giữ chiều cao, ảnh giải mã xong mới hiện.
- Sau `npm run deploy`, `dist/` mang đường dẫn `/bong-toon/` nên bản xem ở máy mất CSS → chạy lại `npm run build` trước khi chụp / kiểm tra ở máy.
- Script chụp màn hình tắt `transform` của bong bóng → tưởng bong bóng tràn. Đừng đụng `transform` khi chụp.
- Chủ dự án không thích: điều hướng dưới đáy, số % tiến độ, thanh tiến độ lượn sóng, họa tiết "gió" làm chữ ký cho cả web, slogan sáo ("Cuộn là cuốn"), mục liệt kê tính năng cơ bản ("không lật trang", "nhớ chỗ đọc"). Thích: menu hamburger, thanh tiến độ thẳng mảnh, nội dung hấp dẫn (chương mới, đọc thử), hiệu ứng chuyển mềm.
- Giao diện phải hợp nhiều truyện, nhiều thể loại → màu và họa tiết riêng chỉ trong trang của truyện.
- Header trong suốt làm chữ phía dưới hiện xuyên qua → nền header phải đủ đặc.
- Pages CMS ghi lại **cả mảng** khi lưu (không gộp theo vị trí) → mọi khóa của phần tử trong mảng (khung trong `script.json`) phải khai trong `.pages.yml`, khóa có thể `null` thêm `default: null`; `npm run check` kiểm khuôn kịch bản để bắt file bị CMS ghi hỏng.
- `<input type=search>` tự nuốt phím Esc đầu tiên (xóa chữ) → hộp tìm phải bắt Esc ở `keydown` mới đóng ngay được.
- Thẻ / số hiện sau khi JS chạy (Đọc tiếp, lượt xem) làm trang bị đẩy → giữ chỗ trước bằng cờ đặt trong script đầu trang (`data-reads`) hoặc để ẩn hẳn tới khi có số thật.

## Quy trình

- Rà chữ trước khi vẽ: sửa thoại không tốn ảnh, sửa cảnh thì tốn.
- Ảnh khung đặt tên theo số thứ tự (`out/05.png`) nên chèn khung vào chương đã vẽ là lệch hết ảnh → chốt đủ số khung (20–25) TRƯỚC khi vẽ; muốn kéo dài sau này thì phải chuyển sang đặt tên ảnh theo `id` khung.
- Kịch bản viết trước khi vẽ hay đặt bong bóng mặc định x=34 / x=66 → sau khi vẽ, soát bằng mắt từng khung có thoại (tờ lưới ảnh chụp), đừng chỉ tin AI chấm: Codex cũng đặt nhầm.
- Mỗi chương vẽ xong phải review: (1) tờ tổng hợp nhân vật đúng `identity_keys`, (2) từng khung có thoại: người nói đúng chỗ, (3) quét đè / tràn bong bóng ở 390 và 1440. Xong rồi mới deploy chương đó.
- Giao việc cho AI khác: chỉ trỏ tới `docs/README.md` + thẻ truyện, đừng dán cả tài liệu.
- Chủ dự án muốn làm tới đâu deploy tới đó; ưu tiên nhất quán; 8–9/10 là đạt.
