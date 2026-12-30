# 3b. Vẽ cả chương bằng Anima trên máy Mac

Đọc khi: vẽ hay vẽ lại một chương Dấu Giày Dưới Đáy Biển, hoặc truyện mới vẽ bằng Anima. Cách cài, luật nét, hàng vẽ nền: `3-ve-anh.md` phần B.

**Nguồn sự thật của tranh là `truyen/<slug>/ta-anh.json`**, khoá `"<chương>:<khung>"`, mỗi khung một lời tả tiếng Anh. `{hen}`, `{hen-lon}`, `{den}`… tự thay bằng trường `anime` (`dau`, `rieng`) trong `characters/<id>/bible.json`. Áo quần, đồ vật cố định dùng `{hen.ca}`, `{@xuong-tep}` (`1a-nhanh-va-chuan.md` mục 4). Khung nào sửa tay sau khi vẽ thì tả lại hình cuối cùng trong `ghep.json`, không thì người chấm tranh so với lời tả cũ và trừ oan.

## Một chương, từng bước

`PY=.may-ve/venv/bin/python`, `X=tools/ve-anh/xuong`, chương 3 làm ví dụ. Kịch bản mới để ở `.may-ve/ve-lai/kich-ban/ch03.json` tới khi đủ tranh.

1. Viết lời tả theo `3a-mau-prompt.md`, chạy `python3 $X/soat-prompt.py 3` tới khi sạch. Rồi soát ý, rẻ hơn vẽ lại: workflow `$X/soat-loi-ta.js`, `args: {goc, nhom:[[3,4],[5,6]]}`, mỗi nhóm một agent; đọc lại rồi chép chỗ sửa vào `ta-anh.json`. Sau đó `BAC=10 python3 $X/ra-hang.py 3` bỏ việc vào hàng vẽ (`hang-ve.sh`), tranh ra `.may-ve/ve-lai/an03/ch03-XX-h7.png`. Khoảng 72 giây một khung.
2. `$PY $X/the.py 3` làm thẻ soát: tranh có lưới phần trăm, dưới là cảnh và thoại, để ở `.may-ve/ve-lai/the/ch03/`. Xem nhanh cả chương: `$PY $X/luoi.py 7 ".may-ve/ve-lai/an03/*.png"` ra `.may-ve/xem.jpg`.
3. Giao một agent soát thẻ theo mục dưới (workflow `$X/soat-anh.js`, `args: {goc, ch:[{n:3}]}`), rồi `python3 $X/nhan.py <tệp kết quả>` ghi lời tả mới và in dòng bong bóng.
4. Vẽ lại khung hỏng bằng **hạt mới** (tệp đã có thì máy bỏ qua): `BAC=09 python3 $X/ra-hang.py 3 05=22,33 11=22`. Hai hạt là đủ, sai cả hai thì đổi lời tả hoặc góc máy, đừng thử hạt thứ năm.
5. In thứ máy không vẽ được (mục "In thêm" bên dưới).
6. `$PY $X/rap.py sang 3 05:33 11:22` nâng sáng và gom khung đã chọn vào `xong/ch03`; `$PY $X/rap.py dua 3` cất bản cũ, chép tranh và kịch bản vào chương. Cách nhanh hơn: ghi một bảng `.may-ve/ve-lai/dung/chNN.txt`, mỗi dòng một khung (`06 61 tren=200 duoi=170 | 1 60 8 | 2 40 92`: khung, hạt đã chọn, nền tối nối thêm, chỗ đặt từng bong bóng), rồi `$PY $X/dung.py N` làm hết: nâng sáng, nối nền, đặt chữ, chép sang chương. Chạy lại thì chỉ dựng khung nào đổi.
   Truyện mới thì dùng `TRUYEN=<slug> $PY $X/rap-gon.py 3`: một bảng `.may-ve/ve-lai/dat/<slug>-ch03.txt` (khung, hạt, mức sáng, chỗ đặt từng bóng thoại) làm luôn cả bước 6 và 7, không lẫn sang truyện khác. Ảnh sửa tay để ở `.may-ve/ve-lai/va/`, ghi hạt là `va`. Ảnh gốc còn nguyên nên chạy lại bao nhiêu lần cũng được.
7. Đặt bong bóng: `python3 $X/dat.py 3 <<< "05.1 70 12"` (khung.số bong bóng, x, y, chỗ đặt thân nếu lệch).
8. `$PY $X/gom.py <id>` cho từng nhân vật có trong chương, soi áo, tóc, giày; sau đó `$PY $X/soat-mach.py 3` rồi giao agent soát mạch (`5-cham-diem.md`, mục SOÁT MẠCH), sửa xong mới qua bước chấm: `TRUYEN=<slug> node tools/ve-anh/doc-thu.mjs 3` và `cham-anh.mjs 3`, xem hai tờ `to-1.jpg`, `to-2.jpg`, rồi mới giao người lạ chấm (`$X/cham-doc.js`, `args: {goc, ch:[3], doc:2, tranh:1}`). Ghi điểm vào `logs/cham-<slug>/diem.md`.

## Rút ra từ Kẻ Mượn Bóng (28/12/2026), truyện mới làm theo ngay từ đầu

Nét của truyện này được chủ web khen đẹp, nhưng truyện khác KHÔNG chép lại: mỗi truyện một nét, một bảng màu, làm theo `2b-stylist.md`. Giữ chung phần `masterpiece … beautiful eyes, bright evenly lit face, minimal texture`.

