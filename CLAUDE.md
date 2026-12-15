# Ghi chú cho AI agent khi làm việc với repo này

Đọc `README.md` trước: cấu trúc, cách trang đọc hoạt động, quy trình vẽ ảnh.

**Quy trình làm truyện bắt buộc theo `docs/PROMPT_webtoon_murim.md`** (style block, mood A–E, voice sheet, thứ tự làm và các điểm DỪNG xin duyệt). Ngoại lệ do Nghĩa cho phép (15/12/2026): được dùng ảnh chụp truyện đã xuất bản trong `tools/ve-anh/mau-net/` làm mẫu NÉT VẼ (không chép nhân vật, bố cục); thư mục này chỉ để ở máy, không đưa lên git.

Nguồn dữ liệu truyện: `world.json`, `glossary.json`, `characters/<id>/bible.json` + `voice.json`, `story/outline.md`, `chapters/chXX/script.json`.

## Bối cảnh
- Nghĩa Toon: web đọc truyện tranh cuộn dọc tiếng Việt. Astro 7, tĩnh, deploy GitHub Pages (`npm run deploy`). Không có backend.
- Truyện "Gió Ngược": cổ trang huyền huyễn, tông manhwa hành động trưởng thành (16+). **Không** vẽ hay viết theo kiểu thiếu nhi, dễ thương.
- Giao diện web thì sáng, vui, thân thiện (nền trắng, san hô + vàng bơ); nội dung truyện thì nghiêm.

## Quy tắc
- Thông tin chung chỉ sửa ở `src/config.mjs`. Truyện chỉ sửa ở `src/data/gio-nguoc.js`. Ngoại hình nhân vật để vẽ chỉ sửa ở `tools/ve-anh/bible.mjs`.
- Lời thoại và chữ hiệu ứng là HTML đặt đè lên ảnh. Không bao giờ yêu cầu model vẽ chữ vào ảnh.
- Đường dẫn tuyệt đối (`/truyen/...`, `/assets/...`); bước build tự gắn base khi chạy trong thư mục con.
- Hiệu ứng nhẹ, tôn trọng `prefers-reduced-motion`. Vùng chạm ≥ 44px. Trang đọc phải cuộn mượt: mọi ảnh có width/height, không thêm thứ gì gây giật bố cục.
- Văn phong tự nhiên, câu ngắn. Thoại bám `voice` của từng nhân vật trong `CAST`.
- Không bịa số liệu (lượt đọc, xếp hạng, đánh giá).
- Việc giao diện và hình ảnh: làm kỹ, rồi cho Codex CLI chấm điểm bằng ảnh chụp màn hình trước khi coi là xong.

## Kiểm tra trước khi push
- `npm run build` không lỗi.
- Chụp màn hình desktop 1440px và mobile 390px (trang chủ, trang truyện, một trang chương): không tràn ngang, không lỗi console, bong bóng thoại không che mặt nhân vật.
