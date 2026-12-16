# Hương Cuối (`huong-cuoi`)
Thể loại: ngôn tình hiện đại, bí ẩn nhẹ, có cú lật · Gói văn phong: `docs/the-loai/ngon-tinh-hien-dai.md` · Độ tuổi: 16+ · Trạng thái: đã lên web 10 chương, vẽ đủ mọi khung; 16/12/2026 chấm tranh + sửa 1 vòng; agent Claude chấm lại (khắt khe) 8,0/10 tổng, ch2–10 7,8–8,5, đã dời 6 bong bóng che mặt; ảnh nhỏ chương chọn tay (`thumb`) cho ch1, ch6, ch10. **Còn nợ (cần credit Codex):** ảnh bìa riêng (đang tạm dùng khung đầu ch1: `TRUYEN=huong-cuoi node tools/ve-anh/ve-bia.mjs --bia --main=van,luc,giang,man`), vẽ lại ch7 khung 10 (áo khoác Lục nâu, phải xám than), tuỳ chọn vẽ lại ch10 khung 8 và 19 (đang dùng crop).

## Một câu
Mất trí nhớ bốn tháng sau cú ngã, điều hương sư Tô Vãn được một số lạ nhắn tin dẫn đường mỗi đêm lúc 23:11; cô tin đó là vị chủ tịch lạnh lùng Lục Cảnh Thâm, nhưng người nhắn là chính cô của trước cú ngã.

## Chủ đề và giọng kể
- Ký ức mất được, điều mình thật lòng chọn thì ở lại, như hương cuối của chai nước hoa. Tin chính mình trước khi tin câu chuyện người khác kể về mình.
- Giọng bản dịch ngôn tình: thanh lịch, hơi kịch, câu ngắn dễ hiểu. Ngầu ở cảnh đối đầu, mỗi chương một nhịp hài (thường là Mạn, hoặc Lục hắt xì vì hoa).
- Bẻ sáo ngữ: mất trí nhớ được giải bằng kế hoạch của chính nữ chính; chủ tịch "lạnh" vì không bao giờ nói dối và đang giữ lời hứa; hôn phu dịu dàng là kẻ kiểm soát; "bạch nguyệt quang" có thật, và đó là Vãn.

## Nhân vật

| id | Tên | Vai trò | Xưng / gọi | Tật nói | Nhìn là nhận ra |
| --- | --- | --- | --- | --- | --- |
| `van` | Tô Vãn | Điều hương sư 26t, chủ Vãn Hương, mất trí nhớ 4 tháng | tôi – anh (Lục, tới ch8), em – anh (Giang; Lục từ ch9), chị – em (Mạn) | Nội tâm tả người bằng mùi; ngửi người công khai; "Mùi không biết nói dối." | Tóc bob lệch màu đồng, que thử mùi giắt tai trái, vòng chỉ đỏ có lọ thủy tinh, tàn nhang, màu ô liu |
| `luc` | Lục Cảnh Thâm | Chủ tịch Lục Thị 31t, giữ khoản nợ của Vãn Hương | tôi – cô, "Tô tiểu thư" (lỡ "Vãn" ở ch2, ch6); anh – em từ ch9; gọi thẳng "Giang Dật" | Cực ngắn; không bao giờ nói dối, không được nói thì im; "Tôi không nói dối cô." (2 lần) | Rất cao, măng tô xám than, đồng hồ nhựa đen rẻ tiền tay trái, tay phải băng (vết mảnh chai), dị ứng hoa |
| `giang` | Giang Dật | Hôn phu 29t, giám đốc tài chính Vãn Hương, phản diện | anh – em, "Vãn Vãn"; "Lục tổng" | Dài, mềm, "nhé", "ngoan", "anh chỉ lo cho em"; luôn mời trà; đẩy gọng kính khi nói dối; xếp thẳng đồ | Tóc nâu mật ong gợn sóng, kính tròn gọng vàng, cardigan kem, bình trà sứ kem |
| `man` | Hạ Tiểu Mạn | Thợ học việc 22t, như em gái của Vãn | em – chị; "Lục tổng" / "ông chủ tịch mặt lạnh" | Nhanh, ồn, đoán mọi chuyện theo tiểu thuyết và đoán sai; "Trong truyện người ta toàn thế!" | Nhỏ người, hai búi tóc đầu nhuộm tím, hoodie tím rộng, tai nghe trắng, ly trà sữa khoai môn |
| `nguoila` | (người nhắn tin) | Số lạ lúc 23:11; thật ra là tin hẹn giờ của chính Vãn | tôi – cô | Câu mệnh lệnh ngắn, tả người bằng mùi, không bao giờ hỏi hay trả lời câu hỏi | Không có bản vẽ (chỉ là bong bóng tin nhắn) |
| vai phụ | `me` (mẹ Vãn, hồi ức), `bacsi`, `letan`, `khach` (ông Hà, Hoa Thịnh) | | | | Không có bible; ghi trong `truyen.json → extra_speakers` |

## Thuật ngữ dùng trong thoại · Từ cấm
- Vãn Hương (nhà hương của mẹ Vãn), Lục Thị (tập đoàn họ Lục), Hoa Thịnh (bên muốn mua Vãn Hương), Hải Thành (thành phố).
- đàn hương (tủ gỗ nhiều tầng đựng lọ tinh dầu), hương đầu / hương giữa / hương cuối, que thử mùi, tuyết tùng, họp hội đồng, tin hẹn giờ.
- Từ cấm (`glossary.json → _cam`): "tổng tài" → "Lục tổng"; "đàn organ" → "đàn hương"; "nốt hương" → "hương đầu/giữa/cuối"; "giấy thử" → "que thử mùi".

## Luật thế giới đã chốt (chi tiết ở `world.json → rules`)
- Tin lạ là 9 tin hẹn giờ Vãn soạn trên máy cũ của Lục (sim tên Công ty Lục Thị) 3 ngày trước tiệc; gửi lúc 23:11 mỗi đêm từ đêm sau tiệc, trừ khi cô nhập mã hủy. Máy giấu trong ngăn thứ bảy của đàn hương, khóa số 2311.
- Người nhắn không bao giờ hỏi, không trả lời câu hỏi, không biết gì sau cú ngã; chỉ nói điều Vãn của quá khứ đoán trước được.
- 2311 = sinh nhật mẹ (23/11), mọi mật mã của Vãn. Điện thoại Vãn mở bằng vân tay. Giang không biết số này.
- Giang mang trà hoa cúc "trước khi ngủ" khoảng 23 giờ; trong trà có thuốc ngủ từ tháng Mười.
- Lục không bao giờ nói dối; chỉ hứa hai điều: không nói hai người là gì của nhau, không nói ai cầm máy.
- Lịch: ngày 0 Chủ nhật (tiệc, ngã) → ngày 9 thứ Ba (họp 10 giờ, tin cuối 23:11).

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

## File dữ liệu
- `truyen/huong-cuoi/truyen.json` (slug, gói, vai phụ), `world.json` (nơi chốn, đồ vật, luật, lịch), `glossary.json`.
- `truyen/huong-cuoi/characters/{van,luc,giang,man}/bible.json` + `voice.json` (có `want`, `fear`, `flaw`, `color`).
- `truyen/huong-cuoi/story/outline.md` (chuỗi nhân quả, bảng manh mối, beat sheet).
- `truyen/huong-cuoi/chapters/ch01..ch10/script.json`.
- Gói: `docs/the-loai/ngon-tinh-hien-dai.md`, `tools/ve-anh/goi/ngon-tinh-hien-dai.mjs`.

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