1. **Một khung một người** là chắc nhất. Người thứ hai thì để lời ở ngoài khung (`off`) hoặc chỉ ló một bàn tay.
2. Áo quần gọi bằng thẻ `{x.nua}` (nửa người), `{x.ca}` (cả người), đừng viết tắt "red jacket": khung **nhìn từ sau lưng** mà tả áo ngắn là máy đổi áo.
3. Mặt sáng: viết `soft even light on face`. Viết `warm orange light on her face` là mặt chia hai màu, da cam.
4. Đêm phải nằm ở **câu đầu** (`night, dark blue sky`), vì thẻ nét chọn theo câu đầu. Câu đầu cũng phải có nền, thiếu là trắng trơn.
5. Đừng ghi `comic`, `manga`: mắt thành hai chấm. Muốn hài thì tả mặt: `sweatdrop, puffed cheeks`.
6. Mỗi truyện một thư mục ảnh nháp: đặt `"thu": "<tên ngắn>/"` trong `world.json → anime`, không thì `ch01` của hai truyện đè lên nhau.
7. `ra-hang.py 1 03=9,10`: số khung phải đủ hai chữ số, `3=9,10` bị bỏ qua mà không báo.
8. Đồ vật, vai phụ lặp lại từ hai khung trở lên thì đưa vào `anime.vat` và gọi `{@ten}`, để khung nào cũng tả y một câu.
9. Nhân vật cắt nền cho banner: `tools/ve-anh/xuong/cat-nen-muc.py`, vẽ trên nền trơn sáng, `full head in frame, wide empty space above the head`.

## In thêm bằng tính toán

Máy vẽ ra chiếc giày thật, chữ X nổi, mặt đồng hồ có số lạ. Vẽ khung chừa chỗ trống rồi in vào:

| Cần | Dùng | Ghi nhớ |
| --- | --- | --- |
| Dấu giày lõm trên bùn, có chữ X, vệt kéo lê | `dau2.py`: `in_dau(a, dau=[(goc(x,y,dài,độ),trái?,độ rõ)], keo=[(mặt nạ, sâu)], sang=(hướng tới đèn))` | Bóng tối nằm ở mép **gần** đèn, viền sáng mảnh ở mép xa đèn. Làm ngược là dấu nổi lên như miếng đế, người đọc nào cũng chê. Đêm thì tô bùn bằng `bun_dem` trước |
| Mặt đồng hồ đúng giờ | `matdh.py`: `ve(a, tâm, r1, r2, nghiêng, góc số 12, giờ, phút)` | Để số 12 ở trên cùng. Xoay theo dây đeo là người đọc đọc sai giờ |
| Chữ X khâu trên đế giày | `khau.py` | |
| Đuôi khăn, tua khăn vẽ ra hình bàn tay | `tua_khan.py` | |
| Ủng đen bị ánh đèn nhuộm nâu | `nhuom_den.py`: `den(a, [đa giác])` | Người đọc lạ để ý ủng, đồng hồ, khăn đổi màu giữa các khung hơn là mặt |
| Áo cả đám giống hệt nhau, buồm lệch màu giữa các khung | `nhuom.py`: `nhuom(a, đa giác, VANG)`, `dam_dong(a, hộp, [(x, y, 'gach'), …], xanh)` | Giữ nguyên nét và bóng, khỏi vẽ lại |
| Quần Hến ngả vàng, xám | `quan_nau.py 5:20 "x,y x,y …"` | Khoanh sát quần, chừa ngón tay và da; `--lai` để làm lại từ bản cũ |
| Tóc Hến ngả nâu, khung kế bên lại đen | `toc_den.py 4:17 "x,y x,y …" "-x,y …"` | Khoanh rộng quanh tóc, tự bỏ da và khăn; đa giác có dấu `-` để chừa tai, cổ, vách gỗ nâu |
| Khăn cam ngả vàng mù tạt | `khan_cam.py 9:25 x0,y0,x1,y1 …` | Ô chữ nhật quanh khăn; tự kéo về cùng góc màu, không đụng da, áo kem |
| Sửa một chỗ bằng klein mà giữ nguyên tranh | `dan_sua.py <gốc> <bản sửa> <ra> "x,y x,y …"` | Tự canh lệch, khớp màu; khoanh rộng hơn cả hình cũ lẫn hình mới, không là sót tay áo cũ |
| Áo quần lấm bùn sau khi té, lội (máy vẽ quên ngay khung sau) | `lam_bun.py`: `bun(o, vung=[đa giác vải], y=(bắt đầu lấm, lấm hết), mau=(L,a,b), tru=[tay, dây lưng…])` | Bùn phẳng nét anime, giống nhau ở mọi khung. Quần sẫm thì `bac=0` kẻo ra vải rằn ri; cảnh đêm xanh thì hạ b của bùn. Đừng nhờ klein vẽ bùn: sần và nhuộm luôn ủng. Nhớ tô cả **ủng**, không là áo bẩn mà ủng bóng loáng: thêm `tran=17, den=(1.5,4)` vì da đen nuốt mất bùn |
| Klein sửa quá nhiều chỗ, cắt dán lộ mép | `ca_buc.py <mẫu màu> <bản sửa> <ra> ["x0,y0,x1,y1"] [net]` | Lấy cả bức klein rồi kéo sáng tối, màu về đúng bản gốc. Thêm `net` khi hai bức cùng nội dung: nét của klein, màu của bản gốc |
| Sửa một chỗ, làm trọn từ cắt tới dán | `sua_khung.py giao <thư mục> <tên> <tranh> x0,y0,x1,y1 "Change only …" [ảnh mẫu]` rồi `sua_khung.py dan <thư mục> <tên> <hạt> <ra> x0,y0,x1,y1` | Ô nhỏ được phóng lên cho klein vẽ kỹ. Khớp màu bằng `khop_mau.py`, mép tan dần. Dùng cái này trước, hai công cụ trên để dành cho ca khó |
| Hàng dấu giày đi xa dần | chiếu từng dấu lên mặt đất rồi gọi `in_dau`, dấu xa thì chỉ tô bóng | Hai chân lệch hai bên đường đi, bước cách đều |

