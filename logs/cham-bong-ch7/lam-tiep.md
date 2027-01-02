# Tạm dừng 02/01/2027 13:20 (Nghĩa chuyển sang VPS). Đọc mục này trước, phần dưới là ghi chú cũ

Máy vẽ đã tắt. Bật lại: `rm .may-ve/DUNG`, rồi chạy dòng `nohup caffeinate ...` ở đầu `tools/ve-anh/hang-ve.sh`. Hàng vẽ có hai gói ưu tiên `00-01-sua-a` (ch8: 06, 26b; ch10: 14, 18, 26, 30, 30b) và `00-02-sua-b` (ch9: 10, 23, 25, 30).

Điểm từng vòng ở `diem.md`. Script sửa tranh: `~/do-luu-claude/20270101/b7` (v7m, v8k, v9k, v10k là mới nhất).

- **Ch7**: chữ, bong bóng, đọc tiếp đã đạt (8,5 / 8,5 trở lên / 9). Tranh 16 người đọc gần như ai cũng 7,5, chưa tới mốc 8. Bản cuối (có dải gót chân 20a, dải cận mắt 19a, khung Shiro vung hái 20b) CHƯA ai chấm.
- **Ch8**: chữ đạt. Tranh 7 và 7,5; đã sửa áo trơn, giày Rin, ông lão (13) sau lần chấm đó. Còn thay 06 (cổng ván dọc) và 26b (hai thầy trò nhìn từ sau lưng) khi vẽ xong, rồi `rap-gon.py 8`, chấm lại.
- **Ch9**: vòng 2 là 7,5 / 8 / 8 và 8,5 / 7 / 8,5. Đã chuẩn bị m_14b (Shiro chém đứt diều, khung mới), m_27b, m_33 trong thư mục b7/anh-ch9, chưa chép vào va. Lời cần đổi ghi ở `ch9-loi.md` cạnh file này.
- **Ch10**: vòng 1 là 7,5 / 8 / 8 / 6,5 / 8,5. Lời đã sửa theo người đọc, tranh 02 09 10 13 15 23 27 34 36 đã thay. Còn 14, 18, 26, 30, 30b chờ vẽ, rồi thêm dòng 30b vào bảng dat. Đạt thì bỏ `ra` trong src/data/ke-muon-bong.json, status "Trọn bộ".

# Kẻ Mượn Bóng: chỗ làm tiếp (dừng 01/01/2027, 16:00)

Mốc đăng: lời thoại, bong bóng ≥ 8,5; dễ hiểu, tranh, đọc tiếp ≥ 8, lấy điểm thấp hơn của hai người đọc mới. Chưa chương nào trong 7–10 đạt nên `ra` vẫn là 6. Điểm từng vòng ở `diem.md`.

Máy vẽ tự chạy tiếp khi không ai đụng máy 5 phút. Ảnh ra ở `.may-ve/ve-lai/anNN/chNN-<khung>-h<hạt>.png`, bảng đặt bóng ở `.may-ve/ve-lai/dat/ke-muon-bong-chNN.txt`, ảnh đã sửa tay ở `.may-ve/ve-lai/va/`.

| Chương | Còn lại |
|---|---|
| 7 | chọn ảnh mới cho 19, 19a, 19b (hạt 191–193) → sáng da, chép vào `va` → `rap-gon.py 7` → xem lại → hai người đọc mới. Chữ và các khung khác đã sửa xong sau vòng 3 |
| 8 | chữ đã đủ mốc. Chọn ảnh mới: 03, 05, 13, 15, 21 (hạt 171+), 14, 25, 26b (hạt 181+) → ráp → chấm lại, chỉ còn cột tranh |
| 9 | thiếu 04 (hạt 121+) và 32; đã ráp và xem hết phần còn lại |
| 10 | thiếu 04, 06, 10, 12, 16b, 17, 25, 28, 29 (hạt 111+, khung 25 hạt 121+). Xong thì bỏ `ra`, để trạng thái trọn bộ |

Sau đó: các truyện khác đã xếp hàng vẽ sẵn (Hải Tặc, Sói, Trứng, Hát, Lạc, Té).
