# Nhật ký chấm và sửa: muoi-ngay-huu-thu

Chuyển từ thẻ truyện ngày 22/12/2026. Chỉ để tra lại, không phải hướng dẫn.

## Chấm điểm (vòng 0–3 Codex CLI; từ vòng 4 agent Claude mới chấm, Codex chỉ vẽ; Claude tự chấm trước từ vòng 2)

| Vòng | Thoại | Logic | Ấn tượng | Twist | Dễ hiểu | Claude tự chấm (thoại/logic/ấn tượng/twist/dễ hiểu) |
| --- | --- | --- | --- | --- | --- | --- |
| 0 (bản gốc) | 7,5 | 6 | 7 | 6,5 | (lỗi chạy) | 8 / 8,5 / 8,5 / 8,5 / – |
| 1 | 7,5 | 6 | 7,5 | 7 | 7 | (chưa tự chấm) |
| 2 | 8 | 7,4 | 8,2 | 8 | 8,5 | 8 / 8 / 8 / 7,5 / 8 |
| 3 | hết credit | hết credit | hết credit | hết credit | 8 | 8,5 / 8,3 / 8,3 / 8 / 8,7 |
| 4 (agent Claude mới chấm, `v4/kq-claude.txt`) | 8,0 | 7,8 | 8,3 | 7,6 | 8,2 | |
| 5 (agent Claude mới chấm, `v5/kq-claude.txt`) | 8,5 | 8,1 | 8,5 | 7,9 | 8,5 | 8,7 / 8,8 / 8,6 / 8,6 / 8,8 |
| 6 (agent Claude mới chấm, `v6/kq-claude.txt`) | 8,8 | 8,4 | 8,7 | 8,1 | 8,9 | 8,9 / 8,9 / 8,7 / 8,6 / 9,0 |
| 7 (agent Claude mới chấm, `v7/kq-claude.txt`) | 8,9 | 8,6 | 8,8 | 8,3 | 9,0 | 9,1 / 9,1 / 9,0 / 9,1 / 9,2 |
| 8 (agent Claude mới chấm, `v8/kq-claude.txt`) | 9,0 | 8,7 | 8,9 | 8,4 | 9,0 | 9,0 / 8,9 / 8,9 / 8,6 / 9,1 |
| 9 (chưa chấm) | | | | | | 9,0 / 9,0 / 8,9 / 8,7 / 9,1 |

Log: `logs/cham-muoi-ngay-huu-thu/v1..v4/`.

Vòng 5 đã sửa theo `v4/kq-claude.txt`: mùi lê tách khỏi Thôi (hắn cố ý ướp thư hoa lê; thuốc ho của hắn là thuốc đen), ngoại phạm giả cho Thôi (ch3 ngồi với Diễn lúc thư tới, ch5 chấm tranh tới canh ba), bỏ dòng nghi phèn chua ở ch1, manh mối mới là nét bút (bản đồ ch6 = thư Nhạn); Thượng cung coi giữ bức tranh nói từ ch1; Diễn nghi Phúc vì gấu áo dính bùn (thấy ở ch5, nói ở ch9), áy náy "Lão chết vì ta"; Diễn chặn Thôi mang bức giả đi; cảnh đổi tranh và Phúc rình có khung hình ở ch9; Thượng cung hỏi Tiên đã bóc bức nào; mẹ chồng bao che ở ch3; chứng cứ ch10 tách ra, nhiều khung không lời.

Vòng 7 sửa theo `v6/kq-claude.txt`, vòng 8 theo `v7/kq-claude.txt`, vòng 9 theo `v8/kq-claude.txt` (tóm tắt ở cuối `outline.md`). Vòng 9 đã làm cả các mục phụ còn nợ (2.22 thư Nhạn không chỉ Vạn Bảo, 6.13 "Nó đã nói với ta rồi.", 1.19 tách "Quan không được bắt", Lục Thiếu doãn thành người giúp thứ hai). Còn có thể chưa đạt 9: twist (người đọc tinh vẫn nghi Thôi vì hắn ho, tới tận nơi sau khi thư dừng); ch10 dài nhất (29 khung); 1.5 chưa nói Thôi biết Thượng cung vắng.

