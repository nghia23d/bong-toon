# 3a. Mẫu prompt: vẽ đúng ngay lần đầu

Đọc khi: viết lời tả cho bất kỳ khung nào, truyện nào. Một trang này là đủ để viết; muốn biết vì sao có từng luật thì xem các điều ở `3b-anime-may-mac.md`.

Rút ra từ 14 chương Dấu Giày Dưới Đáy Biển (hơn 380 khung, vẽ lại nhiều lượt). Phần lớn lỗi đến từ lời tả, không phải từ máy vẽ.

## 1. Khung câu lệnh

```
<thẻ đếm người>, <món dễ mất: orange scarf>, <dáng>, <cỡ khung>, <góc máy>, <giờ>, <nơi chốn>, <nền phía sau>.
The girl: {hen}, <áo quần đủ từ trên xuống>, <biểu cảm bằng thẻ>.
The boy: {tep}, <áo quần>, <biểu cảm>.
<Một câu thường: ai làm gì với ai, món đồ nối với cái gì.>
```

Ví dụ:

```
1girl, 1boy, orange scarf, standing, cowboy shot, from side, night, dark background, dried seabed, dark brown matte soft mud ground.
The girl: {hen}, thick dusty orange scarf wrapped around neck, cream collared shirt, shirt tucked into trousers, loose baggy brown trousers, brown belt, tall smooth black pull-on knee boots, shouting, wide open mouth.
The boy: {tep}, open mustard yellow jacket, teal collar, plain white t-shirt, bare neck, loose baggy brown trousers, smooth black pull-on boots, scared, wide eyes, sweat.
The girl pulls the boy forward by his wrist.
```

- Chữ tả nét, mặt và tóc nhân vật tự chèn từ `world.json` và `bible.json`. Trong lời tả chỉ ghi `{hen}`, đừng tả lại mặt.
- Cùng một lỗi mặt lặp ở nhiều khung thì **đọc lời tả gốc trong `bible.json` trước**, đừng vá từng khung. Ông Đèn mũi to suốt mười chương vì lời gốc ghi `big round red nose, plump wrinkled cheeks`. Lời gốc phải tả đúng tờ mẫu `portrait.png`, sửa xong thay luôn trong các việc đang chờ ở hàng vẽ.
- Áo quần và đồ vật dùng **thẻ cố định**: `{hen.nua}`, `{hen.ca}`, `{@xuong-tep}`, cách khai ở `1a-nhanh-va-chuan.md` mục 4. Đừng chép tay: bỏ sót chữ nào là máy tự chế chữ đó.
- Một khung một hành động. Tối đa ba người thấy mặt, ba món đồ.

## 2. Trước khi viết khung đầu tiên của truyện mới

1. Mỗi nhân vật khác nhau ở **ba thứ nhìn xa vẫn thấy**: kiểu tóc, màu áo, một món đeo. Màu áo hai người hay đi cùng nhau phải khác hẳn.
2. Áo quần đơn giản, ít lớp, không hoa văn. Mỗi nhân vật một bộ cho cả truyện.
3. Món nào quay lại nhiều lần (đèn, đồng hồ, thuyền, búa, nhà) thì viết **một cụm chữ cố định**, khai vào `world.json → anime.vat` để gọi bằng `{@tên}`, thêm luật soát ở `anime.soat`, và cắt sẵn một hình mẫu để dán.
4. Vật khổng lồ hoặc manh mối của cốt truyện thì chốt **một bản vẽ gốc**, các khung sau cắt người dán vào bản đó.
5. Vật lớn chỉ xuất hiện vài khung (mỏ neo, cây cầu, chiếc xe) vẫn phải ghi **màu và chất liệu**: `huge rusty dark brown iron anchor`. Thiếu màu thì ba khung ra ba màu.
6. Người phụ có mặt từ hai khung trở lên cũng phải có **màu áo cố định** trong `bible.json`. Bác Nhơn hiện ba khung mà áo từ xanh két thành tím (7:13, 7:14).
7. Tờ mẫu `characters/<id>/default.png` phải là **người đang có trong truyện**. Đổi dáng nhân vật thì thay luôn tờ mẫu, kẻo người chấm so với bản cũ (ông Đèn, bác Nhơn).
8. Ghi rõ vật nào đeo tay nào, sẹo bên nào, tóc rủ bên nào. Máy không nghe `left`, `right`; ai soát tranh phải nhìn bảng này.

