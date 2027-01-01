# 1a. Làm truyện nhanh và chuẩn

Đọc khi: sắp làm một truyện mới, đọc trước cả `1-truyen-moi.md`. File đó nói **làm gì**, trang này nói **chốt gì trước** để khỏi làm lại.

Rút từ Dấu Giày Dưới Đáy Biển (14 chương, vẽ bằng máy Mac, 12/2026). Số liệu chốt khi xong cả 14 chương.

## 1. Tiền công đã mất ở đâu

388 khung tốn 1.583 bản vẽ, trung bình 4,1 bản một khung, 31 giờ máy, cộng 317 lượt sửa bằng klein (10 giờ). Có khung 24 bản. Chương 4 chấm 7 lượt.

Bằng chứng là chốt trước có tác dụng:

| | Chương 4 | Chương 11 | Chương 12 | Chương 13 | Chương 14 |
| --- | --- | --- | --- | --- | --- |
| Bản vẽ một khung | 4,1 | 5,6 | 2,4 | 1,5 | 1,7 |
| Lượt chấm | 7 | 3 | 2 | 1 | 1 |

Ba chương cuối khác các chương trước ở ba việc, đều làm **trước khi vẽ**: người lạ đọc bản chữ, đọc lại từng lời tả rồi chạy `soat-prompt.py`, dùng thẻ cố định cho người và đồ vật. Chương 13 lên web một tiếng sau chương 12, dù máy vẫn vẽ chen việc khác.

| Chốt muộn cái gì | Hậu quả | Lần sau |
| --- | --- | --- |
| **Lời tả gốc của nhân vật** không khớp tờ mẫu. Ông Đèn ghi "mũi to đỏ, má nhăn" trong khi tờ mẫu mũi nhỏ, má phẳng | Khung có ông tốn 6,5 bản, khung không có ông 4,0. Vá mặt từng khung suốt mười chương | Cửa 3: vẽ thử ba dáng **chỉ bằng lời**, đặt cạnh tờ mẫu |
| **Nét vẽ**: đổi vì "dị dị", rồi "giảm texture", rồi "chói" | Vẽ lại từ chương 1 | Cửa 2: khoá nét, độ sáng, độ mịn trên năm khung thật |
| **Đồ vật dùng lại** tả mỗi khung một câu: buồm, vỏ tù và, đồng hồ, đèn, bánh xe | Mỗi chương một kiểu, phải dán tay hàng chục khung | Cửa 4: thẻ `{@tên}`, một câu cho cả truyện |
| **Trạng thái sau biến cố**: bùn, ướt, khăn rách, giờ trên đồng hồ | Vừa lún bùn tới bụng, khung sau áo sạch | Cửa 5: bảng trạng thái viết trước lời tả |
| **Logic cả truyện** soát sau khi đã vẽ | 41 điểm phải sửa, kéo theo khung vẽ lại | Cửa 1 và 5: người lạ đọc liền mạch khi còn là chữ |
| **Lời thoại** chỉ được người lạ đọc khi tranh đã xong | Lượt nào cũng có năm tới mười câu phải viết lại | Cửa 5: đọc thử bản chữ kèm lời tả tranh |

Điều chung: lỗi nằm ở **đầu nguồn** mà tôi đi sửa ở cuối nguồn. Cùng một lỗi hiện ở khung thứ ba thì dừng, tìm dòng gốc sinh ra nó.

## 2. Bảy cửa, qua cửa này mới mở cửa sau

| Cửa | Làm gì | Qua cửa khi |
| --- | --- | --- |
| 1. Cốt truyện | Dàn ý cả truyện, cú lật, luật thế giới, bảng "ai biết gì từ chương nào", bảng giờ của các đêm chính | Một người lạ đọc liền dàn ý, kể lại đúng, không hỏi "sao họ không làm cách khác" |
| 2. Nét vẽ | Bốn kiểu nét trên **chính nhân vật của truyện**, gửi chủ dự án chọn. Sau đó vẽ năm khung thật: cận mặt, hai người, đêm, trong nhà, đám đông | Chủ dự án gật với năm khung đó. Ghi nét, độ sáng (`sang.py`) vào `world.json` rồi **khoá** |
| 3. Nhân vật | Tờ mẫu từ 9,5 điểm. Viết lời gốc `bible.json` từ tờ mẫu. Vẽ mỗi người ba góc (chính diện, ba phần tư, ngang) chỉ bằng lời | Che tên vẫn nhận ra. Mũi, tuổi, tóc, áo khớp tờ mẫu. Lệch thì sửa **lời gốc**, chưa vẽ khung nào vội |
| 4. Đồ vật, nơi chốn | Liệt kê mọi thứ hiện từ hai khung trở lên. Mỗi thứ một câu có đủ hình, chất liệu, màu, khai trong `anime.vat` | Vẽ thử ba đồ khó nhất, mỗi đồ hai lần, hai lần giống nhau |
| 5. Lời và lời tả | Viết thoại, lời tả **cả truyện**, kèm bảng trạng thái và bảng giờ. Chạy `soat-prompt.py`. Người lạ đọc bản chữ (`doc-chu.py`) | Dễ hiểu từ 8, kể lại đúng, `soat-prompt.py` sạch |
| 6. Vẽ | Ba khung khó nhất trước. Đạt thì vẽ cả chương, khung khó hai hạt. Rồi `gom.py`, `bang_mat.py`, `soat-mach.py` | Mọi khung đã xem ở cỡ điện thoại |
| 7. Chấm, đăng | Người lạ đọc và giám khảo tranh. Sửa đúng chỗ bị chỉ | Mọi cột từ 8 (`5-cham-diem.md`). Còn cột dưới 8 thì sửa đúng chỗ bị chê rồi chấm lại, chưa đăng |