## Việc còn dở
- Nạp credit Codex rồi chấm lại vòng 4 (script ở `logs/cham-muoi-ngay-huu-thu/`, thư mục vN; file kết quả tên `kq-*.txt`, khác tên file đầu vào); sửa tới khi cả năm điểm > 9.
- Vẽ bản mẫu 5 nhân vật (`default.png`); Tiên thêm `tiec`, `dem`, `tho`; Diễn thêm `quan`. Thượng cung Hạ, Phúc, chủ hiệu, lão bán giấy chỉ tả trong `action_en`.
- Vẽ thử 8 khung cho gói `ngon-tinh-co-trang` rồi mới vẽ chương.
- Vẽ xong: soát `x`/`y` bong bóng và vùng `crop` của 43 khung reuse theo tranh thật.
- Thư từ hiện bằng `narr` trong ngoặc kép; nếu web có kiểu bong bóng "thư" riêng thì đổi sau.
- Bìa: chọn `--main=tien` (đã ghi `truyen.json → main`).
- Bỏ `draft` khi có tranh chương 1.

## Chương

| Số | Tên | Khung | Ảnh mới cần vẽ | Reuse | Khung không chữ | Khung chỉ lời dẫn |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | Hưu thư trong tiệc | 26 | 21 | 5 | 7 | 3 |
| 2 | Mùi lê | 24 | 20 | 4 | 8 | 4 |
| 3 | Hiệu cầm đồ Vạn Bảo | 25 | 21 | 4 | 7 | 4 |
| 4 | Ngăn kéo thứ ba | 25 | 21 | 4 | 10 | 3 |
| 5 | Lớp giấy thứ hai | 24 | 22 | 2 | 10 | 3 |
| 6 | Con dấu | 24 | 20 | 4 | 7 | 2 |
| 7 | Tờ tự thú | 24 | 19 | 5 | 8 | 1 |
| 8 | Bến Tây | 25 | 20 | 5 | 10 | 1 |
| 9 | Người viết thư | 25 | 21 | 4 | 7 | 0 |
| 10 | Ngày thứ mười | 29 | 23 | 6 | 8 | 1 |

Tổng: 251 khung, 208 ảnh mới, 43 khung `reuse` (17,1%; mỗi ảnh nguồn dùng lại 1 lần, không 2 reuse liền nhau; 2 reuse chéo chương là hồi tưởng ch8 ← `ch04-p07a`, `ch07-p12`). Khung không chữ (không bong bóng nào): 82 (32,7%); thêm 22 khung chỉ có lời dẫn → 104 khung không thoại (41,4%).

Sửa vòng 5 so với commit trước (chưa ảnh nào được vẽ): thêm `ch09-p23c` (ảnh `23c`, mắt Phúc rình), `ch09-p14a`, `ch10-p01a` (reuse); bỏ `ch02-p11a`, `ch10-p09`, `ch09-p10`, `ch09-p16` (2 cái sau là reuse); đổi tên ảnh `ch02 06b`, `ch03 21b 22b`, `ch05 02b`, `ch06 16b`, `ch07 11b`, `ch08 19c 20b`, `ch09 14b 23b`; `ch09-p09`, `ch09-p12` trở lại ảnh gốc `09`, `12`. Tổng ảnh mới 209 → 208. Vòng 6 đổi tên ảnh `ch03 11b`, `ch06 03c` (thay 03b: Tiên tập bóc giấy), `ch08 20c` (thay 20b), `ch09 01b`, `ch10 15b`; không thêm, không bớt khung. Vòng 7: bỏ `ch06-p10`, `ch06-p11` (gộp vào `ch06-p09a`, ảnh `09b`); `ch08-p20` thành reuse của `ch07-p12` (bỏ ảnh `20c`); thêm khung reuse `ch06-p02b`, `ch08-p05a`; thêm ảnh mới `ch08 20d` (`ch08-p20a`), `ch09 19b` (`ch09-p19a`, gấu áo Phúc), `ch10 21b` (`ch10-p21a`, Tiên vá lớp trong); đổi tên ảnh `ch07 20b`, `ch09 23d`, `ch10 22b` (hồi ức tiệm họ Khúc). Tổng ảnh mới giữ 208. Vòng 8: bỏ `ch08-p05a` (reuse), `ch09-p22a` (ảnh `22c`, tay Phúc run); thêm `ch10-p23a` (khung hôn im, giữ ảnh `23`), `ch10-p23` đổi thành khung đối mặt ảnh `23b`; đổi tên ảnh `ch05 10b`, `ch09 23e` (chỉ ánh đèn khe cửa), `ch09 24b` (Đông Qua ngoài song cửa), `ch10 16e 16d 03c 08b` (16d: toàn cảnh cả sảnh nín thở; 03c: mảnh giấy trong vệt nắng; 08b: mảnh dấu nhạn cạnh văn tự giả); chuyển chỗ `ch09-p06a` lên trước `ch09-p06`, `ch08-p17a/20a/20/19/18` theo thứ tự mới. Tổng ảnh mới giữ 208. Vòng 9 (lượt chữ cuối trước khi vẽ): bỏ `ch09-p23c` (ảnh `23e` khe cửa), `ch10-p25` (reuse thư trong cung), `ch08-p06` (gộp vào `ch08-p05`, ảnh `05b`); `ch05-p05` từ reuse thành ảnh mới `05` (Lục nói nhỏ với Tiên, dời lên trước `ch05-p04`); thêm reuse `ch01-p18b` (← `ch01-p18a`), `ch09-p22a` (← `ch09-p22`), `ch10-p18a` (← `ch10-p15`, Lục trả tờ tự thú), `ch10-p23b` (← `ch10-p23`, Diễn trả lời ba thước); thêm ảnh mới `ch10 26` (`ch10-p26`, khung kết hai nửa hưu thư giữa cánh lê). Đổi tên ảnh do đổi hình: `ch01 07c`; `ch02 04b 06c 07b 09b` (nền Họa viện: bát lê chưng → chén thuốc ho đen), `ch02 17b`; `ch07 10b` (đường vá chéo), `ch07 20c` (phong thư trao cho người phủ Kinh Triệu); `ch08 03b 08b 09b 12b 14b 22b 23b`; `ch09 01c 08b 09b 11b 12b 14c 21b 23e 24c`; `ch10 01c 04c 08c 15c 16f 17b 20b 21c 21d 22c 24b`. Tổng ảnh mới giữ 208.

