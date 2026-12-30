# Ngày Mai Có Án (`ngay-mai-co-an`)
Thể loại: trinh thám hiện đại Việt · Gói văn phong: `docs/the-loai/trinh-tham-ga-dem.md` · 16+ · 10 chương, kịch bản đủ · Trạng thái: trọn bộ, đăng đủ 29/12/2026.

> Thẻ này lộ hết cốt truyện. **Đừng kể nội dung trong chat với Nghĩa**: Nghĩa muốn tự đọc.

## Một câu
Cậu trực quầy đồ thất lạc ở nhà ga cứ nhận được vật chứng của những vụ án mà hôm sau mới xảy ra.

## Nguồn duy nhất
Chuyện thật, luật "phòng tập", lịch từng ngày, ai biết gì tới chương nào, manh mối gieo ở đâu trả ở đâu: `truyen/ngay-mai-co-an/story/outline.md`. Đọc file đó trước khi sửa chương nào. Lời đã chốt nằm trong `chapters/*/script.json`; chỗ nào hai bên khác nhau thì theo `script.json`.

## Nhân vật
| id | Tên | Vai | Xưng / gọi | Tật nói |
| --- | --- | --- | --- | --- |
| an | Kỳ An, 24 | Trực quầy | tôi – cô / anh; con – ông / bác | Ngắn, lễ phép. "Đồ vật không nói dối." |
| uyen | Bảo Trâm, 26 | Trung úy điều tra | tôi – anh | Thẳng, dọa còng |
| tho | Ông Ngọ, 62 | Trưởng quầy | ông – con | "Từ tốn thôi." |
| khai | Khải, 34 | Đạo diễn nhà hát | tôi – cậu | Trả lời nửa câu |
| yen | Kỳ Phương, 25 (gọi "chị Phương") | Chị của An, chỉ trong khung nhớ lại | chị – nhóc | Cười to |
| loa | Mỏ Cam | Con nhồng | | Nhại đúng câu, đúng giọng |
| bach, hung, diem, le | Bác Rạng, Hưng, Diễm, bà hàng vải | vụ 1 (chương 1–3) | | |
| vinh, thu, phuc, hanh | Ông Vinh, vợ ông Vinh, Toàn, cô thư ký | vụ 2 (chương 4–5) | | |
| loc, nha | Ông Bửu, Nhã | vụ 3 (chương 6–8) | | |

Tên đổi ngày 30/12/2026, id giữ như cũ (mô tả tranh `action_en` vẫn gọi theo id). Ba vai bà hàng vải, vợ ông Vinh, cô thư ký không có tên riêng. Đồng hồ thì nói "chạy nhanh bốn phút", không nói "chạy sớm". Chữ trên các trang sổ tay (chương 2, 3, 4, 5, 6) nằm ở `so-tay.json`, đổi tên thì sửa cả ở đó.

## Tranh
- Codex vẽ, hai khung chung một ảnh: `TRUYEN=ngay-mai-co-an node tools/ve-anh/ghep-cap.mjs <chương>` gợi ý cặp, `TRUYEN=ngay-mai-co-an bash tools/ve-anh/ve-cap.sh <chương> "05+16 07+08"` vẽ. Ảnh gốc PNG ở `chapters/*/out/` không lên git.
- **Đồng hồ là manh mối.** Bảo máy vẽ mặt đồng hồ trống, rồi đặt kim và số bằng `tools/ve-anh/ghep-kim.py` theo `kim.json`. Khung nào có trường `kim` trong script thì bắt buộc ghép. Khung khác mà tự mọc ra đồng hồ thì vẽ lại hoặc xoá.
- An mặc áo ga xanh; chương 4–5 mặc `khach` (áo khoác xanh đêm, khăn kem). Tháo găng thì khung có ghi.
- Hay lệch, soát kỹ: kính tròn quấn dây xanh ở **hai** bản lề, chỉ một tròng nứt chữ Y; thẻ trắng buộc chỉ **đỏ** (riêng gói cuối chương 8 chỉ **đen**); dây đồng hồ ông Ngọ có đúng một mắt xích nhạt; hung thủ nào cũng đeo đồng hồ dây đen ở cổ tay **trái**; chương 4–5 ai ngồi ghế nào.

## Chương
| Số | Tên | Khung |
| --- | --- | --- |
| 1 | Cặp kính nứt | 30 |
| 2 | Cái thang ướt | 24 |
| 3 | Ba cặp kính | 25 |
| 4 | Ghế 17 | 26 |
| 5 | Người vắng mặt | 25 |
| 6 | Căn phòng giống hệt | 25 |
| 7 | Hạ màn | 26 |
| 8 | Sớm bốn phút | 25 |
| 9 | Ngày mai tới lượt tôi | 26 |
| 10 | Người nhận | 31 |

## Làm tiếp một chương
1. Còn thiếu tranh nào: `node tools/ve-anh/con-thieu.mjs`. Vẽ theo cặp, soi từng ảnh theo mục "Hay lệch".
2. Ghép kim: `TRUYEN=ngay-mai-co-an .may-ve/venv/bin/python tools/ve-anh/ghep-kim.py`.
3. `TRUYEN=ngay-mai-co-an node tools/ve-anh/doc-thu.mjs <chương>` rồi xem `to-1.jpg`: bong bóng có che mặt, che manh mối không, chỉnh `x`, `y` trong `script.json`.
4. Chấm theo `docs/quy-trinh/5-cham-diem.md`, ghi điểm vào `logs/cham-ngay-mai-co-an/diem.md`, viết tóm tắt chương vào `story/da-ke.json`.
5. Tăng `ra` thêm 1, `npm run deploy`.
