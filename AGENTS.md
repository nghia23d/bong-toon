# Lối vào cho AI agent

**Đọc `docs/README.md` trước (mục lục, ~2 phút), rồi chỉ mở các file nó chỉ cho việc đang làm.** Đừng đọc cả thư mục docs.

Luật cứng (chi tiết trong docs/README.md):
1. Nhất quán là ưu tiên số 1, từ chữ tới hình. Đổi một thứ thì đổi ở mọi file. `npm run check` phải xanh (build và deploy tự chạy).
2. Mỗi thông tin một nguồn: ngoại hình `characters/<id>/bible.json`, giọng `voice.json`, thuật ngữ `glossary.json`, kịch bản `chapters/chXX/script.json`, thông tin web `src/config.mjs`.
3. AI vẽ không vẽ chữ vào ảnh. Không bịa số liệu. Không đưa `tools/ve-anh/mau-net/`, `mau-ui/` lên git (repo công khai).
4. Giao diện là của nền tảng nhiều truyện, không gắn vào một truyện.
5. Việc lớn xong: **tự soát trước** (từng khung so `action_en` + thoại; logic, mốc thời gian), sửa xong mới cho agent Claude khác chấm (`docs/quy-trinh/5-cham-diem.md`); Codex chỉ vẽ, không chấm. Chữ truyện mới > 9, ảnh 8–9 là đạt. Chuẩn mẫu chất lượng: Gió Ngược; nhưng mỗi truyện có phong cách tranh và giọng thoại riêng hợp thể loại.
6. Trước khi push: `npm run build` xanh, chụp 390px và 1440px không tràn, không lỗi console, bong bóng không đè nhau.
7. Gặp lỗi mới: thêm một dòng vào `docs/bai-hoc.md`.