Cửa 1 tới 5 chỉ tốn chữ. Từ cửa 6 mới tốn giờ máy hoặc credit. Vẽ trước rồi sửa truyện là đường chậm nhất.

## 3. Mức nhắm cho truyện sau

| | Dấu Giày Dưới Đáy Biển | Nhắm |
| --- | --- | --- |
| Bản vẽ một khung | 4,1 | dưới 1,5; hai chương cuối là 1,5 và 1,7 |
| Lượt chấm một chương | 1 tới 7 | 1 tới 2, nhờ sửa hết ở bản chữ và bản phác trước khi vẽ. Dưới 8 là chưa đăng |
| Khung sửa vì lệch nhân vật | hàng chục | dưới 2 mỗi chương |
| Câu phải viết lại sau khi vẽ | 5 tới 10 mỗi lượt | dưới 3 mỗi chương |

Xong chương 1 thì so với bảng này. Vượt mức là có thứ chưa chốt, quay lại cửa 2 tới 5, đừng vẽ tiếp chương 2.

## 4. Thẻ cố định trong lời tả

```
1girl, 1boy, orange scarf, standing, full body, night, starry sky, {@day-bien}.
The girl: {hen.ca}, {@dong-ho}, shouting, wide open mouth.
The boy: {tep.ca}, scared, wide eyes, sweat.
The girl pulls the boy toward a {@xuong-tep}.
```

- `{hen}` là mặt, `{hen.nua}` thêm áo cho khung nửa người, `{hen.ca}` cả bộ cho khung thấy chân. Khai ở `bible.json → anime.do`. Đổi áo giữa truyện thì thêm một bộ có tên riêng, ví dụ `do.bun` cho lúc lấm bùn.
- `{@xuong-tep}` là đồ vật, khai ở `world.json → anime.vat`.
- Sửa một chỗ là mọi khung đổi theo. Ghi thẻ chưa khai thì `ra-hang.py` dừng và báo tên thẻ.
- Xem thẻ mở ra chữ gì: `python3 tools/ve-anh/xuong/mo_the.py "{hen.ca}, {@dong-ho}"`.

## 5. Bài học từng khâu

**Lời thoại**
- Cho người lạ đọc bản chữ trước khi vẽ (`doc-chu.py`). Thử với chương 12 tới 14: một lượt đọc, chưa tới hai phút, bắt được 12 câu khó và một lỗi lớn (Út Lượm vừa được má ôm mà chương sau lại ở khác xuồng). Sửa hết bằng chữ, chưa tốn bản vẽ nào.
- Lời dặn, món đồ, câu hẹn đã gieo thì phải trả. Ông Đèn dặn "nhớ ăn sáng" mà không ai nhắn lại là người đọc hụt. Lập danh sách thứ đã gieo ở mỗi chương, dò lại ở chương cuối.
- Người đọc lạ vấp nhiều nhất ở câu kể mẹo hay kỹ thuật ("căng buồm sớm một nhịp", "đi lùi cho khỏi lộ dấu"). Nói thẳng kết quả trước, cách làm sau.
- Khung không lời giữa hai cảnh căng dễ bị hiểu là thiếu. Thêm một câu dẫn ngắn (8:07).
- Lời phải khớp thứ đang thấy: nói "lật xuồng" thì xuồng phải nghiêng, nói "cái chén" thì đừng vẽ cái ly.
- Nhân vật buộc tội ai thì đưa bằng chứng trước, buộc tội sau. Người đọc phải thấy lá thư, cái đồng hồ rồi mới nghe câu "ông nói dối".
- Luật thế giới dùng ở cao trào (tù và kêu, người đẩy bánh xe, biển mới cạn) thì nói gọn một câu ngay trước lúc dùng, dù chương trước đã kể.
- Lời dẫn đừng hẹp hơn tranh. Câu "khăn vừa đủ quấn cổ" làm mười khung sau thành sai.
- Mẹo về giờ giấc, máy móc: nói **ai tưởng gì, rồi chuyện gì xảy ra**, đừng nói phép tính. Ngày Mai Có Án chương 9 kẹt 6,5 bốn vòng với "vặn trễ lại bốn phút"; lên 8 khi đổi thành "Ông tưởng bốn phút nữa tàu mới tới, thì nó tới rồi".
- Hỏi trước, đáp sau, tính cả khi cuộn: bóng thoại câu hỏi phải nằm cao hơn câu trả lời.
- Người nói không có trong khung hay quay lưng thì thêm `ten` cho bóng thoại (nhãn tên đỏ). Đoạn nhớ lại mở bằng một câu dẫn: "Năm năm trước, con Yên hỏi ông."
- Truyện xong thì xoá `ra`, đặt `status` là "Trọn bộ" **trước** khi đọc thử chương cuối: trang cuối lấy chữ theo hai trường này.