## 3. Mẫu theo loại cảnh

| Cảnh | Chữ dùng |
| --- | --- |
| Cận mặt | `1girl, solo, portrait, face focus, <giờ>, blurry <nơi chốn> background` + `hands out of frame` |
| Hai người nói chuyện | `upper body, from side, face to face, one continuous background` |
| Chạy thoát thân | `running, leaning forward, speed lines, terrified, screaming, wide open mouth, sweat`; bỏ đồ cầm tay |
| Nhảy | `from side, jumping, midair, both feet far above the ground, one knee up` |
| Cả người nhìn từ sau | `from behind, full body`, chỉ tả tóc và áo, thêm `slim adult proportions, long legs` kẻo ra trẻ con |
| Đám đông | `crowd, from behind, wide shot`, rồi kể từng kiểu người: `an old woman with a headscarf, a fat man with a mustache` |
| Bàn tay, món đồ | `close-up, hands focus, head out of frame`, chỉ tả tay áo và món đồ |
| Đêm ngoài trời | `night, starry sky, dark background` ngay câu đầu |
| Đêm trong nhà | `indoors, night, dark interior, <vách gì> background` |
| Người già | `old man, 70 years old, long wrinkled face, deep wrinkles, hollow cheeks`; bỏ thẻ mắt to, mặt tròn |
| Khóc, sợ, giận | thẻ rõ: `crying, tears`, `gritted teeth, wide eyes`, `shouting, angry eyes`. Tả tâm trạng bằng câu văn là mặt tỉnh bơ |

## 4. Chữ gây hoạ

