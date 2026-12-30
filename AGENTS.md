# Lối vào cho AI agent

Nghĩa Toon: web đọc truyện tranh cuộn dọc tiếng Việt, nhiều truyện (Astro 7, tĩnh, GitHub Pages).

**Đọc `docs/README.md` (mục lục, 2 phút), rồi chỉ mở các file nó chỉ cho việc đang làm.** Đừng đọc cả thư mục docs.

## Luật cứng
1. **Nhất quán là ưu tiên số 1**, từ chữ tới hình. Đổi một thứ thì đổi ở mọi file. `npm run check` phải xanh (build và deploy tự chạy).
2. Mỗi thông tin một nguồn: ngoại hình `characters/<id>/bible.json`, giọng `voice.json`, thuật ngữ `glossary.json`, kịch bản `chapters/chXX/script.json`, thông tin web `src/config.mjs`. Không chép tay sang nơi khác.
3. Dễ hiểu trước, hay sau: người đọc lướt trên điện thoại phải hiểu ngay.
4. AI vẽ không vẽ chữ vào ảnh; mọi chữ là HTML. Không bịa lượt đọc, đánh giá, xếp hạng. Không đưa `tools/ve-anh/mau-net/`, `mau-ui/` lên git (repo công khai).
5. Giao diện là của nền tảng nhiều truyện. Màu, họa tiết riêng của truyện chỉ nằm trong trang của truyện đó.
6. Việc lớn xong: **tự soát trước** (từng khung so `action_en` + thoại; logic, mốc thời gian), sửa xong mới cho agent Claude khác chấm (`docs/quy-trinh/5-cham-diem.md`), tối đa 3 vòng. Codex chỉ vẽ, không chấm. Chữ truyện mới > 9; ảnh nhất quán ≥ 8,5 và chung ≥ 8. Chuẩn mẫu: Ai Nhốt Gió?.
7. Trước việc nặng (vẽ, build, sao chép) xem `df -h /System/Volumes/Data`: build cần > 3 GB, vẽ bằng máy cần > 12 GB. Không tạo bản sao repo đầy đủ.
8. Trước khi push: `npm run build` xanh; chụp 390px và 1440px không tràn, không lỗi console, bong bóng không đè nhau.
9. Đẩy `main` không làm web đổi: lên web bằng `npm run deploy`.
10. Gặp lỗi mới sẽ lặp lại ở truyện khác: thêm một dòng vào `docs/bai-hoc.md`. Quy trình sai thì sửa thẳng file quy trình.