## Mở nốt các chương cuối · 24/12
Người đọc lạ (mỗi vòng người mới, chỉ xem trang trên điện thoại và mấy câu "đã kể"), điểm: dễ hiểu / thoại / tranh / muốn đọc tiếp.

| Chương | Vòng 1 (bản cũ) | Vòng 2 | Vòng 3 |
| --- | --- | --- | --- |
| 6 | 5 / 7 / 6,5 / 7,5 | 7 / 7 / 8 / 8 | **8,5 / 8 / 8,5 / 8** |
| 7 | 5,5 / 6,5 / 7 / 8 | 8 / 8,5 / 8 / 8,5 | **8 / 8,5 / 8 / 9** |
| 8 | 6,5 / 7 / 8 / 8 | 7,5 / 7,5 / 8 / 8,5 | **7,5 / 8 / 8,5 / 8,5** |
| 9 | 5 / 6,5 / 6,5 / 7,5 | 7 / 7,5 / 7,5 / 8,5 | **7,5 / 7,5 / 8 / 8,5** |
| 10 | 5,5 / 6,5 / 6 / 5,5 | 7 / 7,5 / 7,5 / 4,5 | **7,5 / 8 / 8 / 8** |

- Chữ: viết lại lời thoại theo từng câu người đọc phải đọc hai lần, giữ nguyên cốt truyện. Sau vòng 3 còn sửa thêm 22 câu, không chấm lại (đủ ba vòng). Điểm cuối của chương 10 ở vòng 1, 2 thấp vì web lúc đó còn báo có chương 11.
- Tranh vá tay, không vẽ lại: ch7 khung 15 bỏ bàn tay thừa; ch8 khung 17 bỏ mẩu giấy trên búi tóc; ch9 khung 08b bỏ dấu ấn, khung cuối vẽ rõ ba vết rạch; ch10 khung 11 dấu son bên trái rõ, bên phải nhòe, khung 16 Thượng cung đúng tóc bạc áo xanh, khung 21 bỏ dấu son, khung 26 hưu thư rách đôi.
- Còn yếu: trời trong sảnh ch10 lúc tím lúc xanh, trâm của Tiên lúc một bên lúc hai bên.

## Kéo mọi cột lên từ 8 · 27/12
Mốc của Nghĩa: cột nào cũng từ 8. Mỗi vòng một người đọc lạ mới, chỉ xem trang trên điện thoại. Điểm: dễ hiểu / thoại / tranh / muốn đọc tiếp (chương cuối: cái kết).