**Tranh**
- Mỗi khung người đọc chỉ nhìn một hai giây: hành động phải đọc được từ xa. Cắt khăn mà chỉ thấy bàn tay thì không ai hiểu.
- **Cảnh chứng minh** (bóng cột chạm vạch, đồng hồ chậm) phải thấy trọn cơ chế trong một khung: cây cột, vạch sơn chạy từ chân cột, cái bóng. Hai khung trước và sau dùng cùng một góc máy, chỉ khác đúng thứ cần so. Cắt sát còn hai dải màu trên nền gạch thì ba người lạ đều không hiểu.
- Đồ đang dùng phải thấy nó dính vào đâu. Ông Đèn thổi cái kèn rời thì không ai biết đó là tù và gắn trên vỏ ốc.
- Trời ngoài cửa sổ, ngoài khung cửa cũng là một phần của giờ trong truyện. Kho muối lúc nửa đêm mà sau cửa sáng trưng là sai.
- Khung hai người tốn 5,9 bản, khung một người 4,2. Hai người đứng yên nói chuyện thì tách thành hai khung một người.
- Mặt già là chỗ máy hay trượt sang giống người thật. Dùng khung nửa người, đừng cận mặt.
- Mỗi nhân vật có **góc hay hỏng**. Ông Đèn cứ nhìn ngang là ra mũi to với hai chùm tóc như cánh, thử bao nhiêu hạt cũng vậy. Ở cửa 3 vẽ thử cả chính diện, ba phần tư và nhìn ngang; góc nào hỏng thì khai luật cấm trong `world.json → anime.soat`.
- Khung đẹp mà sai mỗi cái mặt thì thay đầu bằng klein với hai ảnh: khung đó và tờ mẫu chân dung. Một lượt là xong, rẻ hơn vẽ lại cả khung. Vẽ xong chương thì gom hết mặt lệch vào một lượt chạy, đừng vá từng khung.
- Đồng hồ trong tranh phải theo bảng giờ, kể cả chỗ cố ý lệch. Truyện nói đồng hồ tháp chậm bảy phút thì khung có cả hai đồng hồ phải lệch đúng bảy phút (9:01).
- Cảnh đêm thì soát ánh sáng riêng một lượt: nắng lọt vào cửa sổ, trời xanh sau lưng là lỗi hay sót nhất.
- Sửa một chỗ thì dùng klein với hai ảnh mẫu, xem `3a-mau-prompt.md` mục 5.
- Vẽ hạt đầu cho **cả chương** rồi mới chọn khung cần vẽ thêm. Xếp sẵn hai hạt cho mọi khung là phí: chương 14 chỉ 7 trong 29 khung cần vẽ lại.
- Tranh đẹp mà thiếu điều lời dẫn nói thì cắt khung, sửa lời cho khớp. Nhanh hơn vẽ lại và người đọc không thấy thiếu.
- Trước khi nhờ klein đổi mặt ai, mở ảnh người đó trong chương gần nhất. Nhớ nhầm Út Lượm là con gái thì mất một lượt sửa.
- Cảnh rượt, cảnh thoát: vẽ đúng khoảnh khắc va chạm hay lao ra. Hai khung "trước" và "sau" với một câu dẫn ở giữa thì người đọc báo thiếu cảnh.
- Chi tiết chốt chương (cái bóng, vết đen, món trong túi) phải thấy được mà không cần đọc chữ. Bóng ghế mờ thì vẽ đè cho đậm và dài ra; điện thoại trong túi phải ló ra đủ để nhận ra là điện thoại.
- Khung cận tay, cận đồ vật: đếm tay. Khung rót trà từng có ba cánh tay.
- Mỗi người có một bên cố định cho kẹp tóc, nốt ruồi, tóc bím. Sai bên thì lật ngang cả khung, khỏi vẽ lại (nhớ đổi `x` của bóng thoại).
- Vũ khí, đồ nghề lạ (lưỡi hái, đèn, lá cờ) mà máy vẽ mỗi khung một kiểu thì vẽ **một món chuẩn** bằng `net.py`, rồi dán lại món đó bằng `manh()` cho mọi khung có nó.
- Lời tả áo phải nói rõ **cài kiểu gì** ("cài nút đồng tròn, cổ sơ mi nhỏ"). Viết chung chung "áo bông tay rộng" thì khung này ra áo khoác, khung kia ra áo vạt chéo, người đọc tưởng hai người. Kiểu tóc cũng vậy: bím nằm bên nào, buộc dây màu gì.
- Con vật to thì so với thứ có trong khung. Lời ghi "to bằng căn nhà" mà tranh vẽ ngang vai người là bị trừ điểm; "to hơn con trâu" thì khớp.
- Người đứng chắn thì phải thấy cái lưng, hai tay dang và thứ đang lao tới. Đứng cạnh, quay mặt ra người xem thì không ai hiểu là chắn.
- Vá ba lượt mà người đọc vẫn không thấy điều lời dẫn nói thì **ý của khung sai**, vẽ lại từ đầu. Bóng người nằm dưới đất là một ví dụ: trên điện thoại nó thành vũng nước, cho nó đổ lên tường thì ai cũng thấy.
- Cắt sát bớt một góc, lật ngang, hay lấy cặp mắt của khung bên cạnh dán sang cứu được nhiều khung hơn vẽ lại. Thử ba cách đó trước.
- Lời thoại có từ hai nghĩa ("yêu" là yêu quái hay là thương) thì viết đủ chữ.
- Hai khung liền nhau mà đồ vật đổi tay hay đổi chỗ thì thêm một câu dẫn ngắn: "Mun giật cây nến, lấy tay che gió." Thiếu câu này là bị báo "nhảy cảnh".
- Chạy thì phải ra chạy: nghiêng người, vạch tốc độ, lửa hay tóc tạt về sau. Đứng thẳng chỉnh tề thì người đọc bảo là đi bộ.
- Bóng thoại của ai thì người đó phải có mặt và đứng gần bóng. Khung đông người, người đang cười dưới bóng sẽ bị hiểu là người nói (14:25).