| Đừng viết | Máy vẽ ra | Viết thay |
| --- | --- | --- |
| `On the left the girl… On the right the boy…` | tranh cắt hai ô | `The girl: … The boy: …`, câu cuối nối hai người |
| `without`, `not`, `never` | đúng thứ muốn bỏ | tả thứ thay vào đó |
| `as big as a tent` | cái lều | `bigger than a house` hoặc cho nó làm nền |
| `duck behind`, `bald crown` | con vịt, vương miện | `crouch down behind`, `bald on top of his head` |
| `column of water` | cột đá | `geyser of foaming sea water with spray` |
| `row of posts` | cả cánh đồng cọc | `three posts, far apart` |
| `wet mud` ban đêm | mặt nước | `dark brown matte soft mud ground` |
| `lantern`, `lamp`, `bowl` | mỗi khung một kiểu | cụm cố định của truyện |
| `boots`, `trousers` | ủng thấp, ủng buộc dây, quần bó | `tall smooth black pull-on knee boots`, `loose baggy trousers` |
| `big`, `muscular`, `tall` cho người phụ | mặt khác hẳn | chỉ dùng chữ trong `bible.json` |
| `glowing blue light` khi cận mặt | lửa xanh | `dark, blue theme` |
| tên nhân vật | chữ viết lên tranh | `{ten}` hoặc `the girl` |
| `villagers`, `crowd`, `men` mà không tả áo | áo vét, sơ mi công sở, giày thể thao | `fishing village people in plain loose collarless cotton shirts, barefoot` |
| `street`, `alley` ban đêm | cột điện, dây điện | thêm `old wooden houses, clean night sky with stars` |
| `fishing shirt`, `fisherman shirt` | áo thun polo có cổ, có túi | `plain loose collarless off-white cotton shirt with wide sleeves` |
| `a tiny lantern light far away` | cây đèn lồng khổng lồ trên tảng đá | `one tiny white round lighthouse tower on a small dark island on the horizon` |
| mặt dây chuyền (`shark tooth necklace`) | mỗi khung một hình | để máy vẽ dây, mặt dây vẽ bằng `rang_ca.py` |
| `a thick round pillar in the middle of the wheel` (bộ phận máy móc tả rời) | cái ống khói đứng một mình | cắt đúng vật đó từ khung đã vẽ cả bánh xe, nhờ klein thêm vết nứt (7:17) |
| người lớn 40 tuổi, dáng hơi gầy, đứng một mình | thiếu niên mắt to | `mature male, adult man, 42 years old, strong jaw, narrow eyes`, khung nửa người (7:18) |
| `lighthouse`, `island`, `shore` trong cảnh biển đã cạn | mặt biển đầy nước có bóng đèn, sai chuyện | thêm `dry dark brown seabed reaching to the horizon` (7:21, 7:26, 11:05) |
| `both hands cupped around his mouth` | hai tay ngửa ra xin ăn, hoặc nắm khăn | `both arms raised high above his head, arms up, spread fingers`; đừng thêm `waving` vì mặt sẽ tươi cười, thêm `v-shaped eyebrows, serious, desperate` (11:17) |
| `villagers with orange lanterns` ở phía xa | dây đèn lồng đỏ, nhà cửa mọc lên giữa đáy biển | `adult villagers run across a wide empty plain of dark brown mud reaching to the horizon` (11:17, 11:20) |
| `two villagers lean back` trước cột nước | hai đứa nhỏ đứng ngắm | kể năm người lớn, từng người một dáng, `frozen pose, one leg raised` (11:19) |
| `from above` với cô gái trẻ | trẻ con | `eye level` |
| `1girl, 1boy` mà tả người nam trước | hai người đổi áo cho nhau | thẻ đếm ghi ai trước thì **tả người đó trước** (12:18); `soat-prompt.py` tự bắt |
| `slim bald man` | cậu bé trọc đầu | `the bald man, mature male, adult man, 42 years old, broad shoulders, black goatee` (12:10) |
| cảnh cận mặt mà nhắc `small sailboat` ở nền | chiếc thuyền đồ chơi để trước ngực | bỏ thuyền khỏi lời tả, tả `blurry background` (12:05) |
| `balcony of a white lighthouse` | mọc thêm một ngọn hải đăng ở xa | `high stone balcony with a white railing` (12:08b) |
| cận bàn tay mà không tả nền | nền trắng tinh, có khi kèm chữ ký giả | `black rock wall fills the whole background` (12:22) |
| ông già lùn, `from below`, cả người | em bé có râu | `eye level, upper body`, tay cầm đồ to ngang ngực (12:16, 12:24) |
| `sea stands up like a wall` | bức tường gạch hoặc tấm lưới | `one gigantic dark wave with white foam crest curling high above` (12:26) |
| người ngồi trong nhà mà không tả nguồn sáng | nắng ấm qua cửa sổ, dù truyện đang nửa đêm | `night outside the window, lit only by a small oil lamp` |
| `row of villagers in sailboats` | một người nhân thành cả dãy, đèn lồng nổi trên mặt nước | tả **một** xuồng ở gần với 4, 5 người khác tuổi, khác áo, kể từng người (13:07) |
| `sail still rolled up` | buồm vẫn căng | `bare wooden mast, the sail rolled up into a thick bundle lying along the boom` (13:05) |
| `ruined town` | nhà sáng đèn, dân đứng hai bên đường | `abandoned, broken black empty windows, collapsed roofs, empty street` (13:12) |
| một người ném, một người bay, một người chụp trong cùng khung | sai người bay | nhìn bằng mắt người chụp: `pov, pov hands`, hai người còn lại nhìn thẳng về phía mình (13:22) |
| `1girl, 1boy` với bà già và anh thanh niên | vẫn đổi áo cho nhau, bà hoá trẻ, dù đã tả đúng thứ tự | tách thành hai khung, mỗi khung `1boy, solo` hoặc `1girl, solo` (14:06) |
| `wide view through open door`, `open window` trong nhà làng chài | nhà cao tầng ở chân trời | tả rõ thứ ở ngoài: `calm sea and pale sky outside` (14:13, 14:15) |
| cậu bé đứng cạnh cô gái | cậu bé cao bằng hoặc hơn cô | `child, short, the top of his head reaches her shoulder` (14:02, 14:05) |
| hai chị em ngồi ngang nhau, cận | cậu bé vai rộng, cao hơn chị | `small child, 9 years old, tiny body, narrow shoulders, height difference, much shorter than her` (14:25b) |
| cả làng quây quanh nồi, xuồng chở chục người | mặt giống nhau, nét khác cả truyện, bị chấm 5,5 | bỏ đám đông: hai khung cận, mỗi khung hai người, lời dẫn kể phần còn lại (13:20, 14:25, 14:25b) |
| rót dầu, rót nước vào vật khác | dòng chảy ngược chiều | vẽ lúc vừa rót xong: hai tay đặt cạnh đèn, dầu đã đầy (14:10) |
| `clay stove` | bếp ga có núm vặn, lửa xanh | klein cũng không đổi được bếp: cắt khung lên trên núm vặn, nhuộm lửa xanh thành cam bằng code (14:11) |

## 5. Việc không nhờ máy vẽ