| Chương | Vòng 1 | Các vòng giữa | Vòng cuối |
| --- | --- | --- | --- |
| 1 | 6,5 / 7 / 8 / 8 | 7/7,5/8/8; 7,5/7,5/8/8,5; 7/7,5/8/8; 7,5/8/8,5/8,5 | **8 / 8 / 8 / 8,5** |
| 2 | 6 / 7 / 7 / 8 | 7,5/8,5/8,5/8,5; 7,5/8/8,5/8,5; 7,5/8/8,5/8,5; 7,5/8/8,5/8,5; 7,5/8/8/8,5; 7,5/8,5/8,5/8,5 | **8 / 8,5 / 8,5 / 8,5** |
| 3 | 6 / 7,5 / 7,5 / 8 | 7/7,5/7,5/8,5; 7,5/8/8,5/8,5; 7/7,5/8/8,5 | **8 / 8 / 8 / 8,5** |
| 4 | 7 / 8 / 7 / 8,5 | 7/8/7,5/9; 7,5/8/8/8,5; 8,5/8,5/7,5/9; 8,5/8,5/7,5/9 | **8,5 / 8,5 / 8,5 / 9** |
| 5 | 6 / 7 / 7,5 / 8,5 | 7,5/8/7,5/9; 7/7,5/8/8,5 | **8,5 / 8 / 8 / 8,5** |
| 6 | (24/12) | – | **8 / 8 / 8 / 8,5** |
| 7 | (24/12) | – | **8 / 8,5 / 8 / 9** |
| 8 | 6 / 7,5 / 8 / 8 | 7/7,5/8/8,5; 7,5/7,5/8/8,5; 7,5/7,5/8/8,5; 8/7,5/8/8,5 | **8 / 8 / 8 / 9** |
| 9 | (24/12) | – | **7 / 7,5 / 8 / 8** |
| 10 | 7,5 / 7,5 / 8 / 8 | 7,5/8/8/8 | **8 / 8,5 / 8 / 8,5** |

- Chữ: luật hưu thư nói gọn (đủ mười ngày mới có hiệu lực), chương 2 bỏ hai khung lạc mạch, chương 3 thêm khung chủ hiệu cầm đồ, chương 9 giải thích mẹo lão bán giấy.
- Tranh: chữ viết tay ở chương 4 khung 7a vẽ lại thành hàng dọc (các lá thư khác chưa vẽ lại); vá chi tiết sai bằng klein trên máy.
- Còn yếu: vài tờ giấy xa vẫn chỉ là nét giả chữ; trâm của Tiên lúc một bên lúc hai bên.

### 27/12/2026: chương 9 chấm lại (dễ hiểu / thoại / tranh / muốn đọc tiếp)

8 / 8 / 7,5 / 9 → 7,5 / 7,5 / 7,5 / 9 → 7,5 / 8 / 7,5 / 9 → **7,5 / 7,5 / 8 / 8,5**

- Vẽ lại mặt Tiên ở khung 1, 4, 11, 22 cho dịu; cảnh hồi tưởng 3a ngả màu cũ; tranh từ đường thấy rõ vết rạch và có thêm khung cận (25); khung 14a thấy cuộn tranh chìa ra.
- Sáu câu bị chê ở vòng cuối (mẹo "thư vừa viết", lão bán giấy, Phúc) đã viết lại, **chưa chấm lại**.

### 28/12/2026: chương 9, sửa đoạn đối chất (dễ hiểu / thoại / tranh / muốn đọc tiếp)

8 / 7,5 / 8 / 8,5 → 8 / 8 / 7,5 / 8,5 → 8 / 8 / 7,5 / 8,5 → 8 / 7,5 / 7,5 / 8,5 → 8 / 7,5 / 7,5 / 8,5 → 8 / 8 / 7,5 / 8,5 → **7,5 / 8 / 7,5 / 8,5**

- Cột dễ hiểu 7,5 vì hai câu (mẹo "thư vừa viết xong", Phúc nói dối về lão bán giấy). Đã viết lại sau vòng cuối, **chưa chấm lại**.
- Tranh vẫn 7,5: mỗi vòng người đọc chê một chỗ nhỏ khác nhau.

### 29/12/2026: người đọc thật chê chương 1, 2 chán, khó hiểu, chân vẽ sai