- Một việc lạ chỉ giải thích **một lần**, ở đúng một khung. Vừa có lời dẫn vừa có lời nhân vật giải thích cùng một chuyện bằng hai cách nói thì người đọc tưởng là hai chuyện.

**Vẽ bằng máy Mac, rút từ Đừng Hứa Với Sói và Hải Tặc Đi Xin (29/12)**
- Vá hai lượt mà cột tranh vẫn 7 thì ngừng vá. Chọn bốn, năm khung yếu nhất, đổi hẳn ý khung rồi vẽ lại, khung một người là chắc nhất.
- Bản nháp bị loại vì sai màu thì giữ lại. Bố cục đẹp mà sai màu, tô lại vài phút là dùng được; vẽ mới chưa chắc có bố cục đó.
- Chi tiết theo nhân vật suốt truyện (bím tóc, sợi dây, nốt ruồi) thì cắt một mẫu chuẩn từ khung đẹp nhất, dán mẫu đó cho mọi khung bị thiếu. Vẽ tay riêng từng khung là mỗi khung một kiểu.
- Từ tiếng Anh dễ bị hiểu sai: "coral" ra cành san hô, "straw roof" ra nón rơm, "plump woman" ra cô gái trẻ (viết "chubby grandmother, wrinkles"), "gong" ra đủ thứ (viết "handbell"). Muốn da sáng thì ghi "fair light skin" cho cả vai phụ, lính, dân làng.
- Máy hay cho nhân vật ngậm que, thè lưỡi, cầm thêm một món nữa. Phóng to miệng và hai bàn tay ở mọi khung trước khi đưa chấm.
- Lời nói gì thì tranh phải ra đúng vậy: khói ngã thì khói phải nằm ngang, vẫy vải thì tay phải cầm vải.
- Nền trắng trơn lọt giữa các khung có trời thì đổ màu trời của khung bên cạnh vào.
- Trước khi vẽ một chương, in bản chữ bằng `doc-chu.py` rồi giao người lạ đọc. Gộp được bốn chương của bốn truyện vào một lượt, khoảng 70 nghìn token. Hải Tặc chương 1 bỏ bước này nên vẽ xong mới biết khó hiểu (6,5), phải vẽ lại.
- Tả đồ của nhân vật bằng món cụ thể ("áo khoác xanh ngọc, vài miếng vá vuông màu cam"), đừng tả chung chung ("áo ghép vải vụn"): mỗi khung máy hiểu một kiểu, người chấm trừ nặng.
- Ba người giống vai đứng cạnh nhau (lính, dân làng) thì tả từng người một món khác nhau, không thì ra một mặt chép ba lần.
- Khung kẹt cột tranh ở 7,5 thường không phải vì mặt xấu mà vì **dàn cảnh**: đứng cạnh thay vì chặn, tạo dáng trên nền trơn, bóng đen không nhận ra ai. Ba cách rẻ mà ăn điểm: cắt gần vào chỗ có lực (bàn tay, mặt, mắt con thú), thêm tia sáng vào nền trơn, lấy khuôn mặt ở khung đẹp nhất đặt vào bóng tối. Sói chương 1 lên từ 7,5 thành 8 nhờ vậy.
- **Nét mặt khoá sẵn làm khung sợ vẫn mỉm cười.** Bản tả nhân vật có "small shy smile", "sleepy eyes" thì khung nào cũng dính. `mo_the.py` giờ tự gỡ các chữ đó khi khung có tả cảm xúc riêng; viết bible mới thì đừng để nét mặt trong `anime.dau`.
- Người đọc lạ trừ điểm tranh nhiều nhất vì **đồ vật không khớp**: cổ áo, áo của nhân vật phụ, phù hiệu, độ to của món đồ chính, giày. Trước khi giao chấm, xếp mọi khung của một người và mọi khung của một món đồ cạnh nhau rồi sửa cho giống. Rẻ hơn một vòng chấm.
- Truyện mới: chạy `ne_mat.py` **trước** `nen-anh.mjs`, không thì dấu chìm đóng thẳng lên mặt nhân vật. Vật quan trọng (mẩu bóng, món đồ chính) thì thêm tay `"ne": [trái, trên, rộng, cao]` vào khung.
- Món đồ chính của truyện (miếng giẻ, cái vòng…): viết một hàm vẽ tay nhận bốn góc rồi đặt vào mọi khung, đừng vá từng khung một kiểu. Hải Tặc chương 1 mất ba vòng chấm vì chuyện này.
- Truyện có luật nhìn thấy được (ai không có bóng, khói bay thẳng, buồm không gió) thì dò **từng khung** theo luật đó trước khi giao chấm. Máy vẽ không biết luật: Kẻ Mượn Bóng chương 5 vẽ bóng cho cả người đã mất bóng.
- Lời nhắc tới ai, món gì thì tranh phải thấy: lính "bắt người" thì thấy tay cầm giáo, "cầm tô lên" thì mỗi người một tô. Con vật có tên thì có nhãn tên ở lần đầu.
- Khói thở vẽ thành cụm có vạch nối vào miệng thì ai cũng đọc ra thuốc lá: xoá hết.
- Da sậm thì kéo sáng bằng `sang-da.py`, khoanh đa giác `p:` quanh mặt và cổ. Bầu dục dễ để lại vệt loang ở cổ.