Vẽ khung chừa chỗ rồi làm bằng code: chữ khắc, giờ trên đồng hồ, dấu giày, vết sẹo, vệt máu, dây chăng ngang, bóng làm manh mối. Công cụ ở mục "In thêm" của `3b`.

Sửa một chỗ trong tranh đẹp (xoá vật thừa, thêm người ở xa, đổi nét mặt, kéo người cao lên): klein, rồi `dan_sua.py` để chỉ lấy đúng chỗ đó, còn lại giữ nguyên tranh gốc. Chỗ sửa lớn, cắt dán lộ mép: `ca_buc.py` lấy cả bức klein và kéo màu về bản gốc.

### Câu lệnh sửa tranh bằng klein

```
Change only <một thứ>: <thứ mới, tả đủ hình, màu, chỗ đứng>.
Keep everything else exactly the same: <mặt, tay, áo của từng người, nền, ánh sáng>.
```

- Mỗi lần sửa **một thứ của một người**. Tranh có hai người mà bảo sửa áo cô gái, máy sửa luôn áo cậu bé (4:12).
- Tả thứ mới cho đủ. `a simple wooden sailboat with one single tall mast and one huge plain dark navy triangular sail` ra đúng ngay; `change the ship` thì không.
- Khác Anima, klein hiểu câu xoá: `Remove the two white drawstrings`. Muốn đổi một vật thành trạng thái khác mà klein lờ đi (buồm căng thành buồm cuộn ở 4:21) thì ra lệnh xoá vật đó, đừng tả trạng thái mới.
- Cột buồm gãy: bảo `the mast is snapped off, only a stump is left` thì máy vẽ thêm khúc gãy mà vẫn giữ cột cũ. Làm hai bước: `Remove the sail, the tall mast and all the ropes completely. The boat becomes a simple open wooden rowing boat with a flat empty deck`, rồi cắt khúc gãy ở bản hỏng dán vào (13:24).
- Làm giỏi: thêm người, bỏ người, đổi thuyền, đổi buồm, thay món đồ, đổi dáng ngón tay. Làm dở: búa gỗ (ra cái chuỳ), dây thừng và bàn tay trong cùng một chỗ (mọc thêm tay), đổi màu (nhuộm cả áo). Mấy thứ đó làm bằng code.
- Thêm người **ở xa** vào cả bức thì klein đặt người thật to ở tiền cảnh. Cách đúng: **cắt góc tranh có chỗ đứng, phóng lên 832 px, sửa trên góc đó**, rồi thu nhỏ dán lại; mép thuyền, bờ tường cũ giữ nguyên để che chân (4:04, hai đứa núp trong xuồng). Lỡ có người vẽ đẹp mà to quá thì cắt ra, thu nhỏ bằng `cat_nguoi.dat` (4:04, Kình trên boong).
- Vật vắt qua mép (dây qua cửa sổ, áo trên lan can): klein cho đầu dây thõng về phía người xem. Lấy đoạn dây từ klein rồi cắt ở mép, phần sau mép giữ tranh gốc (5:05).
- Va chạm thì phải thấy **vật bị đâm**. `boat smashes into white coral` chỉ ra vài nhánh vụn; thêm `one big thick white coral tree standing at the right side, taller than the boat` mới hiểu là đâm vô cây (4:12).
- Đổi ngày thành đêm: klein nhuộm xanh lè cả mặt. Lấy bản klein làm lớp tối rồi trộn vào tranh gốc, nền 90%, mặt người 45% (5:04). Khung không có mặt nhìn thẳng thì gọn hơn: ghi thêm `a small oil lamp burning on the shelf`, lấy bản klein, kéo sáng `gamma 0,8` rồi cộng một quầng ấm quanh ngọn đèn (6:10).
- **Dáng người xấu mà nền đẹp: đưa hai ảnh mẫu.** `refs: [tranh gốc, một khung khác có người đó vẽ đẹp]`, câu lệnh `Replace the girl in the first picture by the slender young woman of the second picture, seen from behind in the same place and the same size: <tả đủ tóc, áo, quần, giày>. Keep everything else exactly the same as in the first picture: <kể nền>`. Khung 5:16 ra ngay lần đầu; ba lần trước chỉ bảo "tóc cao hơn, dáng người lớn hơn" thì klein lờ đi. Xong nhuộm lại quần bằng `quan_nau.py`.
- **Mặt một người lệch tờ mẫu (già hơn, tóc nhiều hơn, mũi to hơn): thay riêng cái đầu.** `refs: [tranh gốc, characters/<id>/portrait.png]`, câu lệnh `Change only the head of the old man in the first picture: he has the same cute round face as the old man in the second picture, <tả mắt, mũi, tai, râu, tóc>. <hướng nhìn, nét mặt trong khung này>. Keep everything else exactly the same as in the first picture: <kể áo, tay, đồ vật, người bên cạnh, nền>`. Ra đúng ngay hạt đầu (7:06, 8:05, 1:23), khoảng 175 giây. Rồi dán **chỉ cái đầu** bằng `dan_sua.py` và kéo màu da về màu da gốc, vì da của klein nhạt và ngả vàng hơn tay. Tả bằng chữ (`make him bald`) thì mất luôn búi tóc.
- **Món đồ phải giống khung khác (bó thư, bánh xe, cái hộp): đưa ảnh cắt món đó làm ảnh mẫu thứ hai.** `refs: [tranh gốc, ảnh cắt món đồ từ khung đã chốt, phóng lên 832 px]`, câu lệnh `Change only the papers the girl hugs: instead of the envelope box she holds the small bundle of old folded letters from the second picture`. Tả bằng chữ hai lượt vẫn ra hai kiểu thư, đưa ảnh cắt thì lượt đầu đã đúng (8:25).
- **Hai cánh tay chụm vào một bàn tay:** xoá hẳn một cánh, `Remove the boy's second forearm behind the jar: only his one near hand holds the jar` (8:13). Đừng bảo klein vẽ lại cho đủ hai bàn.
- **Người ở xa mặt non hoặc nhoè:** cắt ô vuông quanh người, phóng lên 832 px, tả lại đủ mặt, tóc, áo cổ cao, thắt lưng. Dán lại **chỉ phần người**; dán cả ô là lộ viền vì nền klein lệch màu (4:13, Kình trên thuyền).
- Hai chiếc giày, hai bàn tay lệch nhau: cắt vùng đó, phóng gấp đôi, bảo klein vẽ lại **cả đôi** `two matching tall brown boots with wide folded cuffs`, thu nhỏ dán lại (5:09). Đừng sửa một chiếc theo chiếc kia.
- Chất lỏng rót từ chỗ này sang chỗ kia (dầu vào đèn, nước vào ly): klein đẻ thêm cái chén. Vẽ khoảnh khắc **ngay sau đó**: bình nghiêng, một giọt cuối treo ở miệng (6:01), lời dẫn kể phần còn lại. Khung đã có tay cầm bình thì xoá hẳn: `Remove the raised hand and the jug`, rồi cắt cái bình đẹp ở khung khác đặt lên bàn, thêm bóng đổ (6:01, 6:17).
- **Cả đám mặc áo giống nhau, đoàn buồm khung thì nhiều màu khung thì toàn trắng:** đừng vẽ lại, nhuộm bằng mã trong nửa phút: `nhuom.py` (`nhuom` cho một vật, `dam_dong` cho cả đám). Màu phải dịu rồi mới nhận (5:23, 13:10, 13:12, 13:13).
- **Bàn tay to, thô, vẽ lại vẫn vậy:** cắt khung xuống dưới bàn tay bằng `noi.py catdau=…`, giữ cái đồng hồ hay món đồ cần thấy (5:18).
- Bàn tay đặt nhầm vào trong đồ vật: nói đồ vật đó **đựng gì** rồi mới nói tay ở đâu, `both hands hold the outside of the clay pot, the pot is full of white rice` (6:25).
- Đồ vật phải theo chuyện: `the lantern leans over and is sinking, its lower half is already under the mud` ra đúng ngay (5:13). Đèn đứng ngay ngắn mà lời nói chìm mất là người đọc bắt lỗi.
- Một vật xuất hiện ở hai khung thì khung sau **cắt từ khung trước** rồi sửa, đừng tả lại bằng chữ: cùng vật mà hai câu tả là hai vật khác nhau.
- `dan_sua.py` kéo lệch vài điểm ảnh thì sát mép tranh có dải soi gương. Soi hai mép ở cỡ lớn; có thì cắt bỏ 10–20 điểm ảnh rồi phóng về cỡ cũ (7:05, 7:12).
- **Tóc có vệt trắng:** klein nhuộm trắng cả đầu, lần nào cũng vậy (7:29, 7:30). Khung có Khơi thì chỉ lấy phần nền bằng `dan_sua.py`, đừng lấy nguyên bức.
- Đổi chỗ nước thành đất khô: nói cả hai vế, `Remove the sea and all water reflections. … there is now a flat dry dark brown seabed`. Đổi mặt nước thành vực: `a huge deep dark round chasm with steep black rock walls, faint blue light glowing up from far below` ra đúng ngay (7:28).
- Biển ở nền phải thành đáy biển khô cho cả chương: khỏi nhờ klein, `can_bien.py` nhuộm từng mảng trong vài giây. Chỉ khoanh đúng mảng biển, đừng quét cả bức vì áo xanh, tóc đen cũng bị nhuộm (12:01 tới 12:07).
- Klein làm chắc tay ngay hạt đầu: xoá **một** vật to (cánh buồm, đám đông hai bên đường), đổi nhà sáng đèn thành nhà hoang, nét mặt đau dữ dội `gritted teeth, one eye shut, sweat` (13:02, 13:05, 13:12, 13:19). Làm không nổi: xoá tám cánh buồm nhỏ cùng lúc, bẻ gãy cột buồm. Hai việc đó chép mảng nền bên cạnh đè lên bằng code, nhanh hơn (13:01, 13:14).
- Khung không cho thấy điều lời dẫn nói (tay giữ dây nằm ngoài tranh) thì **cắt khung và sửa lời cho khớp tranh**, đừng vẽ lại (13:17).
- Tay vẽ đẹp mà nền trắng: tách nền bằng màu, đặt vào đó một mảng nền cắt từ khung khác cùng cảnh rồi làm mờ. Nhanh hơn vẽ lại mà ra như ảnh chụp cận (12:22).
- Hai khung cùng một chỗ, khác nhau một chi tiết (một ngọn đèn rồi mấy chục ngọn đèn): vẽ khung nhiều trước, khung ít làm bằng cách xoá bớt (12:13 từ 12:14).
- Dây giày, đường may, hoa văn mảnh trên mảng màu phẳng: khỏi vẽ lại, `xoa_net.py` xoá trong vài giây (7:30).
- Hai hạt một khung, khoảng 110 giây một hạt. Soát lại màu mắt, vạch lạc trên nền trời, số ngón tay.

