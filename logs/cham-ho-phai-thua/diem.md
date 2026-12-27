# Nhật ký chấm và sửa: ho-phai-thua

Chuyển từ thẻ truyện ngày 22/12/2026. Chỉ để tra lại, không phải hướng dẫn.

## Chấm điểm

| Vòng | Thoại | Logic | Ấn tượng | Twist | Dễ hiểu | Ghi chú |
| --- | --- | --- | --- | --- | --- | --- |
| 0 (tự chấm, khắt khe) | 8,4 | 8,3 | 8,6 | 8,3 | 8,7 | Người chấm độc lập dự kiến thấp hơn ~0,4 |
| 1 (Claude độc lập) | 8,4 | 7,8 | 8,8 | 7,3 | 8,2 | Đoán ra vua từ ch1–4; lỡ lời 9.16 chối được; vài bước tiện lợi. Danh sách sửa: `logs/cham-ho-phai-thua/v1/kq-claude.txt` |
| 2 (tự chấm sau sửa, khắt khe) | 8,8 | 8,8 | 8,9 | 8,5 | 8,8 | Rải lại manh mối chỉ vua (mỗi cái có cách đọc vô tội), thêm động cơ/vật chứng cho Phụ chính, hướng nghi Nha Lễ; lỡ lời khi xích còn che; vá đủ mục logic, thoại, dễ hiểu, khung khó vẽ |
| 2 (Claude độc lập) | 8,6 | 8,2 | 8,9 | 7,7 | 8,6 | Vẫn chắc vua từ ch4 (sẹo cả khung 4.16, roi tua vàng) và ch8 nói thẳng "thái tử, nay là vua". Danh sách sửa: `logs/cham-ho-phai-thua/v2/kq-claude.txt` |
| 3 (tự chấm sau sửa cuối, khắt khe) | 8,7 | 8,6 | 8,9 | 8,3 | 8,8 | Bỏ "thái tử" khỏi ch8 (lời khai, danh sách "qua Nha Lễ"), chuyển sự thật vua = thái tử lên lời dẫn 1.12; 4.16 chỉ vệt nhạt; roi chỉ đoạn cuối, gậy Phụ chính có dây tua (mồi công bằng cho "cây trúc có tua"); hai chuỗi hạt khác hình; luật vết dao 1.15; bữa sáng ngày đấu; Thừa theo Bạch về núi; tách lời Phụ chính ch8. 29 ảnh tên mới. Chờ chấm vòng cuối rồi khóa chữ |

## Việc còn dở
- Chấm lần cuối, sau đó KHÓA CHỮ và vẽ (không sửa vòng nữa). Ảnh đổi ở vòng 2 mang đuôi `b`; vòng 3 lên một chữ (`16c`…) hoặc thêm `b`; khung chèn `09a` ở ch8. Vòng 3 đổi/thêm 29 ảnh: ch2 25b; ch3 01b 07b 23b; ch4 11c 14b 15c 16c 19b 23c; ch5 15b; ch6 03b 11b 15b 18b; ch7 15b; ch8 05b 09a; ch9 13b 15c 16c; ch10 01c 09c 10b 12c 19b 20b 21b 22b.
- Vẽ thử 8 khung để chốt gói `cung-dinh-viet` (AI dễ trôi sang trang phục / mái nhà Trung: soát kỹ áo ngũ thân, khăn vấn, mái Huế); vẽ bản mẫu 6 nhân vật, nhất là Mun (ba vạch trán, mắt trái đục, tai phải sứt) và Bạch (tai trái sẹo bỏng).
- Vẽ xong: đối chiếu `x`/`y` bong bóng theo tranh thật.
- Rủi ro đã biết: 10.12: Mun chồm lên chân tường, hai chân sau còn trên cát, chỉ một bàn chân trước móc qua mép tường (Cẩm cúi ra mép); sẹo răng 4.16 chỉ vệt nhạt trong bóng (AI dễ vẽ quá rõ: soát), 9.20 cận cả khung vết trắng đậm; dây tua nâu vàng ở gậy Phụ chính và hai chuỗi hạt khác hình phải soát từng khung; ch10 không có reuse nên tốn ảnh nhất.