**Vẽ bằng máy Mac, rút từ Kẻ Mượn Bóng chương 5 (29/12)**
- Chương này 28 vòng chấm mới đạt, 20 vòng cuối chỉ kẹt cột tranh. Thứ kéo lên là vẽ lại 10 bản cho ba khung (12 phút máy), không phải vá thêm nét.
- Khung chốt phải đọc được trong một giây: **bỏ bớt cho tới khi còn đúng điều lời thoại nói.** Cái bóng có áo, có tay thì người đọc thấy "cái nồi", "cái ghế"; chỉ còn đôi chân dài, cắt ngang hông thì ai cũng khen.
- Bóng đổ quan trọng thì tính ra từ chính viền người trong tranh (chiếu xuống sàn quanh điểm tụ), đừng trông vào máy vẽ. Bóng phải chạm giày.
- Cần thêm chỗ cho chữ thì nới sàn bằng cách phóng quanh điểm tụ, giữ đúng độ sáng chỗ nối. Soi gương là đường gạch gãy khúc thành hình thoi.
- Hai khung liền nhau trong một phòng: cùng giờ, cùng nguồn sáng, cùng áo, cùng đai, cùng màu mắt. Đặt cạnh nhau mà nhìn trước khi giao chấm.
- Khung hai người hay hỏng: cho máy ra ba, bốn bản một người và ba, bốn bản hai người, lấy mỗi loại một bản làm hai khung. Vừa có khung rộng vừa có khung gần.
- Người đọc đã cho đủ 8 thì chỉ sửa đúng mấy chỗ họ nêu rồi đăng, đừng mở thêm vòng.

**Dàn dựng trước khi vẽ, rút từ Đừng Hứa Với Sói chương 2 (30/12)**
- Mười vòng chấm cột tranh kẹt 7 đến 7,5 vì hai điều vá không hết: nhân vật đứng yên nhìn thẳng ở quá nhiều khung, và cùng một người mà mỗi khung một kiểu mặt. Dàn dựng lại bảy khung, vẽ mới 14 tấm (17 phút máy) là cả hai người đọc thôi chê ngay vòng sau.
- **Trước khi xếp hàng vẽ**, đếm khung tĩnh: lời tả có `upper body`, `from front`, `close-up` mà không có góc máy hay động tác. Quá một phần tư chương thì viết lại. Mỗi khung chọn một trong các góc: `from side, profile` · `from above, high angle` · `from below, low angle` · `dutch angle, dynamic pose` · `foreshortening` (tay đưa về phía người đọc) · `from behind`.
- Câu nói phải có việc làm đi kèm: "Đừng rờ" thì xoè tay chặn, "Mày thấy sao?" thì người kia cắn bánh ngó chỗ khác, "Trăm người ăn" thì vẽ bà chủ bé xíu đứng trên cái vạc khổng lồ. Tranh nói được điều đó thì lời ngắn đi một nửa.
- Mặt nữ của Anima hay trượt sang người lớn, môi dày. Thêm `youthful round face, small nose, small mouth, thin lips` vào **mọi** khung của nhân vật đó, không chỉ khung cận.
- Người phụ, đám đông cũng phải cùng nét với dàn chính: tả `anime face`, hoặc cho họ quay lưng, chìm trong bóng. Tả nghề và tuổi trần trụi thì máy ra mặt tả thực, nhìn như truyện khác chen vào.
- Tay nắm, chỗ đứng, chỗ ngồi phải thấy được: ai đứng trên cao thì vẽ luôn cái bục.
- Đoạn hai người nói chuyện mà toàn khung một người thì cột tranh đứng ở 7,5 dù từng khung đều đẹp. Cứ ba, bốn khung một người phải có một khung **hai người đối mặt** thấy cả cái bàn, khoảng cách, ai chồm tới ai ngả ra. Câu lệnh ra được ngay: `2boys, wide shot, from side, full body, … On the left the boy: … On the right the man: …`, vẽ ba, bốn bản lấy một, rồi chỉnh màu mắt, dây lưng, màu da bằng `va_anh.py`.
- Đồ vật lặp lại (tô chén, nồi, đèn, tượng) thì chốt **một hình** trước khi vẽ cả đoạn. Tô gỗ, thùng gỗ, chén đất trong ba khung liền nhau bị chê ba vòng.
- Dấu trang trí vẽ tay đừng để đọc ra chữ: nét bùa cũ bị đọc thành "on". Nay là con triện vuông xoắn.
- Câu giải thích luật mà tám người đọc đều vấp thì đừng sửa chữ nữa: tách thành hỏi và đáp, cho nhân vật hỏi giùm người đọc.
- Bong bóng có tên người nói từng rộng quá mức vì đo nhầm cả khối tên (đã sửa trong `bubbles.js`). Bóng che mặt thì xem lại bề rộng trước khi dời chỗ.