## 6. Thứ tự làm, đừng đảo

1. Viết lời tả cả chương vào `ta-anh.json`.
2. `python3 tools/ve-anh/xuong/soat-prompt.py <chương>` cho tới khi báo sạch. Máy soát bắt các lỗi ở mục 1 và 4; luật riêng của truyện nằm ở `world.json → anime.soat`.
3. Đọc lời tả cạnh lời thoại: tranh có đủ thứ mà lời nhắc tới không, giờ và nơi có khớp khung trước không.
4. Dò **trạng thái sau biến cố**. Ai vừa ngã bùn, ướt, rách áo, mất đèn thì chép cụm chữ đó vào mọi khung sau, tới khi truyện cho thay đồ: `her trousers and the lower half of her shirt are stained with wet dark brown mud`. Máy vẽ quên ngay ở khung kế tiếp. Lời kể đừng hẹp hơn tranh: câu "khăn còn vừa đủ quấn cổ" (8:18) làm mười khung sau thành sai vì khăn vẫn có đuôi; đổi câu thành "khăn ngắn đi một khúc, vẫn quấn được" là khớp hết. Dò cả chiều ngược lại: qua một mùa thì vết thương phải lành, băng phải tháo.
   Đồng hồ cũng là trạng thái: lập bảng giờ của chương theo lời kể (5:18 ba giờ, 6:05 ba giờ hai lăm, 6:18 ba giờ bốn lăm, 6:19 bốn giờ mười lăm) rồi vẽ kim bằng `matdh.py`. Máy vẽ luôn cho 10 giờ 10. Mặt đồng hồ nghiêng theo tay thì vẫn vẽ số 12 **gần thẳng đứng theo tranh** (`g12` từ -8 tới 8): nghiêng 12 độ là người đọc đã đọc 12:35 thành 1:38 (11:07).