## Chương

| Số | Tên | Khung | Ảnh mới cần vẽ | Reuse | Khung không chữ | Khung chỉ lời dẫn |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | Mật lệnh | 25 | 23 | 2 | 7 | 6 |
| 2 | Nửa phần thịt | 25 | 24 | 1 | 7 | 2 |
| 3 | Lá vông | 24 | 22 | 2 | 8 | 3 |
| 4 | Chuỗi trầm | 25 | 24 | 1 | 8 | 0 |
| 5 | Voi sợ lửa | 25 | 23 | 2 | 11 | 2 |
| 6 | Mười tám móng | 24 | 23 | 1 | 9 | 1 |
| 7 | Cây trúc | 23 | 22 | 1 | 8 | 3 |
| 8 | Hạt sen | 25 | 23 | 2 | 7 | 1 |
| 9 | Vết dao | 24 | 22 | 2 | 8 | 2 |
| 10 | Ba hồi trống | 25 | 25 | 0 | 9 | 1 |

Tổng: 245 khung, 231 ảnh mới, 14 khung `reuse` (5,7%; mỗi nguồn một lần, không 2 reuse liền nhau; 1 reuse chéo chương là hồi ức `ch08-p21` ← `ch04-p11`). Khung không chữ: 81 (33,1%); thêm 21 khung chỉ lời dẫn → 102 khung không thoại (41,6%). Tối đa 2 người nói mỗi khung.

## Mở nốt các chương cuối · 24/12
Người đọc lạ (mỗi vòng người mới, chỉ xem trang trên điện thoại và mấy câu "đã kể"), điểm: dễ hiểu / thoại / tranh / muốn đọc tiếp.

| Chương | Vòng 1 (bản cũ) | Vòng 2 | Vòng 3 |
| --- | --- | --- | --- |
| 7 | 6 / 6,5 / 7 / 8 | 6,5 / 7 / 7,5 / 8 | **7 / 7 / 8 / 8,5** |
| 8 | 4,5 / 6 / 7,5 / 6,5 | 5,5 / 6,5 / 7,5 / 7 | **7 / 7,5 / 7,5 / 8** |
| 9 | 5 / 6,5 / 5,5 / 7,5 | 7 / 7,5 / 7,5 / 8,5 | **8 / 8 / 7,5 / 8,5** |
| 10 | 6,5 / 7,5 / 6,5 / 7,5 | 7,5 / 7,5 / 6 / 6,5 | **7,5 / 7,5 / 6,5 / 6,5** |

- Chữ: viết lại lời thoại theo từng câu người đọc phải đọc hai lần, giữ nguyên cốt truyện. Sau vòng 3 còn sửa thêm 14 câu, không chấm lại (đủ ba vòng).
- Tranh vá tay, không vẽ lại: áo vua ở ch9 khung 16, 20, 21 từ vàng về màu tối như 15; mắt trái đục của Mun ở ch4 khung 11; ch8 khung 21 lấy cả mặt vua để khỏi lẫn với Lộc; thêm khung `ch08-p17b` (cắt từ `ch08-p10`).
- Còn yếu: ch10 khung 10 Bạch không có Thừa trên lưng, khung 18 Cẩm chỉ ngang chứ không chỉ lên lầu vua; ch9 khung 19 Mun ngồi ngoài song.

## Kéo mọi cột lên từ 8 · 27/12
Mốc của Nghĩa: cột nào cũng từ 8. Mỗi vòng một người đọc lạ mới, chỉ xem trang trên điện thoại. Điểm: dễ hiểu / thoại / tranh / muốn đọc tiếp (chương cuối: cái kết).

