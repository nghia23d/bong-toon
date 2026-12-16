# Hổ Phải Thua (`ho-phai-thua`)
Thể loại: cổ trang Việt, triều đấu cung đình, có thú, có cú lật · Gói văn phong: `docs/the-loai/cung-dinh-viet.md` (mới: bảng màu sơn mài trên nét webtoon sạch) · Độ tuổi: 13+ · Trạng thái: xong chữ 10 chương, bản sửa CUỐI (vòng 3, 16/12/2026) theo danh sách chấm vòng 2; chấm thêm một lần là KHÓA CHỮ rồi vẽ (luật chủ dự án: tối đa 3 vòng); chưa vẽ bản mẫu nhân vật; chưa vẽ chương. Web: `src/data/ho-phai-thua.json` đang `draft: true`. Pitch gốc: `docs/y-tuong/2026-12-16-pitch.md` (#3).

## Một câu
Mùa xuân nào vua cũng xem voi đấu hổ, và hổ luôn phải thua vì voi là mệnh vua. Năm nay, ba mươi ngày trước lễ, Cẩm, cô gái nuôi hổ có cha bị chém sau trận đấu bốn năm trước, nhận mật lệnh từ chính nhà vua: hổ phải thắng.

## Cú lật
1. Phụ chính Đoàn Khiêm (người ký án cha Cẩm, người trộn lá vông vào thịt hổ) không phải phản diện: ông gài cho voi thắng để vua không có điềm mà thanh trừng cả triều; ông ký án theo lời khai do Nha Lễ đưa lên (ch8; ông không nhắc thái tử).
2. Kẻ vào Hổ Viên đêm trước trận năm xưa, lấy dao cắt vuốt, rạch cổ hổ con Mun là nhà vua, khi đó là thái tử. Lộ bằng câu lỡ lời, giọng tiếc nuối, "Tội nghiệp. Xích che cả vết dao." (9.16), nói khi xích còn che kín cổ Mun: Cẩm với ai cũng nói vết ở cổ Mun là "dây cũi cứa" (vì "Hổ có vết dao trước lễ, quản hổ tội chém.", 1.15). Việc thái tử năm ấy nay là vua chỉ nói ở lời dẫn 1.12, lúc còn vô hại. Vua không chối câu nào.
3. Bàn tay đeo chuỗi hạt đen tua vàng rải hạt độc vào cỏ của voi Bạch (ch3) là thái giám Lộc, người của vua (bốn năm trước là thái giám Nha Lễ, truyền lệnh cho Mạnh khai); người đọc nối được ở 8.9a (hồi ức mép tay áo, chóp tua, hai hạt đen); lộ công khai khi hắn ném pháo từ lầu vua ở ch10, vua không nhìn lại (10.20).
4. Kết: không bên nào thắng. Lệ cổ "trời không nói" (hết ba hồi trống mà voi và hổ không chạm nhau) mà ai cũng tưởng chuyện kể cho con nít.
Hướng nghi giả: Phụ chính (dao nằm ở nhà ông vì năm ấy ông coi Bộ Hình; lá vông của Nha Lễ; ký án; năm hổ thắng ông lên giữ ấn; gậy trúc có dây tua nâu vàng) và Nha Lễ ("Lệnh qua Nha Lễ!"), cả hai sống tới ch8; thêm hướng nhẹ Thừa (bóng trên tường lúc Lộc tới, 6.18, không giải). Bốn manh mối chỉ vua (dao do người của vua mang tới, Mun gầm, sẹo răng chỉ vệt nhạt ở 4.16, đoạn cuối roi trúc tua vàng ở 4.11) rải ra và đều có cách đọc vô tội lúc gieo; hai chuỗi hạt khác hẳn hình (trầm to thô không tua / đen nhỏ bóng có tua).
Chi tiết nhân quả, bảng luật / giờ / ai biết gì / vật chứng / manh mối, beat sheet: `truyen/ho-phai-thua/story/outline.md`.

## Chủ đề và giọng kể
- Thú không nói dối, người thì có. Thắng hay thua đều là ván của người khác; Cẩm tìm đường thứ ba và trả bằng chính móng vuốt cô đã giữ lại cho Mun, và bằng việc thả Mun đi.
- Giọng cổ trang Việt dễ đọc, câu ngắn; vai bình dân điểm giọng Huế (tui, rứa, răng, chi, mô, ni), tối đa một từ mỗi bong bóng.
- Chữ ký: đếm ngược "Còn N ngày"; "thanh máu" của Mun bằng hình (gầy, móng, xích); bàn tay ngửa → Mun nằm; "Thú không nói dối." / "Trời nói thì ai cãi được." / "Đi chậm thì về được."

## Nhân vật

| id | Tên | Vai trò | Xưng / gọi | Tật nói | Nhìn là nhận ra |
| --- | --- | --- | --- | --- | --- |
| `cam` | Cẩm | Con gái quản hổ, 17t | nô tì – Hoàng thượng / đại nhân, ngài; tôi – anh (Thừa); tôi – ông (Mạnh, ch7); mi (Mun) | Câu cộc 3–10 chữ; "Thú không nói dối." | Nhỏ, rắn, da cháy nắng; khăn vấn đỏ gạch quấn chặt; miếng da nâu ở cẳng tay TRÁI; áo ngũ thân đỏ gạch xắn tay; dao cha ở hông phải từ ch2 |
| `vua` | Hoàng thượng | Vua trẻ 21t, phản diện thật | trẫm – ngươi | Cười trước khi nói; khen rồi đe; "Trời nói thì ai cãi được." | Rất gầy, tái; môi cười mắt lạnh; khăn vấn vàng; tay trái giấu trong tay áo (sẹo răng); chuỗi trầm tay phải; đi đêm: áo xám chàm, roi trúc tua vàng |
| `phuchinh` | Phụ chính Đoàn Khiêm | Quan giữ ấn 60t | lão phu – ngươi; thần – Hoàng thượng | Chậm, con số, bóc hạt sen; "Đi chậm thì về được." | Cao khom; râu bạc dài tới ngực; áo tím Huế bổ tử hạc trắng; gậy trúc to mắt đốt (dây tua nâu vàng dưới cán: ghi trong `action_en` các khung có gậy, không ở bible) |
| `thua` | Thừa | Quản tượng 20t | tui – cô | Giọng Huế, liến thoắng; "Bạch là em tui." | To nhất truyện; khăn đầu chàm buông đuôi; áo cộc chàm không tay; móc voi ở thắt lưng; chuông đồng cổ tay phải; nhai mía |
| `mun` | Mun | Hổ đực 5t | (không thoại) | gừ / GRÀO | Sọc đen dày gần như đen tuyền; ba vạch đen trên trán; mắt TRÁI đục trắng; chóp tai phải sứt; xích cổ sắt (sẹo chéo cổ phải ở dưới) |
| `bach` | Bạch | Voi trắng đực | (không thoại) | khịt / PHỤT / RẦM | Da xám hồng lốm đốm kem; ngà ngắn khâu đồng; tai TRÁI rách có sẹo bỏng; chuông đồng dây đỏ |
| vai phụ | `loc` (thái giám Lộc, ta – ngươi, tay áo rộng che cổ tay chỉ nhắc ở 3.23, 6.5, 6.10, 10.10; chuỗi hạt đen nhỏ bóng tua vàng cổ tay trái lộ ở 3.23, 8.9a (chóp tua + hai hạt) và ch10), `caidoi` (cai đội Mạnh, ta – mi, râu rậm, áo lính nâu đỏ), `khamthien` (quan Khâm Thiên giám, ch10), `cha`, `linh`, `all` | | | | Không có bible; tả trong `action_en`; ghi ở `truyen.json → extra_speakers` |

## Thuật ngữ dùng trong thoại · Từ cấm
- Ngự Giang, Hổ Viên, Tượng Viên, Hổ Trường, lễ đấu xuân, trời thuận / trời không thuận / trời không nói, hồi trống, Khâm Thiên giám, Phụ chính, Nha Lễ, ấn, mật lệnh, lệnh bài, thái tử, tiên đế, quản hổ, quản tượng, cai đội, thái giám, cắt vuốt (18 móng), lá vông, hạt cà độc dược, pháo, cống, canh hai / canh ba / canh tư, giờ Dần, giờ Thìn, Thánh Tổ.
- Từ cấm (`glossary.json → _cam`): "cọp" → "hổ"; "bệ hạ" → "Hoàng thượng"; "Đông cung" → "thái tử"; "đồng hồ", "cảnh sát"; sáo ngữ cung đấu Trung (nương nương, bổn cung, thần thiếp); tên vua thật (Minh Mạng, Tự Đức); "Hổ Quyền" → "Hổ Trường".

## Luật thế giới đã chốt (chi tiết ở `world.json → rules`)
- Trận đấu xuân là điềm trời, ba hồi trống, Khâm Thiên giám đọc điềm trước triều; hổ thắng = voi chạy khỏi vòng (cả hai ở lời dẫn 1.11). Voi thắng: trời thuận, Phụ chính giữ ấn thêm một năm. Hổ thắng (voi chạy khỏi vòng): trời không thuận, vua được thay cả triều. Thắng hay thua, hổ đều chết; hổ thắng thì chính vua phải chém nó trước triều.
- Voi chạy khỏi vòng thì quản tượng bị chém.
- Hết ba hồi trống mà hai con không chạm nhau: trời không nói; hôm ấy không ai bị giết, hai con được thả về núi. Lệ không có đấu lại.
- Ba mươi ngày trước lễ hổ ăn nửa phần (thịt Nha Lễ), mười ngày cuối chỉ uống nước, sáng ngày đấu một bữa; còn 12 ngày cắt đủ 18 móng. Hổ có vết dao trước lễ thì quản hổ tội chém (1.15). Ném gì vào vòng lúc trống đánh là tội chém.
- Mỗi chương mở bằng "Còn N ngày"; đêm tính vào ngày trước nó; lễ giờ Thìn ngày đấu.

## Chương

| Số | Tên | Khung | Ảnh mới cần vẽ | Reuse | Khung không chữ | Khung chỉ lời dẫn | Ảnh đã vẽ |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | Mật lệnh | 25 | 23 | 2 | 7 | 6 | 0 |
| 2 | Nửa phần thịt | 25 | 24 | 1 | 7 | 2 | 0 |
| 3 | Lá vông | 24 | 22 | 2 | 8 | 3 | 0 |
| 4 | Chuỗi trầm | 25 | 24 | 1 | 8 | 0 | 0 |
| 5 | Voi sợ lửa | 25 | 23 | 2 | 11 | 2 | 0 |
| 6 | Mười tám móng | 24 | 23 | 1 | 9 | 1 | 0 |
| 7 | Cây trúc | 23 | 22 | 1 | 8 | 3 | 0 |
| 8 | Hạt sen | 25 | 23 | 2 | 7 | 1 | 0 |
| 9 | Vết dao | 24 | 22 | 2 | 8 | 2 | 0 |
| 10 | Ba hồi trống | 25 | 25 | 0 | 9 | 1 | 0 |

Tổng: 245 khung, 231 ảnh mới, 14 khung `reuse` (5,7%; mỗi nguồn một lần, không 2 reuse liền nhau; 1 reuse chéo chương là hồi ức `ch08-p21` ← `ch04-p11`). Khung không chữ: 81 (33,1%); thêm 21 khung chỉ lời dẫn → 102 khung không thoại (41,6%). Tối đa 2 người nói mỗi khung.

## Chấm điểm

| Vòng | Thoại | Logic | Ấn tượng | Twist | Dễ hiểu | Ghi chú |
| --- | --- | --- | --- | --- | --- | --- |
| 0 (tự chấm, khắt khe) | 8,4 | 8,3 | 8,6 | 8,3 | 8,7 | Người chấm độc lập dự kiến thấp hơn ~0,4 |
| 1 (Claude độc lập) | 8,4 | 7,8 | 8,8 | 7,3 | 8,2 | Đoán ra vua từ ch1–4; lỡ lời 9.16 chối được; vài bước tiện lợi. Danh sách sửa: `logs/cham-ho-phai-thua/v1/kq-claude.txt` |
| 2 (tự chấm sau sửa, khắt khe) | 8,8 | 8,8 | 8,9 | 8,5 | 8,8 | Rải lại manh mối chỉ vua (mỗi cái có cách đọc vô tội), thêm động cơ/vật chứng cho Phụ chính, hướng nghi Nha Lễ; lỡ lời khi xích còn che; vá đủ mục logic, thoại, dễ hiểu, khung khó vẽ |
| 2 (Claude độc lập) | 8,6 | 8,2 | 8,9 | 7,7 | 8,6 | Vẫn chắc vua từ ch4 (sẹo cả khung 4.16, roi tua vàng) và ch8 nói thẳng "thái tử, nay là vua". Danh sách sửa: `logs/cham-ho-phai-thua/v2/kq-claude.txt` |
| 3 (tự chấm sau sửa cuối, khắt khe) | 8,7 | 8,6 | 8,9 | 8,3 | 8,8 | Bỏ "thái tử" khỏi ch8 (lời khai, danh sách "qua Nha Lễ"), chuyển sự thật vua = thái tử lên lời dẫn 1.12; 4.16 chỉ vệt nhạt; roi chỉ đoạn cuối, gậy Phụ chính có dây tua (mồi công bằng cho "cây trúc có tua"); hai chuỗi hạt khác hình; luật vết dao 1.15; bữa sáng ngày đấu; Thừa theo Bạch về núi; tách lời Phụ chính ch8. 29 ảnh tên mới. Chờ chấm vòng cuối rồi khóa chữ |

## File dữ liệu
`truyen/ho-phai-thua/`: `truyen.json`, `world.json`, `glossary.json`, `characters/{cam,vua,phuchinh,thua,mun,bach}/bible.json + voice.json`, `story/outline.md`, `chapters/ch01..ch10/script.json`. Web: `src/data/ho-phai-thua.json`. Gói vẽ: `tools/ve-anh/goi/cung-dinh-viet.mjs`.

## Việc còn dở
- Chấm lần cuối, sau đó KHÓA CHỮ và vẽ (không sửa vòng nữa). Ảnh đổi ở vòng 2 mang đuôi `b`; vòng 3 lên một chữ (`16c`…) hoặc thêm `b`; khung chèn `09a` ở ch8. Vòng 3 đổi/thêm 29 ảnh: ch2 25b; ch3 01b 07b 23b; ch4 11c 14b 15c 16c 19b 23c; ch5 15b; ch6 03b 11b 15b 18b; ch7 15b; ch8 05b 09a; ch9 13b 15c 16c; ch10 01c 09c 10b 12c 19b 20b 21b 22b.
- Vẽ thử 8 khung để chốt gói `cung-dinh-viet` (AI dễ trôi sang trang phục / mái nhà Trung: soát kỹ áo ngũ thân, khăn vấn, mái Huế); vẽ bản mẫu 6 nhân vật, nhất là Mun (ba vạch trán, mắt trái đục, tai phải sứt) và Bạch (tai trái sẹo bỏng).
- Vẽ xong: đối chiếu `x`/`y` bong bóng theo tranh thật.
- Rủi ro đã biết: 10.12: Mun chồm lên chân tường, hai chân sau còn trên cát, chỉ một bàn chân trước móc qua mép tường (Cẩm cúi ra mép); sẹo răng 4.16 chỉ vệt nhạt trong bóng (AI dễ vẽ quá rõ: soát), 9.20 cận cả khung vết trắng đậm; dây tua nâu vàng ở gậy Phụ chính và hai chuỗi hạt khác hình phải soát từng khung; ch10 không có reuse nên tốn ảnh nhất.