`sang.py` chạy đúng một lần mỗi ảnh. Từ 25/12/2026 nó tự nhìn ảnh: ảnh tối thì nâng, ảnh sáng thì gần như để nguyên, trắng hạ còn 91–96, màu gắt kéo về dịu (chủ web chê bản cũ "chói chói"). Đổi cách chỉnh thì tăng số `s2` trong `dung.py` để dựng lại hết. Ảnh in bằng tính toán vẫn dùng mức 0,05–0,25.

## Soát và viết lại lời tả

Truyện: đảo Hòn Neo, mỗi đêm biển rút cạn, dân xuống đáy biển nhặt đồ rồi chạy về trước khi nước ập lại.
Nhân vật: Hến (nữ 18, tóc nâu đậm rất dài buộc đuôi ngựa cao, mắt xanh lá, khăn cam, áo sơ mi kem, quần nâu, ủng đen, bông tai vỏ sò) · Khơi (anh trai Hến, 24, cao, tóc đen buộc thấp có lọn bạc, mắt xanh lá, áo ngà, đai xanh mòng két) · Bé Mực (nam 13, tóc đen bù xù, áo xanh bạc hà rộng, chân trần, đèn thiếc bên hông) · Tép (nam 19, tóc nâu rối, kính bảo hộ trên đầu, áo khoác vàng mù tạt) · Kình (nữ 39, tóc xanh đen tết một bím, mắt xám, sẹo chân mày, áo khoác xanh đen dài) · Nhâm (nam 42, đầu trọc, râu cằm nhỏ, vòng cổ hạt gỗ có nhẫn vàng) · Bà Cân (nữ 60, tóc bạc búi thấp, kính tròn, áo lụa tím) · Chú Bảy (nam 50, tròn trịa, ria đen, áo ca rô xanh nhạt) · Ông Đèn (nam 68, râu tóc trắng, áo mưa vàng nghệ) · Bác Nhơn (nam 66, tóc bạc rất dài, áo gi lê chàm) · Ông Tư Lưới (nam 55–60, tóc xám ngắn, khăn chàm trên trán) · Út Lượm (nam 17, tóc đỏ sẫm, tàn nhang).

### A. Mỗi khung: giữ hay vẽ lại
VẼ LẠI khi có lỗi người đọc sẽ thấy ngay:
- Tranh kể sai chuyện: sai việc đang làm, thiếu hay thừa người, sai người, thiếu món đồ mà lời thoại nhắc tới, ngày thành đêm.
- Thân người sai: thừa hay thiếu tay chân, bàn tay hỏng nặng, đầu to nhỏ vô lý, mặt méo, người đứt khúc.
- Tranh bị chia thành hai ô, có chữ, có vật lạ lớn trôi lơ lửng.
- Mặt xấu, mặt giống người thật, nét khác hẳn các khung còn lại; ăn mặc hở hang.
- Hến trông già như 25 hoặc như con nít 12 tuổi; Hến mặc tạp dề, váy, áo khoác thay cho sơ mi kem và quần nâu; Bé Mực mất băng dán má hoặc mất cây đèn nhỏ ở khung nhìn rõ mặt.
- Người đang la hét, hoảng hốt, đau mà mặt tỉnh bơ, miệng ngậm. Người đọc chê lỗi này nhiều nhất.
- Trời ban ngày trắng trơn, không có nền; trời đêm mà trắng.
GIỮ khi chỉ lệch nhỏ (đồng hồ nhầm tay, hoạ tiết áo khác chút, tay cầm đèn nhầm bên, ngón tay hơi lạ mà nhỏ). Mỗi lần vẽ lại tốn hơn một phút máy, đừng cầu toàn chỗ không ai để ý. Nhưng đừng bỏ qua lỗi thật.

Khung phải vẽ lại: viết LỜI TẢ MỚI bằng tiếng Anh nếu lời tả là nguyên nhân (thường là vậy), hoặc để trống `ta_moi` nếu lời tả ổn và chỉ cần thử hạt khác. Luật viết:
1. Mở đầu là thẻ ngắn kiểu Danbooru, đúng số người: `1girl, 1boy, <thẻ dáng>, <cỡ khung>, <giờ/ánh sáng>, <một nơi chốn chung>.`
2. Rồi `The girl: … The old man: …`, cuối cùng một hai câu nối cả hai lại, nói rõ ai làm gì với ai.
3. KHÔNG viết "On the left / On the right" cho người (tranh bị cắt hai ô). KHÔNG viết câu phủ định ("no…", "without…"), tả thứ nhìn thấy.
4. Nhận dạng nhân vật ghi bằng chỗ trống `{hen}` (chỉ cận mặt, nửa người), `{hen-lon}` (mọi khung thấy cả người, cảnh rộng, đang chạy: giữ đúng tuổi 18), `{khoi}`, `{hen-nho}`, `{hen-be}`, `{khoi-xua}`, `{muc}`, `{tep}`, `{kinh}`, `{nham}`, `{bacan}`, `{bay}`, `{den}`, `{nhon}`, `{tuluoi}`, `{utluom}`: giữ nguyên dấu ngoặc, quần áo ghi theo lời tả cũ.
5. Người nhìn từ sau lưng hoặc ở xa: chỉ tả tóc, áo, không tả mắt.
6. Càng ít chi tiết càng dễ đúng: một hành động chính, tối đa hai ba món đồ. Cảnh khó (ôm, cõng, níu tay, nhiều người chồng nhau) thì đổi góc máy hoặc cỡ khung cho dễ mà vẫn kể đúng chuyện.
7. Đồ vật lặp nhiều ("row of…") hay bị nhân lên thành cả cánh đồng: ghi số đếm (`three …, far apart`).
8. Màu dịu, không rực: `dull red`, `dusty orange`, `cream`.
9. Khung không người: `no humans`. Áo dài tay, cài kín, không hở.

