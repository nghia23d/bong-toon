# Nhật ký chấm và sửa: huong-cuoi

Chuyển từ thẻ truyện ngày 22/12/2026. Chỉ để tra lại, không phải hướng dẫn.

## Vòng chấm
Codex CLI, chế độ chỉ đọc, đọc bản in thoại gọn. Logic gồm cả độ công bằng của cú lật.

| Vòng | Dàn ý (logic / twist) | Logic | Twist | Thoại | Người đọc mới đoán ra người nhắn |
| --- | --- | --- | --- | --- | --- |
| 0 (dàn ý) | 5 / 7 | | | | |
| ch1–5 | | | | 8 | |
| 1 (cả bộ) | | 5 | 6 | 7,5 | ch6 |
| 2 | | 6,5 | 7 | 8 | ch3 (do lộ "2311") |
| 3 | | 7,5 | 7,5 | 8 | ch7, và vẫn thấy bất ngờ |
| 4 (sau vòng cải thiện) | | 8 | 8 | 8,5 | (không chạy lượt người mới) |

Vòng cải thiện (trước vòng 4): Giang có "bằng chứng" giả ở ch7 (biết tin đêm thứ Năm "vỏ cam đắng"), được giải ở ch8 (sổ công thức trên bàn ăn ch6, mép xếp thẳng theo tật của Giang; Vãn ghi lời giải vào sổ ở ch4); ngăn kéo có ổ điện; bản nháp giải thích tiếng rè và vì sao Lục phải chờ; đánh dấu ngày; 16 khung chuyển thành khung im; `x` của khung `reuse` tính lại từ vị trí người nói trong ảnh gốc qua vùng cắt.
Sau vòng 4 đã sửa nhỏ theo góp ý (chưa chấm lại). Còn lại: mồi nhử Giang vẫn bị Codex chê "còn yếu"; người đọc tinh có thể đoán sớm từ chữ "mẹ" và tiếng rè (manh mối cố ý). Logic và twist 8, chưa tới 8,5.
Góp ý bỏ qua có lý do: "Số đó là của tôi" (ch5) giữ nguyên vì là mồi nhử đúng nghĩa đen, đúng luật Lục không nói dối; "Tôi không nói dối cô" giữ cả 2 lần (ch2, ch7) vì là câu gieo và câu trả; tin cuối của Vãn gửi chính mình giữ "cô" để khớp giọng người nhắn.

## Việc còn dở
- Vẽ thử 8 khung cho gói `ngon-tinh-hien-dai` (2 A, 2 B, 1 C, 1 D, 1 E, 1 nhóm), chỉnh STYLE rồi mới vẽ chương.
- Vẽ bản mẫu 4 nhân vật (`default.png`; Vãn thêm `benhvien`, `tiec`, `hop`). Mẹ Vãn chỉ xuất hiện 2 khung hồi ức, tả trong `action_en`.
- Bong bóng `sms`: web đang thêm kiểu này. Kịch bản đặt tin nhắn ở y 30–62 (giữa khung, xếp chồng), không theo dải trên/dưới; x < 50 là tin nhận (trái, xám), x ≥ 50 là tin gửi (phải, xanh). Ch9 cố ý đổi các tin cũ sang bên phải (người gửi là `van`): đó là cú lật bằng hình.
- Khung điện thoại dùng chung ảnh: `ch01-p19` (máy của Vãn ban đêm), `ch06-p05` (ban ngày), `ch09-p08` (máy cũ). Vẽ kỹ 3 ảnh này.
- Khung không thoại 38% (ch7, ch8 thấp nhất: 33%).
- Tạo `src/data/huong-cuoi.js` và thêm vào `STORIES` khi có tranh.

## Chấm của Claude (16/12/2026, sau khi vẽ chương 1–8)

Cốt truyện + logic 8,5 · thoại 8,5 · móc cuối chương 8,5. Manh mối công bằng, twist ch9 tự hiện bằng chính các tin đã gửi. Sửa: 9.4 bỏ câu lặp của Giang. Soát vẽ chương 1–8: sửa khoảng 20 bong bóng sai người nói, 3 vùng cắt reuse trượt sang Vãn (ch3), thay ảnh điện thoại bệnh viện bằng ảnh ở nhà (3.18) cho mọi cảnh nhắn tin từ ch4.

## Chấm tranh của Claude (16/12/2026, bản đã lên web)

Nhất quán nhân vật 8,5 (mặt, tóc, băng trán, vòng chỉ đỏ của Vãn giữ đúng) · nét và màu 8,5 · sạch 8,5 · **kể chuyện bằng hình 5,5** → tổng khoảng **6,5/10**, dưới chuẩn 8. Lý do: 44% khung là reuse, 12 ảnh dùng ≥3 lần; chương 9 có 8/25 khung cùng một ảnh tay cầm điện thoại (9.08), 9.02–9.03 trùng nhau. Đang sửa: viết lại ~50 khung reuse thành khung vẽ mới (giữ cốt, thoại), vẽ bằng `DOI=1`, rồi Codex chấm lại tranh.

