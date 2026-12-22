# Hương Cuối (`huong-cuoi`)
Thể loại: ngôn tình hiện đại, bí ẩn nhẹ, có cú lật · Gói văn phong: `docs/the-loai/ngon-tinh-hien-dai.md` · Độ tuổi: 16+ · Trạng thái: trọn bộ 10 chương, đã vẽ đủ và lên web.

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

| Số | Tên | Khung |
| --- | --- | --- |
| 1 | Tin nhắn lúc 23 giờ 11 | 25 |
| 2 | Mùi tuyết tùng | 24 |
| 3 | Đàn hương của mẹ | 24 |
| 4 | Bàn cạnh cửa sổ | 25 |
| 5 | Số đó là của tôi | 25 |
| 6 | Hương giữa | 23 |
| 7 | Người thứ ba | 24 |
| 8 | Trà hoa cúc | 23 |
| 9 | Ngăn thứ bảy | 25 |
| 10 | Hương cuối | 24 |

## File dữ liệu
- `truyen/huong-cuoi/truyen.json` (slug, gói, vai phụ), `world.json` (nơi chốn, đồ vật, luật, lịch), `glossary.json`.
- `truyen/huong-cuoi/characters/{van,luc,giang,man}/bible.json` + `voice.json` (có `want`, `fear`, `flaw`, `color`).
- `truyen/huong-cuoi/story/outline.md` (chuỗi nhân quả, bảng manh mối, beat sheet).
- `truyen/huong-cuoi/chapters/ch01..ch10/script.json`.
- Gói: `docs/the-loai/ngon-tinh-hien-dai.md`, `tools/ve-anh/goi/ngon-tinh-hien-dai.mjs`.

## Việc còn dở
- Không có việc bắt buộc. Muốn đẹp hơn: vẽ riêng khung 10.08 (phòng họp, cả bàn quay nhìn Giang) và 10.19 (qua vai Vãn mặc vest ô liu).

Điểm và nhật ký sửa từng vòng: `logs/cham-huong-cuoi/diem.md`. Khung còn thiếu: `node tools/ve-anh/con-thieu.mjs`.