5. Vẽ thử **ba khung khó nhất** của chương, mỗi khung hai hạt. Đạt mới vẽ cả chương.
6. Hai hạt đều hỏng cùng một kiểu thì sửa lời tả hoặc đổi góc máy, đừng thử thêm hạt.
7. Vẽ xong chương nào, chạy `gom.py <id nhân vật>`: mọi khung có người đó nằm cạnh nhau, ô đầu là tờ mẫu. Áo lệch màu, đầu lúc hói lúc nhiều tóc, giày lúc buộc dây lúc trơn, dây chuyền đổi hình lòi ra ngay; xem lần lượt từng khung thì không thấy. Thứ nhỏ trên mặt (bông tai, sẹo, băng dán, tàn nhang) thì `bang_mat.py`: cắt mọi khuôn mặt lớn xếp thành bảng.
8. Gặp lỗi mới: thêm một dòng vào mục 4 và một luật vào `soat-prompt.py`. Lỗi đã có luật thì không được lặp lại.

## 7. Banner trang chủ (Codex, mỗi truyện hai ảnh ngang 3:2)

Kiểu áp phích mực in, dựng theo trang mẫu Nghĩa khen "ngầu" (28/12/2026). Luôn vẽ rời **nền** và **nhân vật nền trong suốt** (`transparent_background: true`), web tự ghép và cho mảnh bay chen giữa. Đoạn mở đầu dùng chung cho cả hai ảnh:

```
Graphic key art for a webtoon site banner, in the look of a bold hand-inked poster print: heavy confident black brush outlines of varying width, large solid black shadow shapes, flat colour areas in a strictly limited palette, crisp ink hatching only in a few places, clean and sharp, very little paper grain. Palette: <ba bốn màu của truyện>, warm cream, pure black.
```

- **Nhân vật** (kèm `default.png` làm ảnh mẫu): tả lại mặt, tóc, đồ theo `bible.json`; `three-quarter bust, chin low, eyes straight at the viewer`; một tay cầm **đồ vật của chính truyện** ngang mặt (lá thư, đèn bão, âm thoa, que thử hương), tóc và khăn bay về bên trái. Chốt câu: `The FIGURE layer: only the figure on a fully transparent background, from the chest up, the head about half of the picture height, only the bottom edge cuts the figure, nothing touches the left, right or top border, exactly five fingers on each visible hand.`
- **Nền**: `scenery only, no people, no animals. The left 55 percent is calm and dark enough for large white text; the big shape (moon, sun, wave, round window) sits right of the centre.` Hai lớp này còn ghép được thành bìa đứng (`ghep-bia.py`). Mỗi truyện một hình khối và một màu khác nhau.
- Nhìn lại trước khi dùng: màu lông, mốc nhận dạng có đúng bản mẫu không (hổ Mun lần đầu bị vẽ đỏ cam, phải ghi rõ mã màu nâu sẫm rồi vẽ lại); tóc, khăn có bị mép tranh cắt thẳng không.

## Soát lời tả trước khi vẽ (rút ra 29/12/2026, sau chín vòng chấm Kẻ Mượn Bóng chương 5)

- **Đang nói thì miệng phải trống.** Đừng tả "eating", "biting", "mouth full" ở khung có lời: người đọc nào cũng bắt lỗi "ngậm bánh mà nói". Tả cầm trên tay: `holding a half-eaten bun, one full cheek, talking`.
- **Món đồ quan trọng, pho tượng, căn nhà xuất hiện từ hai khung trở lên thì có một câu tả cố định** trong `world.json → anime.vat`, mọi khung gọi `{@ten}`. Tả rời từng khung là mỗi khung ra một hình.
- **Truyện xưa thì nói rõ đồ xưa**: `wooden mugs`, `fur hats`, `the inn stands alone`. Để trống là máy tự thêm ly giấy, mũ len, nhà cao tầng sáng đèn ngoài cửa sổ.
- **Cú nhảy, cú bay phải thấy mặt đất ở dưới** (`tiny village rooftops far below`), không thì nhìn như ngồi giữa trời.
- **Cảnh đánh nhau, ném, né: mỗi người một khung**, tả dáng mất thăng bằng và hướng vật bay. Hai người đứng cạnh nhau trong một khung là ra ảnh chụp chung.
- Nhân vật mất món gì ở khung này (giày, mũ) thì khung sau cũng không có. Không cần thì đừng cho mất.
- **Góc máy phải đổi luôn tay.** Hai người lạ cùng chấm tranh 6,5 và 7 vì "khung nào cũng một người đứng nhìn thẳng", dù mặt vẽ đẹp. `soat-prompt.py` giờ báo khi: hơn ba khung liền đều chân dung nhìn thẳng, quá 45% chương là chân dung, dưới bốn cảnh rộng. Đổi bằng bốn mẫu đã chạy tốt:
  - Mở cảnh hoặc trước lúc cao trào: `very wide shot, from behind, one continuous background`. Người gần quay lưng ở `foreground`, người kia nhỏ, đứng xa, nhìn về phía mình.
  - Hai người nói chuyện: `over-the-shoulder shot`, chỉ tả lưng, tóc, vai áo của người quay lưng.
  - Ngại ngùng, rình, trốn: `peeking from behind a wooden sliding door, half of his body hidden`.
  - Ném, đấm, chỉ tay: `dynamic throwing pose, low angle, dutch angle, foreshortening`, tay vươn về phía người xem, vật bay kèm `white motion trails`.