Cột: dễ hiểu / thoại / tranh / muốn đọc tiếp. Mỗi vòng một người đọc mới.

- Chương 1: bản cũ 6,5 / 7 / 7 / 7,5 → 6 / 6,5 / 7,5 / 6,5 → 7 / 7,5 / 8 / 8 → **8,5 / 8 / 8 / 8,5**
- Chương 2: bản cũ 7 / 7,5 / 7 / 8 → 6 / 6,5 / 6,5 / 7,5 → 6,5 / 7,5 / 8 / 7,5 → **8 / 8,5 / 8 / 8,5**

Đã sửa:
- Mở đầu bằng Tiên, ai vào cảnh mới hiện thẻ tên người đó. Bỏ chữ nghề khó ("bồi", "thư thành"), giải thích "hưu thư" ngay khung đóng dấu.
- Tiên biết cãi lại ở mọi cảnh. Bỏ khung thừa: chương 1 còn 22, chương 2 còn 19.
- Dáng Bùi Diễn kéo dài 9–10 đầu, hai bàn chân chỉ hai hướng: nén phần dưới thắt lưng, cắt ngang trên bàn chân (chương 1 khung 18, chương 2 khung 11, 12, 14).
- Tờ hưu thư ở cảnh đêm chương 1 trước là giấy trắng, nay có chữ và dấu đỏ.
- Câu cuối chương trên web không lặp lại câu vừa đọc.
- Chương 3–10: thay câu khó, bỏ 12 khung trùng ý, vá lỗ hổng (đêm trước tiệc Diễn ôm tranh đi đâu, món nợ từ đâu, vì sao dọa lão bán giấy, minh oan cho Thôi Nhạn).
- Chương 3: 7,5 / 8 / 8 / 8,5 → **8,5 / 8 / 8,5 / 8,5** · Chương 6: **8,5 / 8 / 8,5 / 8** · Chương 10: **8 / 8 / 8 / 8,5**
- Chương 9: 7,5 / 7,5 / 7,5 / 8,5 → 7,5 / 7,5 / 8 / 8,5 → 8 / 7,5 / 8 / 8,5 (đã sửa thêm sáu câu) · Chương 5: 7,5 / 7,5 / 8 / 8,5 (đã sửa thêm bốn câu)

## 29/12, vòng cuối của lần viết lại (dễ hiểu / thoại / tranh / muốn đọc tiếp, người đọc mới mỗi lượt)
- Chương 4: 8,5 / 8 / 8,5 / 9 (sửa thêm ba câu sau đó).
- Chương 5: 8 / 7,5 / 7,5 / 8,5. Đã sửa hai câu; hai khung lệch đạo cụ (đèn của Thôi, Tiên đang quỳ thành đứng) chờ Codex vẽ lại rồi chấm lần nữa.
- Chương 7: 8 / 8,5 / 8 / 9 (sau đó in bản đồ lên tờ giấy nhàu, thêm lời nhắc bản đồ để chương 8 có chỗ bám).
- Chương 8: 7,5 / 7,5 / 8 / 8,5 → 8 / 8 / 7,5 / 8,5 → 8,5 / 8 / 8 / 8,5.
- Chương 9: 8 / 7,5 / 8 / 8,5 → 8 / 8 / 8,5 / 9.
- Bài học: chỗ người đọc khựng nhiều nhất là manh mối dùng ở chương sau mà chương trước chưa hề cho thấy, và câu gộp hai ý bằng "cũng vậy". Lông mày đậm xếch làm nữ chính trông dữ: sửa tại chỗ bằng cách xoá mày cũ, vẽ mày thon, khỏi vẽ lại cả khung.
- Chương 5 (29/12): vẽ lại khung 8 (Tiên quỳ, tay không) và 21 (Thôi xách đèn, đưa dải giấy vàng), lấy đúng con dấu trên hưu thư ghép sang dải giấy: 8,5 / 8,5 / 7,5 / 8,5 → 8,5 / 8 / 7,5 / 8,5. Cột tranh còn vướng: khung 16–18 sáng như ban ngày giữa đêm, ba chữ "Ta tin nàng" mà vẽ hai cột dài. Vòng 3: 8,5 / 8 / 7,5 / 8,5 (mày Tiên dày, xếch ở khung 12, 17). Tô mày thon theo đa giác, thêm mảng đêm cho khung 16–18: 8,5 / 8 / 8 / 8,5.