**Khung khó thì vẽ rời rồi ghép, rút từ Đừng Hứa Với Sói chương 3 (30/12)**
- Người cạnh thứ khổng lồ, đòn đánh trúng đích, hai người chạm tay: máy không vẽ nổi trong một tấm. Vẽ từng thứ riêng, thứ nào cũng thêm `simple white background`, mỗi thứ ba bản. Tách bằng `tach_nen()` trong `va_anh.py`, ghép tỉ lệ tuỳ ý, chỗ chạm nhau đặt đúng từng điểm. Nền trời, vệt gió, băng vỡ vẽ bằng tính toán.
- `On the left… On the right…` chỉ chắc ăn khi đi cùng `wide shot, from side, full body`. Nhìn thẳng (`from front`), nhìn từ trên hay cận nửa người (`upper body`) thì máy hay **chẻ đôi khung** bằng một vạch dọc: thử 12 tấm, chẻ 9. Lỡ chẻ đôi mà hai nửa đều đẹp: bỏ vạch, đổi nền về một màu, cho người bên này đè lên mép người bên kia, hoặc chèn một khoảng nền ở giữa và đặt đồ vật phía xa vào đó cho ra chiều sâu.
- Cảnh đi đường vẽ ngang (1248×832), nới thêm trời phía trên cho hai bóng thoại. Bóng che đầu thì `noi_tren()` nới trời trước, đừng dời bóng vào người.
- Đồ vật đã lên chương trước thì mở ảnh **đã đăng** ra coi trước khi tả. Chương 1 vẽ cái chuông tay, chương 3 suýt thành cái chiêng.
- Người trẻ trong cảnh nhớ lại đừng gọi nhân vật gốc kèm bộ đồ (`{ten.xua}`): lời tả gốc chen vào, ra một cậu bé vừa tóc đen vừa tóc trắng đeo mặt nạ. Tả thẳng tuổi, tóc, áo.
- **Gom khung của từng nhân vật trước vòng chấm đầu** (`TRUYEN=<slug> $PY $X/gom.py <id> 1-3`), đặt cạnh các chương đã đăng. Chương này tôi để tới vòng ba mới gom, nhìn một lần là thấy bảy khung ra kiểu tóc khác. Ba vòng chấm trước đó chỉ nói "mặt mũi đổi giữa các khung" mà không chỉ được vì đâu.
- Hồ sơ nhân vật phải tả **đường ngôi và mái tóc** (`parted in the middle, forehead visible, no bangs` hay `straight bangs`…). Bỏ trống thì mỗi hạt giống máy chọn một kiểu, mặt nhìn thành người khác.
- Dấu hiệu phép thuật gắn trên người (vòng sáng, ấn, dây) thì vẽ **ôm sát** quần áo và có mặt suốt từ lúc bắt đầu tới lúc hết. Vòng tròn lơ lửng quanh cổ bị chê ba vòng liền.
- Tiếng vọng, tiếng ma, tiếng cũ phát lại: dùng loại bóng `vong`, đừng dùng `say`. Người đọc nào cũng tưởng hai nhân vật trong khung đang cãi nhau.
- **Cú va chạm vẽ cận cảnh hai món chạm nhau**, đừng vẽ cả người. Đá trúng con cá khổng lồ mà ghép người toàn thân thì bị chê ba vòng là "dán lên". Đổi thành đế ủng và cái cằm cá, mỗi món máy vẽ riêng cỡ lớn, chỗ chạm nổ tia trắng: hết chê, lại đã mắt hơn. Nhớ chiều bàn chân: đá ra sau thì mũi ủng chúc xuống, gót ở trên.
- Người đứng trên nền nhìn từ trên xuống thì người cũng phải vẽ `from above, high angle`. Người vẽ ngang dán lên nền từ trên thì lần nào cũng bị nói như hình dán.
- Con vật khổng lồ hiện nhiều khung: chốt một bộ vảy, gai, râu từ khung đầu. Phần thân ló ra (cái đuôi, cái lưng) để máy vẽ, đừng vá bằng đa giác.
- Bím tóc, nốt ruồi, dải đeo chéo có bên trái bên phải. Khung nào lệch bên thì **lật cả ảnh** rồi đặt lại nốt ruồi, màu mắt, dải đeo, nhanh hơn vẽ lại.
- Đang ở giữa hồ thì khung cận mặt cũng phải là giữa hồ. Máy hay tự thêm suối, cây; thay bằng nền một màu có vệt chụm là xong.
- Bong bóng trong bảng đặt lời: số đầu là chỗ **đuôi** chỉ vào, số thứ ba là chỗ **thân** bóng. Hình người nhỏ thì thêm tên người nói (`ten`).
- Tệp lệnh viết tay đặt tên `00-…`: `lam-moi-hang.py` để nguyên, không ghi đè.