| Chương | Vòng 1 | Các vòng giữa | Vòng cuối |
| --- | --- | --- | --- |
| 1 | 6,5 / 7,5 / 7,5 / 8 | 7,5/8/8,5/8,5; 7,5/8/8/8,5 | **8 / 8 / 8,5 / 8,5** |
| 2 | 7,5 / 7,5 / 8 / 8 | 7,5/8/8/8; 7,5/8/8/8; 7,5/8/8/8 | **8,5 / 8 / 8 / 8** |
| 3 | 6 / 7 / 7,5 / 8 | 7,5/8,5/7,5/8 | **8 / 8 / 8 / 8,5** |
| 4 | 6,5 / 7 / 7 / 8 | 6,5/7,5/7,5/8; 7,5/8/7,5/8 | **8 / 8 / 8 / 8** |
| 5 | 7 / 7,5 / 7 / 8,5 | 8/8/7/8 | **8 / 8 / 8 / 8,5** |
| 6 | 6 / 6 / 7,5 / 8 | 7,5/7,5/7,5/8; 6,5/7,5/7,5/8,5 | **8,5 / 8 / 8 / 8,5** |
| 7 | 7 / 7 / 7 / 8 | 7,5/7,5/7,5/8; 7,5/7/8/8,5; 7/7/8,5/8 | **8 / 8 / 8,5 / 8,5** |
| 8 | 7 / 7,5 / 8 / 8 | 6,5/7,5/7/8; 7,5/8/8/8; 7,5/8/7,5/8; 7,5/7,5/7,5/8; 6,5/7/8/8 | **8 / 8 / 8 / 8,5** |
| 9 | 7 / 7,5 / 8 / 8,5 | – | **8,5 / 8 / 8 / 9** |
| 10 | 7 / 7,5 / 7 / 6,5 | 7,5/7,5/8/7,5; 7,5/8/7/7,5; 7,5/7,5/7,5/7; 7/8/7/7; 7,5/8/7,5/8; 7/7,5/7/7,5; 8/8/7,5/8,5 | **8,5 / 8 / 7 / 8** |

- Chữ: mỗi câu người đọc phải đọc lại đều viết lại cho nối thẳng câu trước. Chương 8 bỏ một mạch (vì sao không tố móng cũ) và gộp vào chuyện lá vông. Chương 10 nói rõ vì sao vua trộm dao và có khung cho thấy sẹo răng trên tay vua.
- Tranh: vá bằng klein trên máy rồi dán đúng chỗ (gậy tự đứng, chuỗi hạt vua, cổng sân đấu cùng một kiểu, bỏ lầu và trống thừa phía đối diện, bỏ người thừa).
- Còn yếu: áo tối của vua lúc trơn lúc có hoa văn; mắt đục của Mun khó thấy ở khung nhỏ.

### 27/12/2026: chương 10 chấm lại (dễ hiểu / thoại / tranh / cái kết)

8,5 / 8 / 7 / 8 → 8 / 7,5 / 8 / 7,5 → 8,5 / 8 / 7,5 / 8 → **8 / 8 / 7,5 / 7,5**

- Cũi trong rừng đã đủ bốn mặt, có mái (23d). Dấu răng trên tay vua vẽ lại hai lần (20h), bỏ hạt sen trên tay Phụ chính lúc bắt người (19c). Hai chỗ này sửa sau vòng cuối, **chưa chấm lại**.
- Còn yếu: kết hơi nhanh, vua chỉ thua bằng một câu; mắt đục của Mun khó thấy ở khung nhỏ.

### 28/12/2026: chương 10, sửa đoạn vua lộ tội (dễ hiểu / thoại / tranh / cái kết)

7,5 / 7,5 / 7,5 / 8 → 7,5 / 8 / 6,5 / 7,5 → 8 / 8 / 6,5 / 7,5 → 7,5 / 8 / 7,5 / 8 → 8,5 / 8 / 7,5 / 8 → 8 / 8 / 7,5 / 8 → **8,5 / 8 / 7,5 / 8**

- Đoạn vua lộ tội giờ có cảnh nhớ lại từng bước: lẻn vào trộm dao, Mun cắn tay, vung dao, cha Cẩm cầm máu cho Mun. Kết không còn vội.
- Khung Mun cắn vẽ rộng ra cho thấy rõ là hổ con và hai câu thoại sửa sau vòng cuối, **chưa chấm lại**.
- Tranh vẫn 7,5: mỗi vòng người đọc chê một chỗ nhỏ khác nhau.