- **Hỏi luật của truyện ở từng khung.** Mun không có bóng thì khung nào cũng phải xoá bóng dưới chân, kể cả hình in qua cửa giấy. Người bị thương tay trái thì đừng để tay đó ném. Hai khung liền nhau mà tay trái, tay phải, băng, kẹp tóc đổi bên là người đọc thấy ngay.
- **Đừng để giống nhân vật nổi tiếng.** Tóc xanh rêu cộng tàn nhang, búi nhọn cộng nét mặt lười là ra người của truyện khác. Thấy giống thì đổi màu tóc, bỏ chi tiết đó.
- **Chuyện quan trọng nhất chương phải nhìn tranh là hiểu, che chữ đi vẫn đoán được.** Cái bóng bị cắt chỉ rõ khi: người đứng trọn mình, bóng dài nằm giữa khoảng nền trống, cắt đúng một đường thẳng, phần nền sau đường cắt sạch như chưa từng có bóng.
- **Khung chốt của chương thì làm trước tiên và làm kỹ nhất.** Kẻ Mượn Bóng chương 5 kẹt bảy vòng chấm chỉ vì hai khung cho thấy cái bóng bị cắt. Ba điều rút ra:
  1. Để máy vẽ trọn hình rồi mới cắt, xoá bằng tính toán. Hình tự dựng bằng đa giác (nét đứt, bóng phẳng, hai nửa so sánh) bị chê "như cắt dán" ở cả ba lần thử. Vẽ 6 tới 8 hạt ở góc nhìn từ trên xuống, chọn tấm có cái bóng gọn, rồi `catbong` trong `va_anh.py` cắt và tự trả lại nền gạch: hai người đọc lạ đều khen đúng khung này. Khung kế tiếp chỉ cần phóng to chỗ cắt của chính tấm đó, khỏi vẽ thêm.
  2. Tránh cảnh mà chuyện lạ trông giống chuyện thường: người quỳ thì bóng vốn đã ngắn, cắt đi không ai thấy. Đứng thẳng, bóng dài về phía người xem, thiếu đầu thiếu vai thì thấy liền.
  3. Trước khi ráp cả chương, đưa riêng tấm đó (không chữ) cho một người lạ hỏi "nhìn thấy gì lạ?". Tốn chừng một phần sáu công của một lượt chấm cả chương.
- **Đồ vật quan trọng hiện ở nhiều khung thì chỉ được có một hình.** Cái bọc trên xe của Mơ (Sói chương 2) ra ba kiểu ở ba khung, cả hai người đọc đều bắt lỗi. Chọn bản đẹp nhất, `cat_vat` trong `va_anh.py` cắt thành vật mẫu, rồi `dat_vat` đặt vào mọi khung (tay ai đứng trước thì khoanh bằng `hinh`). Vật mẫu cất ở `.may-ve/ve-lai/<truyện>/vat/`, chương sau dùng lại.
- **Mỗi chương vài khung đủ mặt mọi người.** Người chấm nào cũng trừ điểm khi cả cảnh chỉ toàn chân dung từng người. Tả `wide shot, from side` hay `from above, high angle` kèm `one continuous background`, vẽ 2 tới 6 hạt là có tấm dùng được. Cận mắt thì vẽ khổ ngang 1248 × 704 rồi cắt thành dải.
- **Người ở xa cũng phải giống người ở gần.** Thầy Dù đứng xa mất râu, tóc đen là bốn người chấm liền bắt lỗi. Nhân vật có dấu riêng (râu, tóc buộc, nốt ruồi) thì vẽ đủ lớn để thấy dấu đó, hoặc quay lưng hẳn.