**Ánh sáng và da, rút từ Kẻ Mượn Bóng chương 7 (01/01/2027)**
- Cột tranh kẹt 7 nhiều vòng vì da nhân vật tối rồi bị kéo sáng bằng tay từng mảng, nhìn như đeo mặt nạ. Gốc là **nền cam** (`dawn`, `sunset`, `warm sky`): máy tô ngược sáng, cả khuôn mặt thành mảng bóng nâu, mà nền cũng trùng màu da nên không tách ra được.
- Cảnh ngoài trời tả nền lạnh và nhạt: `early morning, pale misty forest, pale grey-blue sky, soft diffused daylight` · `bright daylight, clear pale blue sky`. Gỡ luôn `warm sky` khỏi thẻ nét của truyện.
- Da còn sậm thì một lệnh là xong cả khung, không khoanh tay: `$PY $X/da_deu_khung.py vào.png ra.png 82`. Áo trắng xám gần màu da bị ửng hồng thì thêm ô mặt: `… 82 200,200,760,830`.
- Đổi nền như vậy là vẽ mới, đừng vá ảnh cũ: 15 khung mất 35 phút máy, hơn sáu vòng vá.

**Chấm**
- Tự soát trước: soát mạch, gom nhân vật, bảng mặt, dò bóng thoại. Người chấm chỉ nên gặp lỗi về cảm xúc và mạch truyện.
- Hai người chấm cùng một bản lệch nhau nửa tới một điểm. Sửa theo **câu họ chỉ ra**, đừng chạy theo con số. Chương 4 chấm bảy lượt mà điểm chỉ dao động quanh 7 tới 8.
- Đánh bóng thêm cho chương đã đạt không bằng làm xong truyện. Chủ dự án chờ cả ngày thì điểm 8,5 hay 8,7 không ai để ý.
- Mô tả tranh cho giám khảo (`ghep.json`) phải đúng tranh hiện tại, không thì bị trừ oan.

**Máy và thời gian**
- Máy vẽ chương này thì viết và soát lời tả chương sau. Hàng vẽ không bao giờ được trống.
- Khung khó (hai người ôm nhau, đám đông, đồ vật lạ) viết lời tả theo khung gần, nửa người. Ba hạt chỉ dành cho loại này.
- Hàng vẽ thấy tên ảnh đã có là bỏ qua, không báo. Mỗi lượt sửa đặt một tên mới.
- Khung đã sửa tay thì cất bản gốc, viết script chạy lại được. Dựng lại chương là mất hết vết sửa tay.
- Chương nào đủ mọi cột từ 8 thì đăng chương đó bằng một lệnh. Chương 13, 14 Dấu Giày Dưới Đáy Biển từng đăng khi cột tranh mới 6,5, Nghĩa không chịu, phải làm lại cả đêm: vội một lượt mà tốn thêm một đêm.
- **Vẽ lại một khung giữa chương thì phải so với khung cũ trước khi đưa người đọc.** Ke-muon-bong chương 7 (31/12) thay sáu khung đẹp hơn hẳn mà điểm tranh lại tụt từ 7,5 còn 7: áo thêm nút, giày thành giày tây, da ngăm, nốt ruồi nằm sai bên, con vật to gấp ba. Đặt từng tấm mới cạnh khung cũ và soi năm thứ: áo và nút, giày, màu da, bên có nốt ruồi hay kẹp tóc, cỡ con vật.
- **Vẽ lại thì sửa `ta-anh.json` rồi chạy `ra-hang.py <chương> <khung>=81,82,83`**, đừng chép lời tả cũ ra viết tay. Lời tả viết tay bỏ qua hồ sơ nhân vật: Haru từ áo đen cổ cao trơn thành áo cổ tàu cài nút, tóc mái rủ thành tóc dựng, hai vòng chấm liền bị chê "mỗi khung một áo". Trước khi giao người đọc, chạy `gom.py` cho từng nhân vật kèm hai chương trước.
- **Khung hồi tưởng phai màu đều thì tóc đen ra nâu, mắt hổ phách ra xám**, người đọc nhìn ra người khác. Phai màu xong phải kéo tóc về đen, giữ màu mắt.
- **Màu da đo bằng số**, đừng ước bằng mắt: lấy trung vị Lab ở má của ba khung cũ, kéo tấm mới về đúng số đó. Máy hay vẽ da tối khi nền ngược sáng, dù lời tả ghi "pale fair skin".
- **Vá chỉ hợp với chỗ nhỏ** (nút áo, con mắt). Phải lấp cả mảng nền thì phóng to là lộ; cho máy vẽ lại, chừng 70 giây một tấm.

## 6. Bộ công cụ dùng lại cho mọi truyện

`X=tools/ve-anh/xuong`, `PY=.may-ve/venv/bin/python`, thêm `TRUYEN=<slug>` ở đầu lệnh.

