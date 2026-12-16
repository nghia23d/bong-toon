# Bài học

Mỗi dòng: lỗi đã gặp → cách tránh. Gặp lỗi mới thì cập nhật ngay. **Giữ gọn:** chỉ ghi điều sẽ lặp lại ở truyện khác; trùng thì gộp; đã thành luật trong `quy-trinh/` thì xóa ở đây; tối đa khoảng 40 dòng.

## Chữ

- AI tự chấm cao hơn thật khoảng 1 điểm (tự chấm 8,5, Codex chấm 7,5) → luôn để AI khác chấm; lượt "đọc như người mới" bắt nhiều lỗi nhất.
- Đổi thuật ngữ nhưng sót ở tên chương, câu móc, giới thiệu truyện, hồ sơ nhân vật → ghi từ cũ vào `glossary.json → _cam`; `npm run check` tự chặn.
- Hồ sơ nhân vật trên web lệch tranh (nón lá, áo thêu chớp không có trong tranh) → viết `cast[].look` từ `bible.json`, không viết từ trí nhớ.
- Thuật ngữ Hán Việt hiếm làm người đọc khựng → trong thoại dùng từ thuần, từ Hán Việt để ở tên riêng.
- **Bong bóng đặt sai người nói**: kịch bản viết trước khi vẽ hay đặt mặc định x=34 / x=66 → vẽ xong, soát bằng mắt từng khung có thoại (tờ lưới ảnh chụp), sửa `x`/`y` theo tranh thật. Đừng chỉ tin AI chấm: Codex cũng đặt nhầm (đảo dải trên/dưới).
- Truyện bí ẩn: twist dễ lộ sớm nếu nhân vật "đánh lạc hướng" bị lật quá nhanh → cho nghi phạm giả một "bằng chứng" đứng vững 2–3 chương rồi mới giải thích.

## Hình

- Tả chung chung ("đẹp", "ngầu") → model ra concept art bóng bẩy, nhiều chi tiết. Dùng STYLE BLOCK cố định + ảnh chuẩn nét + dòng CLEAN.
- Model vẽ nữ tóc dài thành nam, linh thú thành người (cả ở chân dung) → câu đầu bible nói rõ giới tính/loài; script tự thêm "ANIMAL PORTRAIT" cho con vật.
- Script tự chọn nhân vật lên bìa theo tên thư mục → bìa thiếu nhân vật chính. Luôn chỉ định `--main=` / `truyen.json → main`.
- Khung chỉ thấy tay / một phần người dễ bị vẽ sai trang phục → trong `action_en` tả lại màu áo, món đồ của người đó và thêm họ vào `cast`.
- Một ảnh điện thoại vẽ ở bệnh viện bị `reuse` cho mọi cảnh nhắn tin về sau → nhân vật vẫn mặc đồ bệnh viện khi đã về nhà. Ảnh nguồn của reuse phải cùng bối cảnh / trang phục với khung dùng lại; cần thì vẽ thêm một ảnh nguồn mới.
- Khung `reuse` viết trước khi có ảnh hay cắt trượt sang người khác (Hương Cuối 3.11: định cắt Mạn mà trúng Vãn) → vẽ xong, soát mọi khung reuse trên lưới ảnh chụp, sửa `crop` theo tranh thật.
- Ảnh khung từng đặt tên theo số thứ tự → chèn khung là lệch ảnh. Nay mỗi khung có trường `image` cố định (16/12/2026); khung mới dùng id + chữ cái.

- **Dùng lại ảnh quá tay làm truyện chán** (Hương Cuối 44% khung reuse, chương 9 có 8 khung cùng một ảnh điện thoại; chủ dự án: "ảnh bị crop crop, chất lượng không bằng bộ cũ"). Luật: reuse ≤ 25% số khung, mỗi ảnh nguồn dùng lại tối đa 1 lần, không reuse chéo chương (trừ hồi tưởng có chủ ý), không 2 khung reuse liền nhau. Cảnh nhắn tin dài: mỗi 2–3 tin đổi góc máy / biểu cảm / đồ vật, đừng lặp một khung màn hình. Thiếu credit thì vẽ đôi (`DOI=1`), không lấy reuse bù.

## Web

- Bong bóng: đè nhau, đuôi chỉ lệch, đo sai lúc đang hiệu ứng thu nhỏ, font tải muộn làm bong bóng rộng ra → đã xử lý trong `src/scripts/bubbles.js` (đo ở cỡ thật, theo dõi đổi cỡ, đuôi `--tx`, lời dẫn đứng yên). Vẫn quét bằng Playwright trước khi deploy; trình quét cũng phải đo ở cỡ thật (`.bb-do`).
- Bong bóng hét không đuôi thì không biết ai hét → mọi loại bong bóng nói đều có đuôi.
- Sau `npm run deploy`, `dist/` mang đường dẫn `/bong-toon/` → chạy lại `npm run build` trước khi chụp / kiểm tra ở máy (không thì mất CSS, AI chấm sẽ chấm nhầm).
- Pages CMS ghi lại **cả mảng** khi lưu → mọi khóa của khung trong `script.json` phải khai trong `.pages.yml` (khóa có thể null thêm `default: null`); `npm run check` bắt file hỏng.
- `<input type=search>` nuốt phím Esc đầu tiên → bắt Esc ở `keydown`.
- Thứ hiện sau khi JS chạy (Đọc tiếp, lượt xem) làm trang bị đẩy → giữ chỗ trước hoặc ẩn hẳn tới khi có số thật.

## Chủ dự án (Nghĩa) thích / không thích

- Thích: nhất quán hơn hết; mobile first rồi PC kỹ như nhau; menu hamburger; thanh tiến độ thẳng mảnh; chuyển cảnh mềm; nội dung hấp dẫn nhưng trang chủ gọn (đề cử, đọc thử; bỏ mục "Mới cập nhật", không cần sâu vậy); chương 20–25 khung; nhân vật có ngoại hình và tính cách riêng, nhìn là biết; làm tới đâu deploy tới đó; 8–9/10 là đạt.
- Không thích: cốt truyện làng nhàng (Gió Ngược bị chê "middle"), điều hướng dưới đáy, số % tiến độ, họa tiết riêng của một truyện làm chữ ký cho cả web, slogan sáo, mục liệt kê tính năng cơ bản, ảnh rối nhiều chi tiết, nhân vật "AI" chung chung, bong bóng to.

## Quy trình

- Mỗi chương vẽ xong: (1) tờ tổng hợp so `identity_keys`, (2) lưới ảnh chụp khung có thoại, (3) quét đè / tràn ở 390 và 1440 → rồi mới deploy chương đó.
- Sửa script đang được lượt vẽ dùng (`tao-prompt.mjs`, `khoi.mjs`): sửa xong chạy thử ngay (`node tools/ve-anh/tao-prompt.mjs <n> | head`) — một lỗi cú pháp sẽ làm hỏng cả lượt vẽ.
- Dò lỗi trong log Codex phải khớp dòng lỗi thật (`^ERROR:`), vì log có cả docs Codex đọc → grep "out of credits" trơn từng dừng nhầm cả lượt vẽ.
- Đường dẫn ảnh đặt ngoài `src`/`href` (data-k, JSON) phải tự gắn base `/bong-toon`: prefix-base chỉ sửa src/href. Soát trên bản build thật chạy dưới `/bong-toon/` (python http.server + symlink dist), không chỉ dev ở gốc.