10. Biểu cảm ghi bằng thẻ rõ: `shouting, open mouth, angry eyes`, `gritted teeth, wide eyes, sweat`, `crying, tears`. Hến trẻ hơn thì thêm `petite, youthful face`.
11. Dấu giày có chữ X và chữ X trên đế: máy vẽ không ra, tôi sẽ in vào sau. Lời tả chỉ cần chừa một khoảng bùn trống, phẳng ở chỗ cần in; ghi `in dấu giày` vào phần lỗi.
12. Món đồ nhận ra nhân vật phải ghi rõ, không ghi là mất: khăn Hến `long dusty orange scarf around neck, scarf blowing in the wind`.
13. Chạy thoát thân: `running, sprinting, leaning forward, speed lines, terrified, screaming, wide open mouth, wide eyes, sweat`, bỏ `holding lantern` (cầm đèn là mặt tỉnh bơ, đi thong thả).
14. Vỏ ốc khổng lồ: `giant white spiral conch shell, bigger than a house, embedded in the black rock`. Cháo: `shallow white bowl of smooth creamy white soup with chopped green onions`. Đồng hồ chỉ ghi cho người đeo, thẻ `wristwatch` hay lây sang người đứng cạnh.
15. Trẻ con luôn `long pants`. Anh em ruột ghi `siblings` và chừa khoảng cách, không thì ra đôi tình nhân.
16. Xuồng buồm: `small open wooden sailboat with a flat bottom and a patched yellow and orange triangular sail` (xuồng Kình: `large open wooden sailboat with a dark navy sail`). Đừng viết `sled`, `raft`, `tracks`: máy vẽ ra ván trượt, bè, đường ray. Khung nào có xuồng cũng phải có thẻ `dried seabed, dark wet mud ground` ở câu đầu và câu cuối `The sailboat slides fast over smooth dark mud ground, mud spraying behind.` (đậu thì `The sailboat stands on dark muddy ground.`), không thì máy vẽ nước.
17. Hai người trong một khung hay lây áo quần của nhau. Cho hai người mặc giống nhau ở món dễ lây (Hến và Tép đều `long brown trousers, black knee boots`), chỉ ghi khác nhau ở áo khoác, khăn, tóc. Khăn chỉ nhắc một lần, trong phần tả Hến; viết thêm `scarf flying` ở câu cuối là cả hai cùng quàng khăn.
18. Đồ to tả đứng trước mặt nhân vật (`a boat in front of her`) ra đồ chơi. Muốn đồ to thì cho nó thành nền: `behind the side of a big wooden boat hull`, hoặc bỏ hẳn.
19. Trong nhà ghi `indoors, …, brown plank walls` ngay câu đầu; đêm ngoài trời ghi `dark teal night sky background`. Thiếu là nền trắng trơn.
20. Cùng một cảnh mà hai khung liền nhau thì chép y câu tả áo quần, da (`light skin`), vật nền từ khung trước.
21. Khung từ hai người trở lên: bỏ đồng hồ, găng, khuyên tai của riêng một người (máy đeo cho cả hai). Áo Tép luôn ghi đủ `open mustard yellow jacket, teal collar, plain white t-shirt`; thiếu là áo trong ra màu xanh.
22. Vật quyết định cốt truyện (dây treo chuông, chuông bít hẻm, dấu giày) phải tả nó nối với cái gì, choán bao nhiêu khung. Người đọc lạ trừ điểm ở đúng mấy khung này. Vẽ chưa ra thì phóng to, dán lại bằng mã (`.may-ve/xuong/ch03-va3.py` là ví dụ).

