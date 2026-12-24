# Chạy Trước Biển (`chay-truoc-bien`)
Thể loại: phiêu lưu, hành động, bí ẩn · Gói văn phong: `docs/the-loai/phieu-luu-bien.md` · 13+ · 14 chương, trọn bộ · Trạng thái: đã đăng trọn bộ 24/12/2026.

## Một câu
Mỗi đêm biển quanh Hòn Neo rút cạn. Ba năm sau khi anh trai bị nước cuốn, Hến thấy dấu giày của anh in trên đáy biển, còn mới, hướng ra khơi.

## Nguồn duy nhất
Luật thế giới, bảng giờ, ai biết gì, manh mối, 14 chương: `truyen/chay-truoc-bien/story/outline.md`. Đọc file đó trước khi sửa chương nào.

## Nhân vật
| id | Tên | Vai | Xưng / gọi | Tật nói |
| --- | --- | --- | --- | --- |
| hen | Hến, 18 | Dân chạy cạn nhanh nhất đảo | tôi; em (Khơi); con (ông Đèn, người lớn); chị (Mực, cuối truyện) | Câu cụt |
| khoi | Khơi, 24 | Anh, cả đảo tưởng đã chết | anh | Đùa trước khi nói chuyện buồn |
| den | Ông Đèn, 68 | Giữ tháp, nuôi Hến | ông – con | Đáp bằng việc nhà; nghễnh ngãng "Hả?" |
| kinh | Kình, 39 | Đội trưởng Đội Vạch | tôi – cô | Ra lệnh hai ba chữ |
| tep | Tép, 19 | Thợ xuồng buồm | tui – bà | Cái gì cũng định giá |
| muc | Bé Mực, 13 | Theo Hến xin học chạy | em – chị | Nói liền một hơi |
| nham | Nhâm, 42 | Chồng Kình, đếm nhịp ở Cửa | tôi | Vừa nói vừa đếm |
| nhon, bay, utluom, tuluoi, bacan | Bác Nhơn, Chú Bảy, Út Lượm, Ông Tư Lưới, Bà Cân | phụ, đều có bản mẫu | | |

## Tranh
- Từ 24/12/2026 vẽ lại cả bộ bằng **Anima** trên máy Mac, miễn phí (`docs/quy-trinh/3-ve-anh.md` phần B); Codex để dành cho truyện khác. 12 nhân vật thiết kế lại cho đẹp và phân biệt nhau ngay: bộ chữ ở trường `anime` trong `characters/*/bible.json`. Ảnh gốc PNG ở `chapters/*/out/` **không lên git** (vẽ lại miễn phí); web dùng bản nén trong `public/truyen/chay-truoc-bien/`.
- Nhận người: Hến là **con gái**, tóc đuôi ngựa rất dài, khăn cam, áo kem cổ kín, đồng hồ tay trái (khăn đứt ngắn từ chương 9: phiên bản `khanngan`); Kình bím tóc dài, áo da xanh đen; Tép kính thợ trên trán, áo vá vàng mù tạt; ông Đèn áo mưa vàng đất, búi tóc bạc; Khơi mắt xanh như Hến, một lọn tóc bạc.
- Đồ vật có bản mẫu (`props/`): `xe` = xuồng buồm nhỏ của Tép, buồm vá vàng cam; `xekinh` = xe lớn của Kình, buồm xanh đen. Nơi chốn (`places/`): `thap` hải đăng, `cua` hang bánh xe.
- Hay lệch, soát kỹ: đồng hồ ở tay **trái** Hến; Kình phải có quần tối và bím tóc dài; áo vá của Tép không có mũ trùm; đáy biển cạn thì không có nước biển; đế giày của Khơi có chữ X khâu chỉ cam.

## Chương

| Số | Tên | Khung |
| --- | --- | --- |
| 1 | Dấu giày | 25 |
| 2 | Vạch Đỏ | 27 |
| 3 | Ngọn đèn đi ngược | 26 |
| 4 | Gió nước | 28 |
| 5 | Thiếu một phút | 26 |
| 6 | Nó về nhà rồi | 26 |
| 7 | Năm mét | 30 |
| 8 | Cháo buổi sáng | 27 |
| 9 | Vạch nắng | 26 |
| 10 | Cả đảo rượt theo | 26 |
| 11 | Tù và kêu thì chạy | 26 |
| 12 | Bảy phút | 26 |
| 13 | Chạy trước biển | 26 |
| 14 | Dậm ba cái | 28 |

## Việc còn dở
- Truyện đã đủ. Muốn đẹp hơn: vẽ lại các khung ghi "Còn yếu" trong `logs/cham-chay-truoc-bien/diem.md` (thay file ở `chapters/chNN/out/`, chạy `TRUYEN=chay-truoc-bien node tools/ve-anh/nen-anh.mjs`, rồi `npm run deploy`).

Điểm từng vòng: `logs/cham-chay-truoc-bien/diem.md`. Tóm tắt từng chương cho người đọc thử: `truyen/chay-truoc-bien/story/da-ke.json`.
