# Thuê Anh Xin Lỗi Em (`thue-anh-xin-loi-em`)
Thể loại: tình cảm, đời thường, hài · Gói văn phong: `docs/the-loai/ngon-tinh-pho-nui.md` · 16+ · 10 chương, kịch bản đủ · Trạng thái: đang đăng (`ra` trong `src/data/thue-anh-xin-loi-em.json` = số chương đã mở).

## Một câu
Mười thứ Năm, một khách giấu tên trả tiền cho Ngôn tới cổng xanh xin lỗi Khuê. Lần nào cô cũng nói "chưa đúng"; anh không biết khách chính là cô, còn món nợ là của mình.

## Nguồn duy nhất
Chuyện thật, luật của tiệm, lịch mười một thứ Năm, ai biết gì tới chương nào: `truyen/thue-anh-xin-loi-em/story/outline.md`. Đọc file đó trước khi sửa chương nào.

## Nhân vật
| id | Tên | Vai | Xưng / gọi | Tật nói |
| --- | --- | --- | --- | --- |
| ngan | Mộc Khuê (gọi Khuê), 27 | Thợ lên dây đàn, sau cổng xanh | tôi – anh; em – anh (từ lời xin lỗi ở chương 10) | Nói ngắn, chê thẳng "Chưa đúng." |
| tin | Hoài Ngôn (gọi Ngôn), 29 | Chủ tiệm Nói Hộ | tôi – cô / Khuê | Đọc thẻ thì trơn, nói lời mình thì vấp. Ý nghĩ xưng "mình" (Khuê xưng "tôi") |
| dieu | Bà Diệu, 58 | Má Ngôn, cô giáo nhạc về hưu | má – con | Nhắn chồng qua con, "Để từ từ." |
| lam | Ông Lâm, 62 | Ba Ngôn, trồng cúc | ba – con | "Ờ." |
| quan | Quân, 31 | Người yêu cũ của Khuê | tôi | Câu nào cũng bỏ lửng |
| bagac, barau, ongtho | Bà gác cửa nhà hát, bà bán rau, ông thợ già | phụ, đều có bản mẫu | | |
| tinnho, dieuxua, lamxua | Ngôn 12 tuổi, ba má mười bảy năm trước | chỉ trong khung nhớ lại | | |

## Tranh
- Codex vẽ (`docs/quy-trinh/3-ve-anh.md`), hai khung chung một ảnh: `node tools/ve-anh/ghep-cap.mjs <chương>` gợi ý cặp, `bash tools/ve-anh/ve-cap.sh <chương> "05+16 07+08"` vẽ. Ảnh gốc PNG ở `chapters/*/out/` **không lên git** (nặng); web dùng bản nén trong `public/truyen/thue-anh-xin-loi-em/`.
- Quần áo từng chương có tờ mẫu riêng: `characters/<id>/<tên bộ>.png`. Khung nào ghi `version` nào thì công cụ tự lấy tờ đó.
- **Cây anh đào trước cổng đổi theo mùa**, ảnh nơi chốn khai trong `theo_chuong` của `world.json`: chương 1 vài lá vàng, chương 2 tới đêm Noel đầu chương 6 trơ cành, từ chiều 31/12 (chương 6, khung 09) hoa nở. Trước mốc đó không được có hoa hồng, cánh hoa hồng.
- **Cổng mở thêm từng chút mỗi chương.** Chương 1–2 chỉ hở một bàn tay, Khuê luôn ở trong, Ngôn luôn ở ngoài, tới chương 6 Ngôn mới bước qua.
- Hay lệch, soát kỹ: âm thoa cầm ở tay thì không còn đeo ở cổ; mực tím chỉ ở ngón cái, ngón trỏ tay **phải** Ngôn; miếng vá đỏ ở **cả hai** khuỷu tay áo (từ chương 4); điện thoại Khuê lưng đỏ mận, của Ngôn lưng xám; nốt ruồi dưới đuôi mắt trái Khuê; bím tóc vắt vai trái.

## Chương

| Số | Tên | Khung |
| --- | --- | --- |
| 1 | Em không cần ai. | 26 |
| 2 | Em khó quá. | 25 |
| 3 | Cái gì em cũng nghe ra. | 27 |
| 4 | Ở cạnh em, anh phải nói nhỏ. | 26 |
| 5 | (Câu này để sau) | 28 |
| 6 | Em hợp ở một mình hơn. | 29 |
| 7 | Đừng đi tìm anh. | 28 |
| 8 | Rồi em cũng quên thôi. | 30 |
| 9 | Em không có lỗi gì. | 35 |
| 10 | Đây là lời thật lòng của anh. | 42 |

## Làm tiếp một chương
1. Còn thiếu tranh nào: `node tools/ve-anh/con-thieu.mjs`. Vẽ theo cặp như trên, soi từng ảnh theo mục "Hay lệch".
2. `TRUYEN=thue-anh-xin-loi-em node tools/ve-anh/doc-thu.mjs <chương>` rồi xem `to-1.jpg`: bong bóng có che mặt không, chỉnh `x`, `y` trong `script.json`.
3. Chấm theo `docs/quy-trinh/5-cham-diem.md`, ghi điểm vào `logs/cham-thue-anh-xin-loi-em/diem.md`, viết tóm tắt chương vào `story/da-ke.json`.
4. Tăng `ra` thêm 1, `npm run deploy`.

Điểm từng vòng: `logs/cham-thue-anh-xin-loi-em/diem.md`.