23. Hến toàn thân luôn ghi `long brown trousers, thick opaque fabric, brown belt, trousers tucked into black knee boots`; không ghi `wet`, `soaked` trong khung có Hến. Câu đầu thêm thẻ `long pants`. Hai người ngồi cạnh nhau thì vẽ `upper body` cho chắc. Thiếu là máy vẽ mất quần dài; ảnh nào như vậy thì bỏ, không vá.
24. Mực: `oversized mint green t-shirt, loose dark navy knee-length shorts, barefoot`.
25. Hai người nhỏ xíu trên xuồng hay bị tráo áo quần. Kéo gần lại: `sitting, cowboy shot, from front`, hai người ngồi trong xuồng, cánh buồm sau lưng.
26. Máy hay vẽ nước quanh xuồng. Vũng nước lác đác thì giữ, còn nước tràn thì đổi thành bùn bằng mã, đừng vẽ lại.
27. Lún bùn: `upper body, from front, partially submerged, waist-deep in water, water surface in front of her … the opaque mud surface hides everything below her ribs and fills the whole lower part of the picture`, xong đổi màu nước thành bùn. `cowboy shot` hay `wide shot` thì lòi chân.
28. Nằm trên giường, trùm chăn quanh vai: áo quần hay biến mất. Tránh hẳn, hoặc chỉ lấy cận mặt có cổ áo.
29. Nhảy: `from side, running, jumping, midair, both feet off the ground, one knee up, one leg stretched forward`.
30. Ngó xuống vực: `from below, looking down at viewer, lying on stomach, leaning forward over a cliff edge, rough natural rocks`. Ghi `chasm walls` hay `ledge` một mình thì ra cái giếng.
31. Không ví von trong câu tả (`as big as a tent` là máy vẽ cái lều).
32. Bánh xe đá: `enormous horizontal stone wheel like a ship's capstan, with long thick wooden bars sticking out all around it`, sau lưng có `a massive round stone gate glows bright cold blue`.
33. Chú Bảy luôn có `short grey hair, small black mustache` và `conical straw hat hanging on his back`. Đồng hồ của Hến: `old round silver wristwatch with white dial and brown leather strap`; dây ra màu khác thì nhuộm nâu lại bằng mã.
34. Hai tay ôm một vật (mỏ neo, dây, cột) hay mọc bàn tay thứ ba. Đếm tay từng khung trước khi đưa chấm.
35. Đèn dầu phải tả hình: `old oil lamp with a round brass base and a tall clear glass chimney with a small warm flame inside`. Chỉ ghi `oil lamp` thì ra tách trà.
36. Trong hang mà nền ra trắng trơn: ghi `dark cavern, dark background, black rock wall behind her` ngay câu đầu, câu cuối nhắc lại `The whole background is dark black rock in deep shadow`. Đừng ghi `glowing blue light` ở khung cận mặt, máy vẽ ra lửa xanh.
37. Người phụ hay đổi mặt giữa các khung vì câu tả thêm chữ khác nhau. Dáng người chỉ ghi ở `bible.json`, trong `ta-anh.json` không thêm `muscular`, `mature male`, `tall` (trừ khung một mình mà ra thiếu niên, xem `3a` mục 4). Nhâm luôn mặt thon, chòm râu đen ở cằm; bác Nhơn tóc râu bạc dài, mặt nhăn; chú Bảy tròn mập, ria đen, tóc xám.
38. Hai người đứng cạnh nhau hay lẫn đồ của nhau (khăn cam, vòng cổ, vải quấn tay). Vẽ 3 hạt rồi chọn, lẫn ít thì nhuộm lại.
39. Cảnh nhiều người làm chung một việc: cắt người từ các ảnh đã vẽ, dán thô vào chỗ cần, rồi đưa ảnh dán cho Anima tô lại với `"anh"` và `"manh": 0.5`. Mức 0.4 chỉ đủ xoá vết vá.
40. Mặt người trong ánh xanh hay ra da xám như người chết. Nhuộm lại vùng da (a 11, b 12 trong Lab), giữ nguyên lòng trắng mắt và răng.
41. Đi giật lùi, dấu giày: dấu nằm phía trước mũi giày, mũi dấu quay về người xem. In bằng `dau2.py`, tính bốn góc theo đường chân trời và cỡ giày trong tranh.
42. Trước khi xoá một vật "thừa" trong tranh, tìm nó trong kịch bản các chương sau. Phong thư dưới cây đèn ở 6:17 là manh mối của 7:09.
43. Khăn, vòng cổ hay nhảy sang người bên cạnh. Người không đeo khăn thì ghi `bare neck` ngay sau trang phục của họ, và tả người đeo khăn trước.
44. Nhâm: viết `the slim bald man`. Chữ `big` làm Nhâm vạm vỡ.
45. Hai người ở xa nhau trong cùng một khung mà máy cứ vẽ sát nhau: chỉ tả một người, người kia ngoài khung hoặc ghép tay. Cảnh đông người quanh bánh xe thì ghép thô rồi vẽ lại với `manh` 0.5–0.6.
46. Bùn đêm: `dark brown matte soft mud ground`. Chữ `wet mud` ra mặt nước gợn sóng, không in dấu giày lên được.
47. Chữ khắc trên đá (tên trên vách, chương 7 khung 02) in bằng mã theo điểm tụ của bức tường, đừng nhờ máy vẽ.
48. Giày anh Khơi luôn là `tall brown laced leather boots with folded cuffs`. Chỉ ghi `brown leather boots` thì khung này ủng cao, khung kia giày thấp.
49. **Người già ra mặt em bé gắn râu** (hay gặp ở cảnh ban ngày, nền sáng): bỏ thẻ mặt tròn, mắt to, ghi thẳng `old man, elderly, 70 years old, long wrinkled face, deep wrinkles on forehead and around eyes, hollow cheeks, narrow tired eyes`, giữ nguyên tóc, râu, áo.
50. **Nhịn không kêu** thì vẽ `covering own mouth, hand over own mouth`. Tả "sắp kêu" là máy vẽ há miệng, chìa tay, ngược với lời nghĩ.
51. **Nước phụt từ đất:** `splashing geysers of blue sea water, spraying up from cracks in the mud, water drops, foam`. Chữ `columns` ra trụ đá trắng. **Quần rộng:** `very loose wide brown trousers, baggy pants`; chỉ ghi `long trousers` thì ra quần bó.
52. **Đồ vật manh mối** (đèn dầu nhà Hến) thì vẽ cảnh với mặt bàn trống rồi dán đúng một cây đèn đã cắt sẵn: `den_dau.dat(ảnh, x, y, cao)` trong `tools/ve-anh/xuong/den_dau.py`, hình gốc ở `truyen/chay-truoc-bien/props/den-dau.png`. Nhờ máy tả lại thì mỗi khung ra một cây khác.
53. **Cảnh ban đêm trong nhà** phải ghi `night, dark interior, dark background`, kèm thứ ở phía sau (`dark stone brick wall background`, `dark wooden wall background`). Chỉ ghi `warm lamplight` là ra nền trắng như ban ngày.
54. **Khăn cam của Hến** hay rớt ở khung hai người trở lên: thêm `orange scarf` vào nhóm thẻ đầu tiên (ngay sau `1girl, 1boy`) và tả Hến trước người kia.
55. **Ông Đèn đứng cạnh người khác** dễ thành ông cao gầy, tóc xù: sau `{den}` thêm `bald forehead, short, chubby`. Đừng vẽ ông quay hẳn lưng khi khung không cần, vì mất râu là người đọc tưởng nhân vật khác.
56. **Chén mẻ, chén không:** `one small empty white ceramic cup without any food in it`. Chữ `bowl` luôn ra chén cơm hoặc chén cháo.
57. **Hàng phao Vạch Đỏ:** phao rời nằm trên cát thì người đọc tưởng quả bóng. Nối dây giữa các phao và sơn một đai trắng (`ch08-va6.py`).
58. **Khăn rách:** `short torn scarf` ra cái nơ. Ghi `thick dusty orange scarf wrapped around neck, frayed scarf edge`.
59. **Cảnh ôm:** đừng ghi `from side, cheek against shoulder` với hai người chênh chiều cao, mặt người thấp rơi vào ngực người kia. Vẽ nhìn qua vai (`over the shoulder shot`), chỉ thấy lưng một người.
60. **Vết phồng rộp** (`red blisters`) ra như quả mọng. Vẽ bàn tay thường rồi tô bằng code, màu gần màu da, hình không đều.
61. **Bóng cột, bóng người dùng làm manh mối** phải thẳng và rõ: vẽ nền trước, in bóng bằng code (nhân màu nền với tỉ lệ màu bóng).
62. **Cửa sổ hải đăng** hay hiện cây thông: ghi `dark sea horizon outside window`, còn sót thì vá.
63. **Người lớn tuổi** phải ghi nếp nhăn cụ thể (`wrinkles around eyes, crow's feet`), chỉ ghi tuổi thì ra thanh niên tóc bạc.
64. **Ông Đèn ở cảnh nặng** (quỳ, khóc, đối chất, từ chương 9) dùng `{den-gia}`: mặt tròn, mũi nhỏ, vài nếp nhăn. Luôn cho ông quay mặt ra ngoài (`front view`, `facing viewer`): `from side`, `face to face` là ra mũi to và hai chòm tóc xoè (9:01, 9:02 vẽ ba bản đều vậy, phải thay đầu bằng klein).
65. **Đám đông** chỉ ghi `villagers` thì ra một mặt nhân bản. Kể từng người: `a grey-haired old man with a beard, an old woman with a headscarf, a fat man with a mustache…`.
66. **Lá thư** ghi `one unfolded sheet of paper` ở mọi khung trong chương; `paper`, `letter` ra khi thì cuốn sổ, khi thì mẩu giấy vò.
67. **Vạch sơn đỏ** hay loang như vệt máu: sơn lại bằng code, màu gạch, mép thẳng (`ch09-va1.py`). Hai khung so sánh trước và sau thì giữ nguyên góc nhìn, chỉ đổi một thứ, và đổi cho thấy rõ.
68. Lệnh có "wristwatch" thì đồng hồ hay mọc thêm trên đồ gỗ (búa, thùng, cửa). Lúc xem lưới phải soi đồ vật; dính trên gỗ thì vá bằng cách kéo thớ gỗ chạy dọc qua chỗ đó, đừng inpaint.
69. Câu buộc tội, câu hỏi quan trọng để trong khung của chính người nói. Để ngoài khung (`off`) ngay trên đầu người nghe thì người đọc tưởng người nghe nói (chương 9, khung 12).
70. Quần áo ra tối hơn bản mẫu thì tô lại bằng code: chỉ nâng phần tối (L dưới 46), chừa nét viền và mảng nắng, ngả nhẹ về màu mẫu.
71. **Tù và khổng lồ và hải đăng** nằm chung một lệnh thì dính thành một toà tháp vỏ ốc. Khung có tù và thì bỏ hải đăng, dùng đúng cụm: `an enormous white spiral conch shell with wavy ruffled ridges, bigger than a house, standing on the black rock with its pointed tip up in the sky`.
72. **Cột nước phụt** ghi `column of water` ra cái cột đá phẳng. Ghi `geyser of foaming sea water with spray and splashing drops bursts out of the cracked mud`.
73. **Búa gỗ của Hến:** `plain wooden mallet, thick round log head, one straight wooden handle, no metal`. Khung nào cũng chép nguyên cụm này.
74. **Người phía sau** hay chép lại mặt và áo của nhân vật chính (nhất là bé Mực): kể từng người lớn, hoặc cho họ quay lưng.
75. **Vết sẹo ở chân mày Kình** ra hình chữ X hoặc ngôi sao: vẽ không sẹo rồi kẻ một nét mảnh bằng code.
76. **Chữ, số lạ** hay mọc cạnh ngón tay chỉ lên (`pointing up`): tả bàn tay làm việc khác (che miệng gọi, nắm lan can).
77. **Hộp tròn nhỏ** cạnh đồng hồ đeo tay sẽ thành cái đồng hồ thứ hai: tô lại mặt trong bằng code.
78. **Người và vật khổng lồ phải chạm nhau** (ông Đèn, Hến thổi tù và) thì tả mấy lần cũng ra cây kèn rời. Vẽ người riêng trên nền trơn (`plain flat light green background, empty background, no ground`), cắt ra rồi dán vào một nền chung, cho miệng kèn chìm vào trong vỏ. Các khung cùng cảnh dùng lại đúng nền đó thì khớp tuyệt đối.
79. **Dây chăng ngang đường** máy hay buộc vào người. Lấy chính sợi dây trong tranh, uốn lại bằng code cho nằm ngang ống chân.
80. Lời nói về một vết thương thì bong bóng phải nằm cạnh đúng chỗ đó, đừng để cạnh bàn chân lành.