## Chấm tranh từng chương (Codex, lưới ảnh chụp 390px + bản mẫu nhân vật)

| Chương | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Codex vòng 1 (16/12) | 8 | 6,5 | 7 | 7,5 | 7 | 7 | 7 | 8 | 7 | 7 |
| Claude tự chấm sau sửa | 8 | 8 | 8 | 8 | 8,5 | 8 | 8 | 8,5 | 8 | 8 |
| Codex vòng 2 | chưa chạy: hết credit Codex lúc 13:50 16/12 | | | | | | | | | |

Đã sửa sau vòng 1:
- Vẽ lại 11 ảnh (`DOI=1`): 2.22 (bút còn chạm giấy, chấp nhận vì mặt đã rõ do dự), 3.02 (kệ vơi một nửa), 3.20 (Vãn quay đầu nghe tiếng rè, thay reuse), 4.22 (thay reuse trùng 4.21), 5.03 (lễ tân áp ống nghe, thay reuse), 5.05 (điện thoại ngửa màn hình), 5.07 (Lục ngước lên, thay reuse), 5.25 (tay Giang, không còn vòng chỉ đỏ), 7.22 (tay Vãn, trước bị vẽ tay áo tím), 7.23 và 8.22 (thấy mặt màn hình, không phải lưng máy).
- Không vẽ được vì hết credit, dùng cách khác: 10.08 (bản cũ thành phòng bệnh) → reuse cắt từ 10.01 (phòng họp, Giang đứng đầu bàn); 10.19 (Vãn bên mép mặc áo bệnh viện, băng trán) → `19c.png` = 19 cắt bỏ mép trái, 10.21 cắt lại từ 19c.
- Cắt lại reuse: 2.19, 2.24, 6.09, 6.15, 7.06, 8.09 (rồi gộp thoại 8.09 vào 8.08, bỏ khung 8.09 vì liền khung reuse 8.10). Đổi chỗ 2.12 ↔ 2.13 để không có 2 reuse liền nhau (Lục lỡ lời → cụp mắt → Vãn bắt được chữ "vẫn").
- Dời bong bóng: 5.05, 6.03 (đổi bên cho đúng người nói), 6.15, 7.01 (lộ điện thoại), 7.23, 9.24 (lộ điện thoại trong túi), 10.23 (không che mặt Vãn), 2.19.
- Góp ý bỏ qua có lý do: 4.14 (Mạn có áp điện thoại, ly trà đổ ở góc), 5.22, 9.24 (Codex nhìn sót), 9.22 (hôn thay vì tựa trán: đúng mạch, sửa mô tả), các lỗi "lời dẫn bị cắt mép trái" ở 1.06, 1.11, 9.13 là do nhãn số dán đè lên lưới (lưới mới để số ở dải riêng).
- Khi có credit: (1) chạy Codex chấm lại 10 chương (prompt `p.txt` thêm câu "đây là bản đã sửa"); (2) nếu muốn đẹp hơn, vẽ riêng 10.08 (phòng họp, cả bàn quay nhìn Giang, ông Hà lùi ghế, bút ghi âm tiền cảnh; ghi rõ "NOT a hospital") và 10.19 (qua vai Vãn mặc vest ô liu, Lục nắm hai tay cô, sẹo hồng trên mu tay phải).

## Chương

| Số | Tên | Khung | Ảnh vẽ | Reuse |
| --- | --- | --- | --- | --- |
| 1 | Tin nhắn lúc 23 giờ 11 | 25 | 20 | 5 |
| 2 | Mùi tuyết tùng | 24 | 18 | 6 |
| 3 | Đàn hương của mẹ | 24 | 20 | 4 |
| 4 | Bàn cạnh cửa sổ | 25 | 22 | 3 |
| 5 | Số đó là của tôi | 25 | 23 | 2 |
| 6 | Hương giữa | 23 | 17 | 6 |
| 7 | Người thứ ba | 24 | 18 | 6 |
| 8 | Trà hoa cúc | 23 | 19 | 4 |
| 9 | Ngăn thứ bảy | 25 | 23 | 2 |
| 10 | Hương cuối | 24 | 17 | 7 |

Tổng: 242 khung, 197 khung vẽ, 45 khung `reuse` (18,6%, mỗi ảnh nguồn dùng lại tối đa 1 lần, không có 2 khung reuse liền nhau; trước 16/12: 109 khung, 44%). Điểm chữ chấm cho cả bộ, xem "Vòng chấm".
