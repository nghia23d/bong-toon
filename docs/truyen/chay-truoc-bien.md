# Dấu Giày Dưới Đáy Biển (`chay-truoc-bien`)
Tên cũ tới 30/12/2026: Chạy Trước Biển. Tên người cũng đổi hôm đó: Hến → Hải Yến, Khơi → Hải Phong, Tép → Xu, Nhâm → Thạch, chú Bảy → chú Hậu, Út Lượm → Út Quý, bà Cân → bà Gấm. id, slug, lời tả tranh vẫn dùng tên cũ.

Thể loại: phiêu lưu, hành động, bí ẩn · Gói văn phong: `docs/the-loai/phieu-luu-bien.md` · 13+ · 14 chương, trọn bộ · Trạng thái: đã đăng trọn bộ 24/12/2026.

## Một câu
Mỗi đêm biển quanh Hòn Neo rút cạn. Ba năm sau khi anh trai bị nước cuốn, Yến thấy dấu giày của anh in trên đáy biển, còn mới, hướng ra khơi.

## Nguồn duy nhất
Luật thế giới, bảng giờ, ai biết gì, manh mối, 14 chương: `truyen/chay-truoc-bien/story/outline.md`. Đọc file đó trước khi sửa chương nào.

## Nhân vật
| id | Tên | Vai | Xưng / gọi | Tật nói |
| --- | --- | --- | --- | --- |
| hen | Hải Yến, 18 | Dân chạy cạn nhanh nhất đảo | tôi; em (Phong); con (ông Đèn, người lớn); chị (Mực, cuối truyện) | Câu cụt |
| khoi | Hải Phong, 24 | Anh, cả đảo tưởng đã chết | anh | Đùa trước khi nói chuyện buồn |
| den | Ông Đèn, 68 | Giữ tháp, nuôi Yến | ông – con | Đáp bằng việc nhà; nghễnh ngãng "Hả?" |
| kinh | Kình, 39 | Đội trưởng lính canh | tôi – cô | Ra lệnh hai ba chữ |
| tep | Xu, 19 | Thợ xuồng buồm; việc gì cũng tính tiền nên cả đảo gọi là Xu | tui – bà | Cái gì cũng định giá |
| muc | Bé Mực, 13 | Theo Yến xin học chạy | em – chị | Nói liền một hơi |
| nham | Thạch, 42 | Chồng Kình, đếm nhịp ở Cửa | tôi | Vừa nói vừa đếm |
| nhon, bay, utluom, tuluoi, bacan | Bác Nhơn, Chú Hậu, Út Quý, Ông Tư Lưới, Bà Gấm | phụ, đều có bản mẫu | | |

## Tranh
- Từ 24/12/2026 vẽ lại cả bộ bằng **Anima** trên máy Mac, miễn phí (`docs/quy-trinh/3-ve-anh.md` phần B); Codex để dành cho truyện khác. 12 nhân vật thiết kế lại cho đẹp và phân biệt nhau ngay: bộ chữ ở trường `anime` trong `characters/*/bible.json`. Ảnh gốc PNG ở `chapters/*/out/` **không lên git** (vẽ lại miễn phí); web dùng bản nén trong `public/truyen/chay-truoc-bien/`.
- Nhận người: Yến là **con gái**, tóc đuôi ngựa rất dài, khăn cam, áo kem cổ kín, đồng hồ tay trái (khăn đứt ngắn từ chương 9: phiên bản `khanngan`); Kình bím tóc dài, áo da xanh đen; Xu kính thợ trên trán, áo vá vàng mù tạt; ông Đèn áo mưa vàng đất, búi tóc bạc; Phong mắt xanh như Yến, một lọn tóc bạc.
- Đồ vật có bản mẫu (`props/`): `xe` = xuồng buồm nhỏ của Xu, buồm vá vàng cam; `xekinh` = xe lớn của Kình, buồm xanh đen. Nơi chốn (`places/`): `thap` hải đăng, `cua` hang bánh xe.
- Hay lệch, soát kỹ: đồng hồ ở tay **trái** Yến; Kình phải có quần tối và bím tóc dài; áo vá của Xu không có mũ trùm; đáy biển cạn thì không có nước biển; đế giày của Phong có chữ X khâu chỉ cam.

## Chương

| Số | Tên | Khung |
| --- | --- | --- |
| 1 | Chữ X trên bùn | 25 |
| 2 | Vạch Đỏ | 27 |
| 3 | Ngọn đèn đi ngược | 26 |
| 4 | Gió nước | 28 |
| 5 | Trễ một phút | 26 |
| 6 | Nó về nhà rồi | 26 |
| 7 | Năm mét | 30 |
| 8 | Cháo buổi sáng | 27 |
| 9 | Vạch nắng | 26 |
| 10 | Cả đảo đuổi theo | 26 |
| 11 | Tù và kêu thì chạy | 26 |
| 12 | Bảy phút | 26 |
| 13 | Chạy trước biển | 26 |
| 14 | Dậm ba cái | 28 |

## Việc còn dở
- Truyện đã đủ. Muốn đẹp hơn: vẽ lại các khung ghi "Còn yếu" trong `logs/cham-chay-truoc-bien/diem.md` (thay file ở `chapters/chNN/out/`, chạy `TRUYEN=chay-truoc-bien node tools/ve-anh/nen-anh.mjs`, rồi `npm run deploy`).

Điểm từng vòng: `logs/cham-chay-truoc-bien/diem.md`. Tóm tắt từng chương cho người đọc thử: `truyen/chay-truoc-bien/story/da-ke.json`.