81. **Tay bịt tai, nhổ sáp:** viết câu trơn "plugs her own ear with one index finger" rồi thử nhiều hạt, đừng thêm tay kia làm gì khác trong cùng câu.
82. **Người đứng trên nền trơn để ghép** thì viết "flat light green background": `ra-hang.py` thấy chữ đó sẽ dùng bộ thẻ `trong`.
83. **Cột nước phụt ban đêm** hay ra vụ nổ màu cam, đá tròn như thịt viên, hoặc lõi cọc đen. Viết "one tall straight column of white foaming sea water shoots up out of the wet mud", không nhắc "clumps", "explodes". Lỡ ra màu cam thì đổi màu bằng code.
84. **Đám đông tí hon** ra hình thù lạ thì tô thành bóng đen có chấm đèn, cắt bớt mép.
85. **Tóc một nhân vật** phải tả giống hệt bản mẫu ở mọi biến thể (`rieng`). "bald forehead" trong biến thể già làm ông Đèn hói từ chương 9, còn chương 2 thì đủ tóc.
86. **Đồ đeo người** (đèn của Mực) phải tả đủ màu, chất liệu, cách đeo: "small lit black iron lantern with glass hanging at his hip on a brown strap". "small tin lantern" ra lúc đèn, lúc lon, lúc bình nước.
87. **Khung mắt cận cảnh** đang thổi, đang hét: cắt ngay dưới mắt, đừng để lộ cái miệng đang ngậm.
88. **Đọc lại logic cả bộ** một lượt sau khi xong lời: ai biết gì từ lúc nào, vì sao không làm cách dễ hơn, đồ nào phải có mặt, giờ nước có khớp không. Lần soát 26/12 ra 41 điểm trên 14 chương mà các vòng chấm từng chương không thấy.

