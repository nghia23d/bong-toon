# Bài học

Chỉ ghi điều sẽ lặp lại ở truyện khác. Đã thành luật trong `quy-trinh/` thì xóa ở đây. Giữ dưới 40 dòng.

## Chữ
- AI tự chấm cao hơn thật khoảng 1 điểm. Lượt "đọc như người mới" bắt được nhiều lỗi nhất.
- Đổi thuật ngữ hay sót ở tên chương, câu móc, hồ sơ nhân vật → ghi từ cũ vào `glossary.json → _cam`, `npm run check` tự chặn.
- Hồ sơ nhân vật trên web phải viết từ `bible.json`, không viết từ trí nhớ (từng tả nón lá không có trong tranh).
- Từ Hán Việt hiếm làm người đọc khựng → chỉ để ở tên riêng.
- Người chấm logic đọc **trang truyện**, không đọc `world.json`: luật hay động cơ dùng để gỡ nút phải được một nhân vật nói ra trước.
- Truyện bí ẩn: nghi phạm giả cần một bằng chứng đứng vững 2–3 chương, lật nhanh quá là lộ twist.
- Bong bóng viết trước khi vẽ hay sai người nói → vẽ xong soát `x`/`y` từng khung bằng mắt.

## Hình
- Tả chung chung ("đẹp", "ngầu") ra tranh bóng bẩy kiểu quảng cáo → dùng STYLE cố định và ảnh chuẩn nét.
- Dùng lại ảnh quá tay làm truyện chán (Tin Nhắn Lúc 23 Giờ 11 từng 44%) → tối đa 25%, mỗi ảnh nguồn một lần. Vẽ xong soát mọi khung `reuse`: hay sai nơi hoặc cắt trượt người.
- Khung điện thoại: tả "front screen facing viewer, no camera lenses"; nhắc tới ốp lưng là model vẽ mặt sau.
- Nhân vật quay lưng hoặc nhìn thẳng: ghi "viewer's LEFT / RIGHT" cho sẹo, dao, vòng tay.
- Đặc điểm đổi theo diễn biến (tháo vòng cổ từ chương 10) phải ghi vào từng khung.
- Bìa tự chọn nhân vật theo tên thư mục nên từng thiếu nhân vật chính → đặt `truyen.json → main`.

## Web
- Sau `npm run deploy`, `dist/` mang đường dẫn `/bong-toon/` → `npm run build` lại trước khi chụp ở máy. Ngược lại, đường dẫn nằm ngoài `src`/`href` (như `data-k`) chỉ hỏng trên bản thật → soát cả bản build có `/bong-toon/`.
- Pages CMS ghi lại **cả mảng** khi lưu → mọi khóa của khung trong `script.json` phải khai trong `.pages.yml`, khóa có thể trống thêm `default: null`.
- Thứ hiện sau khi JS chạy làm trang bị đẩy → giữ chỗ trước hoặc ẩn hẳn.
- Phần tử con của grid phải có `min-width:0`, cột `minmax(0,1fr)`: băng ảnh dài từng đẩy chữ ra ngoài màn hình.
- Mỗi thuộc tính `data-` một việc: `data-chaps` gắn nhầm lên thẻ truyện làm web gửi thêm 24 yêu cầu đếm và bị chặn.
- Trình quét bong bóng phải đo ở cỡ thật; `reducedMotion: 'reduce'` + class `in`, đừng chèn `transform:none`.

## Máy và quy trình
- Ổ đầy làm tê liệt mọi công cụ, không xóa nổi file. Script nào `mktemp` phải có `trap 'rm -rf' EXIT`.
- Chỉ mục Spotlight hỏng sau khi máy sập có thể ăn 40 GB trong vài phút (`mds_stores` chạy cao, `mdutil -s` báo lỗi) → `sudo mdutil -i off /System/Volumes/Data`, chủ máy phải tự gõ.
- `/private/tmp` mất khi máy khởi động lại: file làm dở để trong repo hoặc `.may-ve/`, commit sớm.
- Dò lỗi trong log Codex phải khớp `^ERROR:`; log chứa cả tài liệu Codex đọc.
- **Khung cần chỉ một chỗ nhỏ đúng** (vết dao, dấu răng, vệt mực): lấy lại tranh chương trước hoặc ghép, tô bằng script nhanh và đúng hơn nhờ máy vẽ lại. Trước khi ghi PNG mới, xem tên đã có trong `out/` chưa. Hết lỗi cụ thể thì thôi chấm: cột tranh lệch nhau theo người đọc, không phải theo tranh.

## Truyện phá án (Ngày Mai Có Án, 12/2026)
- Bản chữ được 8,1 trở lên mà ghép tranh xong người đọc chỉ cho "dễ hiểu" 6,5 tới 7,5. Đọc trên điện thoại là lướt, không ai lật lại. Phải cho đọc thử **có tranh** từ chương 1.
- Câu suy luận cụt là lỗi số một. Nói thẳng chỗ mâu thuẫn: "Anh về quê từ trưa thứ Năm. Tối đó bác mới đổi kính. Sao anh biết?" thay cho hai câu bỏ lửng.
- Người nói ở ngoài khung thì câu phải tự lộ ra là ai: "chị anh" chứ không "chị ấy". Đuôi bóng thoại không đủ.
- Vật chứng nào lời thoại nhắc thì phải có hình to, rõ: đôi giày trầy mũi, tờ lịch có ngày tháng. Lịch, đồng hồ, vé in bằng code (`ghep-kim.py`), đừng để ô trống.
- Trang sổ tay gom manh mối (`so-tay.mjs`) nâng điểm dễ hiểu rõ nhất, nhưng chỉ ghi thứ người đọc **đã thấy**, đừng ghi trước.
- Chèn thêm khung thì đổi tên PNG xong phải `touch`: `nen-anh.mjs` nhìn giờ sửa, không touch là tranh cũ nằm dưới khung mới.
- Codex vẽ từng cặp khung một lượt; khung lẻ cũng ghép cặp, không là nó trả hai tranh dính nhau.

## Gu của Nghĩa
- **Thích:** nhất quán hơn hết; điện thoại trước rồi máy tính kỹ như nhau; menu hamburger; thanh tiến độ thẳng mảnh; trang chủ gọn; chương 20–25 khung; nhân vật nhìn là biết ai; làm tới đâu ra tới đó, thiếu vài khung bổ sung sau; chống copy nhưng không hại SEO.
- **Không thích:** nhân vật xấu hoặc nhìn không ra nam nữ ("nhân vật xấu, tao không muốn đọc luôn": bản mẫu phải đạt 9,5 rồi mới viết, `quy-trinh/1-truyen-moi.md`), cốt truyện làng nhàng, điều hướng dưới đáy, % tiến độ, họa tiết riêng của một truyện dùng cho cả web, slogan sáo, liệt kê tính năng cơ bản, ảnh rối, nhân vật "AI" chung chung, bong bóng to, ảnh lặp hoặc cắt lại nhiều lần, ảnh gai, nền chấm bi, nhiều hiệu ứng.
