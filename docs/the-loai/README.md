# Gói thể loại (văn phong + nét vẽ)

Đọc khi: chọn hoặc tạo phong cách cho một truyện. Mỗi truyện dùng **đúng 1 gói**, ghi tên gói trong thẻ truyện `docs/truyen/<slug>.md`.

| Gói | Dành cho | Trạng thái |
| --- | --- | --- |
| `murim-han.md` | Võ hiệp / huyền huyễn kiểu manhwa Hàn, màu, cuộn dọc | Đã dùng cho Ai Nhốt Gió?, đã chỉnh qua 10 chương |
| `ngon-tinh-hien-dai.md` | Ngôn tình hiện đại kiểu manhua Trung (đô thị, tên Hán Việt), màu, cuộn dọc, 16+ | Đã dùng cho Tin Nhắn Lúc 23 Giờ 11 |
| `ngon-tinh-co-trang.md` | Ngôn tình cổ trang kiểu manhua Trung (phủ quan, hậu viện, nha môn), màu, cuộn dọc, 13+ | Đã dùng cho Mười Ngày Cuối Làm Vợ Chàng |
| `cung-dinh-viet.md` | Cổ trang Việt, cung đình / triều đấu (phỏng theo Huế thế kỷ 19), bảng màu sơn mài trên nét webtoon sạch, 13+ | Đã dùng cho Hổ Phải Thua |
| `phieu-luu-bien.md` | Phiêu lưu – hành động biển, làng chài hư cấu, đêm xanh đèn cam, vẽ bằng máy Mac, 13+ | Đang dùng cho Dấu Giày Dưới Đáy Biển |
| `ngon-tinh-pho-nui.md` | Tình cảm hiện đại Việt, phố núi mùa lạnh, ấm và trong, màu, cuộn dọc, vẽ bằng Codex, 16+ | Đã dùng cho Thuê Anh Xin Lỗi Em |
| `trinh-tham-ga-dem.md` | Trinh thám hiện đại Việt, nhà ga đêm mưa, xanh mực và đèn đồng, mỗi vụ một mánh, vẽ bằng Codex, 16+ | Đang dùng cho Ngày Mai Có Án |
| `vo-bong-lang-nen.md` | Thiếu niên hành động, võ phép bằng cái bóng, làng cổ hư cấu, vẽ bằng máy Mac, 13+ | Đang dùng cho Kẻ Mượn Bóng |
| (tạo mới) manhua tu tiên, manga học đường, hiện đại lãng mạn… | | Chép mẫu dưới đây |

## Một gói gồm 7 mục (giữ đúng thứ tự, để AI đọc nhanh)

```markdown
# Gói <tên>
Dành cho: <thể loại, nguồn gốc Hàn/Trung/Nhật/Việt, độ tuổi>

## 1. Giọng kể      (tông, nhịp, mức hài, mức nghiêm; 3–5 gạch đầu dòng)
## 2. Xưng hô       (bảng vai vế → cách xưng/gọi; từ đúng giọng / sai giọng, mỗi loại 2 ví dụ)
## 3. Từ ngữ        (mức Hán Việt / từ ngoại / tiếng lóng được dùng; từ cấm)
## 4. STYLE BLOCK   (tiếng Anh, chèn đầu mọi prompt vẽ)
## 5. MOOD A–E      (tiếng Anh, mỗi mood 1–3 câu)
## 6. AVOID BLOCK   (tiếng Anh, chèn cuối mọi prompt vẽ)
## 7. SFX và giới hạn nội dung
```

Mục 4–6 phải chép **y nguyên** vào `tools/ve-anh/goi/<tên gói>.mjs` (bản máy đọc: `ROLE`, `STYLE`, `MOOD`, `AVOID`, `MAU` = thư mục ảnh mẫu nét hoặc `null`). Truyện chọn gói qua `truyen.json → goi`.

## Gợi ý khởi đầu (chưa thử, phải vẽ thử 8 khung rồi mới chốt)

- **Manhua Trung (tu tiên, cung đấu):** xưng bổn tọa / tại hạ / sư tôn / đồ nhi, Hán Việt dày hơn murim; nét: semi-realistic mềm hơn, màu pastel lạnh, áo lụa nhiều lớp bay, hiệu ứng linh khí phát sáng.
- **Manga Nhật (học đường, hành động):** xưng tớ / cậu, tôi / anh, mày / tao khi đánh nhau; câu đời thường, nhiều câu cảm thán; nét: trắng đen + screentone (hoặc màu phẳng), mắt to hơn, speed lines mạnh, đọc vẫn cuộn dọc.
- **Hiện đại Việt (lãng mạn, đời thường):** xưng anh / em, tôi / cậu theo tuổi; không Hán Việt; nét: màu sáng, nền thành phố đơn giản.

Mỗi gói mới: vẽ thử 8 khung (2 A, 2 B, 1 C, 1 D, 1 E, 1 nhóm), cho agent mới chấm, chỉnh STYLE tới khi đạt rồi mới vẽ cả chương.