### B. Đặt bong bóng cho khung GIỮ
Chỉ khung giữ và có thoại. Mỗi bong bóng một dòng `XX.<số thứ tự trong thẻ> x y [than]`; tiếng động `XX.fx x y`.
- `x` = vị trí ngang của MIỆNG người nói trong tranh (đuôi bong bóng chỉ vào đó). y < 50: bong bóng nằm trên, đuôi chỉ xuống. y ≥ 50: nằm dưới, đuôi chỉ lên.
- Bong bóng nằm ở dải trên (y 7–20) hoặc dải dưới (y 80–93), không đè mặt, không đè chỗ quan trọng của tranh (dấu giày, bàn tay đang làm việc). Đầu người ở sát mép trên thì đặt bong bóng xuống dưới.
- `than` = chỗ đặt thân bong bóng khi để thẳng trên người nói thì đè mặt; cách `x` tối đa 22.
- Bong bóng rộng khoảng 45–60% khung và cao khoảng 6–10% tuỳ số chữ. Hai bong bóng không chồng nhau: cách nhau ít nhất 12 theo y, hoặc lệch hẳn hai bên.
- Câu nói trước nằm cao hơn, hoặc bên trái. Người nói trước mà cả hai ở dải dưới thì câu trước y nhỏ hơn.
- `narr` (lời dẫn, không có người nói): x 50, y 2 (mép trên) hoặc y 98 (mép dưới). Hai lời dẫn thì một trên một dưới.
- Bong bóng ghi NGOÀI KHUNG: người nói không có trong tranh; x phải ở nửa phải (75–90).
- Chỉ ghi dòng nào cần đổi so với vị trí hiện tại in trên thẻ; chỗ cũ đã đúng thì bỏ qua.
89. **Vật khổng lồ phải giống nhau cả truyện** (vỏ tù và): chọn một khung đẹp làm gốc, bỏ người ra khỏi khung đó, rồi vẽ riêng nhân vật trên nền trơn xanh nhạt và dán vào: `tach`, `dat` trong `tools/ve-anh/xuong/cat_nguoi.py`. Cận cảnh thì lấy một mảng vỏ của khung gốc phóng to làm vách. Lòng loa đồng xoá đi cho vành loa áp vào vỏ, không thì nhìn như kèn rời.
90. **Vệt máu** vẽ một nét dài đều nhìn như sợi dây tai nghe. Vẽ bằng `vet`: đầu nhỏ, cuối phình thành giọt, đứt quãng ở dái tai rồi tiếp ở cổ. Khung đen trắng thì để riêng vệt máu màu đỏ.
91. **Viết đủ đồ ở mọi khung, kể cả khung quay lưng.** Hến: khăn cam, áo kem `shirt tucked into trousers`, `both trouser legs the same brown`, ủng đen cao, `silver wristwatch with white dial and brown leather strap`. Thiếu chữ nào máy tự chế chữ đó (áo buông ngoài quần, đồng hồ đen, quần be). Dùng `{hen}`; bản `{hen-lon}` làm Hến già và cao hơn. Mực phải ghi áo xanh bạc hà và quần đùi xanh đậm, không thì ra áo sơ mi trắng.
92. **Đèn cầm tay** luôn ghi `one round black hurricane lantern with a glass globe and wire handle`. Chỉ ghi `lantern` thì lúc ra đèn vuông, lúc ra đèn tròn.
93. **Người chỉ huy không cầm đồ của người khác.** Nói "chặt cột" mà Kình ôm cây gậy thì người đọc rối. Mỗi khung một người một việc: Kình chỉ tay, lính cầm rìu. Tay cầm nhầm búa thì sơn thêm lưỡi rìu bằng đa giác.
94. **Biển đã cạn thì ghi `no sea, no waves`**, không là máy vẽ nước dưới chân cầu. Còn một dải nước nhỏ thì đổi sang màu bùn bằng Lab: a 6, b 7,5, độ sáng kéo về 24–40.
95. **Chỉnh màu cho đồng bộ** (quần, ủng, tóc, vỏ đồng hồ) làm trong Lab: vẽ đa giác sát viền đen, đổi a và b, nén độ sáng, để nguyên nét đen. Xem phóng to trước rồi mới xem cỡ điện thoại.
96. **Đạo cụ nhỏ hay đổi hình thì cắt một mẫu dán lại.** Đèn và dây đeo của Mực lấy từ khung 2:04; băng má luôn trắng ngà. Trẻ con đứng phía sau mặc áo khác màu Mực (không xanh bạc hà, không xanh dương nhạt), không là người đọc tưởng Mực.
97. **Dấu giày phải lõm xuống:** ánh sáng từ trên, `sang=(-.12,-.95)` trong `dau2.in_dau`. Lời nói "xoá sạch" thì chữ X phải mất hẳn, chỉ chừa vành mũi giày.
98. **Khung đứng xa phía sau lưng** hay bị quần be, phao hình thùng. Quần đổi về nâu đậm (a 5–11, b 4–17 theo độ sáng); phao sai hình thì chép phao đúng trong cùng khung, lật ngang cho đúng hướng đèn.
99. **Đồng hồ của Khơi luôn ở cổ tay TRÁI Hến.** Hến quay mặt về người xem: bên phải ảnh. Hến quay mặt sang trái: cánh tay gần. Nhìn từ sau lưng hoặc nhìn theo mắt Hến: bên trái ảnh. Máy vẽ không nghe `left wrist`, nên cứ chọn ảnh đẹp rồi xoá, vẽ lại bằng code trên vùng phóng to 3 lần (vẽ thẳng cỡ nhỏ thì mặt số thành cục đen).
100. **Ông Đèn hói đỉnh đầu, tóc trắng hai bên, một chỏm sau gáy.** Ghi `bald on top`; ghi `bald crown` thì máy vẽ vương miện. Tóc mọc kín đỉnh thì tô da theo đường viền đầu, rồi mọc một mảng tóc răng cưa liền, không viền từng sợi.
101. **Đạo cụ lớn dùng một bản vẽ cho cả truyện.** Vỏ tù và ốc chỉ có một bản gốc, mọi khung thấy nó đều cắt người ra dán trước bản đó. Buồm của Tép: vải kem, đúng MỘT mảng cam.
102. **`side by side` với cận mặt hay ra ảnh chia đôi.** Hai nửa khác nền thì kẻ hẳn một khe ở giữa cho thành khung đôi, hoặc ghi `one continuous background, no split screen`.
103. **Mắt là thứ người ta nhìn đầu tiên.** Mắt Hến hay ngả nâu, xám. Sửa hết một lượt: `mau_mat.py 2:04 9:16 …` (tự tìm mặt, chỉ đổi màu tròng mắt, ghi thẳng vào `out/`, xuất tờ trước/sau `.may-ve/xuong-mat.jpg`). Nhiều người trong khung thì thêm số thứ tự mặt: `10:21:1`. Mặt nằm nghiêng máy không nhận ra thì khoanh tay vùng hai mắt: `5:04:@trái,trên,rộng,cao`. Khung dựng lại bằng `dung.py` thì chạy lại.
104. **Từ tiếng Anh hai nghĩa ra vật lạ:** `duck behind` ra con vịt, `crown` ra vương miện. Viết `crouch down behind`, `top of the head`.
105. **Xoá vật, đổi nét mặt thì dùng klein** (`ve-may.py`, sửa ảnh): "Remove the duck… she is terrified, mouth wide open". Giữ nguyên cả tranh, chỉ mất màu mắt, chỉnh lại bằng Lab.
106. **Người to so với thuyền thì thu nhỏ người:** cho klein xoá người ra khỏi khung, lấy hiệu hai ảnh làm mặt nạ, dán lại người cỡ 0,76 đúng mép thuyền.
107. **Câu nói của người ngoài khung đừng đặt trên đầu người trong khung.** Người đọc gán ngay cho người đang thấy. Dời câu đó sang khung có chỗ người nói đang đứng, đuôi bong bóng chỉ ra mép ảnh.
108. **Hô rồi mới làm:** khung hô "Căng buồm!" thì buồm còn cuộn, khung sau mới bung. Tranh đi trước lời là người đọc phải lật lại.
109. **Đừng dán giọt nước rời lên ảnh đẹp.** Hai người chấm đều thấy giả. Muốn ướt thì vẽ lại từ đầu với `wet hair, wet clothes`.