| Lúc | Lệnh |
| --- | --- |
| Soát lời tả | `python3 $X/soat-prompt.py 3` |
| Người lạ đọc bản chữ, trước khi vẽ | `python3 tools/ve-anh/doc-chu.py 1 2 3` rồi giao agent mới |
| Bỏ vào hàng vẽ | `python3 $X/ra-hang.py 3 05=22,33` |
| Chương mới: mỗi khung hai bản để chọn | `HAT="7 8" BAC=<bậc> python3 $X/ra-hang.py 3` |
| Sửa bible, world.json, lời tả sau khi đã xếp hàng | `GOC=<slug đang vẽ> python3 $X/lam-moi-hang.py` (mọi dòng đang chờ lấy lời tả mới) |
| Bảng ảnh để chọn | `$PY $X/to_anh.py ra.jpg 5 700 <ảnh…>` |
| Phóng to có thước | `$PY $X/xem_goc.py ra.jpg 800 anh.png:0,0,400,400` |
| Cả chương cỡ lớn | `zsh $X/soi.sh 03` |
| Mọi khung của một người | `$PY $X/gom.py <id>` |
| Đếm công vẽ, tìm chương và khung tốn nhất | `python3 $X/dem-ve.py [1-14]` |
| Mọi khuôn mặt lớn | `$PY $X/bang_mat.py 1-3` |
| **Sửa một chỗ trong tranh**: cắt ô, giao klein, dán lại đúng chỗ đúng màu | `$PY $X/sua_khung.py giao …` rồi `dan …` (cách gọi ở đầu file) |
| **Vá bằng tính toán, không cần vẽ lại** (da sáng, mắt cùng màu, xoá bóng, nốt ruồi, băng vải, thay nền) | các hàm trong `$X/va_anh.py`, mỗi hàm có lời dặn. `xoabong(a, vùng)` tự đoán màu nền, `catbong` cắt bóng theo đường thẳng, `tach` tách người khỏi nền, `van` lấy vân sàn để vá mảng lớn, `khan` vẽ khăn quấn cổ, `cat_vat`, `dat_vat` dùng một vật mẫu cho mọi khung. Đo toạ độ ở ảnh gốc 832 × 1248 |
| **Da sậm cả khung, nền lạnh** | `$PY $X/da_deu_khung.py vào.png ra.png 82 [x0,y0,x1,y1]` |
| `xuong/mat_sang.py` | tròng trắng bị tô xám → trắng, mặt sáng hẳn lên. `rap-gon.py` tự làm khi world.json có `mat_trang: 1`. Mắt chỉ còn chấm đen thì gọi `ve_mat` vẽ lại con ngươi |
| `xuong/hoi_tuong.py` | khung hồi tưởng về màu giấy cũ, viền mờ, tóc đen vẫn đen |
| `xuong/noi_tren.py` | nối thêm trời phía trên để có chỗ đặt khung dẫn, khỏi che đầu |
| `xuong/mac_quan.py` | máy quên vẽ quần cho người được cõng |
| **Da mặt còn sậm** (cảnh ngược nắng, hoàng hôn, đêm) | cả chương: `$PY $X/do-da.py <ảnh…>` in độ sáng da từng mặt, khung sậm có dấu ✗; thêm `--sua <thư mục>` là tự làm sáng mặt và cổ. Máy dò sót thì `ảnh.png@x,y,rộng,cao`. Bàn tay: `da_deu(a, [đa giác])`, cảnh đêm da ngả tím thì `da_toi(a, [đa giác], [mắt, miệng], màu)`, đều trong `va_anh.py`. Xem lại bằng mắt, nâng quá tay là trắng bệch |
| Lấy trọn bản klein mà giữ màu tranh gốc | `$PY $X/khop_mau.py goc.png klein.png ra.png "x0,y0,x1,y1"` |
| Biển ở nền đêm thành đáy biển khô | `$PY $X/can_bien.py tranh.png ra.png <y chân trời> "x,y/x,y/x,y" […]` (khoanh đúng mảng biển) |
| In lời, sửa lời | `python3 $X/loi.py 3`, `sua_loi.py` (cách gọi ở đầu file) |
| Chụp khung có bóng thoại cỡ điện thoại | `XAY=1 node $X/chup-khung.mjs <thư mục> "3:05,08"` |
| Dò bóng thoại tràn, chữ lòi khỏi viền cong | `node tools/ve-anh/soat-bong.mjs 3` |
| Dấu chìm né mặt (`len.sh` tự chạy; mặt nào sót thì thêm `"ne"` vào khung) | `$PY $X/ne_mat.py` |
| Đăng | `zsh tools/ve-anh/len.sh "lời ghi" deploy` |

## Người đọc chê đi chê lại, kiểm trước khi gửi chấm (ch7, 8 Kẻ Mượn Bóng, 01/01/2027)

- **Cùng một cảnh mà áo đổi cổ.** Tả áo bằng chữ máy hiểu đúng một kiểu: "closed high mandarin collar". "High-neck" ra áo len cổ lọ, "tunic" ra áo cài nút hở cổ.
- **Nốt ruồi, kẹp tóc đổi bên.** Khung cận mặt không có chữ thì lật ngang cho khớp. Người khác không được có nốt ruồi của nhân vật chính.
- **Chú thích nói một việc, tranh vẽ việc khác** (chú thích "Cộc gõ vào cây" mà Cộc đứng không). Sửa chú thích cho đúng tranh là nhanh nhất.
- **Lời thú nhận quan trọng mà không biết ai nói.** Điền `ten` cho bong bóng khi trong khung chỉ thấy tay, lưng, hay đám đông.
- **Câu trả lời mà không có câu hỏi** ("Không sao, để tui nhớ giùm"): thêm một câu ngắn của người kia.
- **Cõng nhau** hay bị gộp áo hai người: tả nhìn từ trước, người cõng mặc "black clothes", người được cõng chỉ tả tay áo và mặt.
- **Hai người ngồi cạnh nhau** hay bị chia đôi khung: thêm "from side, one continuous background" và một vật ở giữa (ngọn nến).
- **Đám đông** hay cười như chụp hình: tả nét mặt và việc đang làm, đừng chỉ tả quần áo.

