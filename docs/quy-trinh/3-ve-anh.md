# 3. Vẽ ảnh

Đọc khi: vẽ bản mẫu nhân vật, vẽ hoặc vẽ lại khung.

**Chọn cách vẽ theo truyện, không trộn hai nét trong một truyện:**

| Truyện | Cách vẽ |
| --- | --- |
| Ai Nhốt Gió?, Tin Nhắn Lúc 23 Giờ 11, Mười Ngày Cuối Làm Vợ Chàng, Hổ Phải Thua, Thuê Anh Xin Lỗi Em | A. Codex (tốn credit gói ChatGPT) |
| Dấu Giày Dưới Đáy Biển, truyện mới có nét riêng | B. Máy Mac (miễn phí) |

Nét vẽ (STYLE, MOOD, AVOID) của mỗi gói: `docs/the-loai/<gói>.md`, bản máy đọc `tools/ve-anh/goi/<gói>.mjs`. Truyện chọn bằng `TRUYEN=<slug>` trước lệnh; không đặt là Ai Nhốt Gió?.

## A. Vẽ bằng Codex

```bash
TRUYEN=<slug> node tools/ve-anh/kiem-ve.mjs                        # soát lỗi trước, miễn phí
CHI=<slug> XEM=0 DOI=1 bash tools/ve-anh/ve-con-thieu.sh 5         # vẽ mọi khung còn thiếu, 5 luồng, rồi tự nén
```

- `CHI` bắt buộc: danh sách truyện được vẽ. `DOI=1` vẽ hai khung một ảnh, tốn nửa credit, khung thấp hơn khoảng 11%. `XEM=0` không để Codex tự soát, rẻ hơn khoảng 40%; người chấm bắt lỗi sau.
- Muốn tự chọn khung nào vẽ, khung nào chung một ảnh: `TRUYEN=<slug> bash tools/ve-anh/ve-cap.sh <chương> "05+16 07+08 21"`. Dùng khi máy Mac vẽ phần lớn, Codex chỉ vẽ khung khó, hoặc khi muốn ghép đôi cho khéo: `TRUYEN=<slug> node tools/ve-anh/ghep-cap.mjs <chương> 4` in sẵn 4 dòng, mỗi dòng cho một phiên. Mỗi phiên tối đa 4 ảnh, dài hơn thì phần chữ đắt dần. Đo 24/12/2026: một ảnh (hai khung) tốn khoảng 1,4% cửa sổ 5 giờ, 0,23% tuần.
- **Vẽ lại một khung:** đổi trường `image` trong `script.json` sang tên mới (`18` → `18b`, giữ ảnh cũ), sửa mô tả, chạy lại lệnh trên.
- **Đổi prompt, cờ hay cách gộp thì thử nhỏ trước:** một chương, ít nhất hai lô, đo bằng `tools/ve-anh/do-token.py`, đạt (≤ 2,5 credit phần chữ mỗi lệnh vẽ) mới chạy song song. Không giết luồng giữa chừng: ảnh dở mất, credit vẫn trừ.
- **Truyện mới:** vẽ chương 1, dừng lại soát, đạt mới vẽ tiếp.
- Hết credit thì mọi luồng tự dừng (cờ `logs/.dung`). Một lần nạp lại vẽ được khoảng 130–170 khung.
- Công cụ vẽ nhận tối đa 5 ảnh mẫu; script tự chọn theo thứ tự nhân vật, đồ vật, nơi chốn, mẫu nét. Không đính kèm ảnh bằng `-i`: bị gửi lại ở mọi lượt, rất tốn.
- Codex ở `/Applications/ChatGPT.app/Contents/Resources/codex-cli/bin/codex`. Lượt vẽ xong script tự dọn ảnh tạm của Codex.

## B. Vẽ bằng máy Mac

Hai model, miễn phí cả hai:

| Model | Chạy bằng | Dùng khi |
| --- | --- | --- |
| **Anima** 2B, chuyên truyện tranh (`ve-anime.py`) | tả bằng chữ kiểu tag, không nhận ảnh mẫu; khoảng 60 giây một khung 832×1120 | cần nhân vật đẹp: tự chấm 8,8–9 so với 7,3–7,8 của klein trên cùng nhân vật (24/12/2026) |
| FLUX.2 klein 4B (`ve-may.py`, `ve-may.sh`) | nhận tới 5 ảnh mẫu, sửa được ảnh có sẵn | cần đúng một món đồ, sửa một chỗ trong tranh, vẽ người theo ảnh mẫu |

**Hàng vẽ chạy nền cả ngày, không giành máy với người đang dùng:**

```bash
nohup caffeinate -is bash tools/ve-anh/hang-ve.sh >> .may-ve/ve.log 2>&1 &    # một hàng cho cả hai model
```

- Bỏ việc vào `.may-ve/viec/<thứ tự>-<tên>.jsonl`, mỗi dòng một ảnh, `out` ghi đường dẫn tuyệt đối. Tên có `.anime-turbo.` thì vẽ bằng Anima, còn lại là klein. Các trường của mỗi dòng ghi ở đầu `ve-anime.py` và `ve-may.py`.
- Chỉ vẽ khi không ai chạm máy 5 phút, swap dưới 10 GB, ổ còn trên 12 GB; có người chạm thì trả máy sau tấm đang vẽ. Dừng hẳn: tạo `.may-ve/DUNG`. Vẽ cả lúc có người dùng: `.may-ve/CU-VE`. Đừng nới các mức này, máy 16 GB từng treo vì chúng.
- **Vẽ lại cả chương bằng Anima thì theo `3b-anime-may-mac.md`** (lời tả ở `ta-anh.json`, soát, chọn hạt, in thêm, ráp).
- **Anima, cách làm một chương chưa có `ta-anh.json`** (vẽ ra thư mục mới, chọn xong mới chép đè; không ghi `RA=` là vẽ đè thẳng lên PNG đang dùng):

  ```bash
  TRUYEN=<slug> RA=.may-ve/ve-lai/ch01 HAT="7 22" node tools/ve-anh/tao-prompt-anime.mjs 1 > .may-ve/viec/10-ch01.anime-turbo.jsonl
  ```

  Đang vẽ lại cả truyện đã đăng: để kịch bản mới ở `.may-ve/ve-lai/kich-ban/chNN.json`, chạy lệnh trên kèm `KB=.may-ve/ve-lai/kich-ban`, duyệt xong chương nào mới chép kịch bản và ảnh chương đó vào cùng lúc. Sửa thẳng `script.json` là chữ trên web lệch với ảnh cũ.

  Mỗi người được tả bằng đúng một bộ chữ ở trường `anime` trong `characters/<id>/bible.json` (`goi` cách gọi thay tên, `dau` mặt và tóc, `tren`, `duoi` quần áo theo phiên bản). Máy vẽ không nhìn ảnh mẫu, người giống nhau từ khung này sang khung kia là nhờ bộ chữ đó. Khung khó thì viết riêng lời tả ở trường `anime` của khung trong `script.json`.
- **Cảnh khó, hoặc một vật phải y hệt giữa nhiều khung: dựng thô rồi cho máy tô lại** (28/12/2026, cái cổng làng của Kẻ Mượn Bóng). Cắt đúng món đó từ khung đã đẹp, bẻ phối cảnh, xếp vào chỗ mới bằng `cv2` (mép răng cưa, màu lệch cũng được), rồi thêm hai trường vào dòng việc: `"anh": "<đường dẫn khung thô>"`, `"manh": 0.45`. Máy vẽ lại viền và bóng cho liền mà giữ nguyên hình; 0,6 trở lên thì hình bắt đầu đổi. Mất nửa thời gian vẽ mới. Lời tả viết như một khung thường, tả đủ các món trong tranh.
- **Người cao lêu nghêu, đầu nhỏ, chân dài (hay gặp ở nam mặc áo choàng đứng toàn thân):** đếm số đầu, trên 8 là sai. Khỏi vẽ lại: ép dọc phần từ thắt lưng xuống còn 80%, rồi cắt đáy ngay trên bàn chân nếu hai bàn chân xoay hai hướng. Lần vẽ sau ghi "7.5 heads tall, natural proportions" và ưu tiên khung nửa người.
- **Cả truyện da ngăm vì máy tự tô:** bật `"da_sang": 1` trong `world.json → anime`, `rap-gon.py` tự gọi `da_lut.py`. Chỉ hợp truyện nền nhạt; nền gỗ, hoàng hôn thì dùng `sang-da.py`.
- **Mặt tối, da xỉn:** `sang-da.py <vào> <ra> 0.2..0.4 x,y,rx,ry …` làm sáng da trong các vòng elip, chừa tóc và áo. Tốt hơn là ghi sẵn "pale fair skin" trong hồ sơ nhân vật chính.
- **Anima, luật rút ra ngày 24/12/2026:**
  0. **Tả bằng thẻ ngắn kiểu Danbooru** (`1girl, solo, from below, night, harbor, …`), chỉ hành động là một câu thường. Cùng nội dung mà tả bằng câu dài thì người đứng đơ, mặt ra truyện Mỹ. Bộ thẻ nét đẹp nhất đã thử là mặc định trong `tao-prompt-anime.mjs`, truyện nào cần nét riêng thì ghi ở `world.json → anime.dau` ("manhwa, webtoon, otome game, delicate features, thin lineart, airbrushed shading"; đã so từng cặp với bộ "official art, key visual, game cg": bộ kia hay có vệt lạ trên mặt và cỏ viền trắng); ánh sáng, nơi chốn đổi sang thẻ ở `anime.sang`, `anime.nen`. Thêm `cfg 2` với câu cấm không đẹp hơn mà lâu gấp đôi.
  1. Chữ tả nét vẽ đứng **đầu** câu. Để cuối câu thì viền dày, tô gạch chéo như truyện Mỹ.
  2. **Không đưa tên nhân vật** vào lời nhắc, nó viết tên lên tranh.
  3. "wavy" ra tóc xoăn, "ribbon" ra nơ tai thỏ, "huge eyes" hay "big ears" ra trẻ con đầu to. Tả bằng chữ khác.
  4. Áo cổ chéo phải ghi "collar closed at the neck", không thì cổ khoét sâu.
  5. Tô đè lên tranh cũ (`anh` + `manh` 0,6) giữ bố cục nhưng giữ cả nét dày, da tối của tranh cũ: chỉ dùng cho khung không người. Khung có người thì vẽ thẳng từ chữ, rồi đặt lại bong bóng.
  6. Bản turbo không đọc câu cấm (`am`): muốn bỏ thứ gì thì tả thứ thay vào.
  7. Áo quần càng đơn giản càng ít lệch giữa các khung.
  8. Khung chỉ có bàn tay, bàn chân: ghi `only her two hands visible` ở `expression`, trình tạo sẽ bỏ hết chữ tả mặt, tóc.
  9. **Nét đã được chủ web duyệt (24/12/2026): anime Nhật**, mắt đẹp, tóc mảnh, màu dịu. Bộ thẻ ở `world.json → anime.dau` của Dấu Giày Dưới Đáy Biển. Đã thử và bị chê "kỳ kỳ, dị dị": nét nửa giống người thật (`semi-realistic, realistic proportions`), dù người chấm máy cho nét đó điểm tự nhiên cao hơn. Mắt chủ web quyết định.
  10. **Máy hay đặt nắng phía sau** nên mặt xám. Vẽ xong chạy `tools/ve-anh/sang.py` (mức 1.0 cảnh ngày, 0.7 cảnh đêm): sáng mặt, thêm quầng sáng nhẹ, đổi nét đen thành nâu tím. Không tả màu rực: khăn `dusty orange`, áo `cream`, trời `pale sky`.
  11. Chân dung lấy từ ngực trở lên, `hands out of frame`: bàn tay là chỗ hỏng nhiều nhất.
  12. **Soát lời tả trước khi vẽ cả chương** (24/12/2026: 272 trên 374 khung phải viết lại; trình tạo chỉ ghép chữ, không hiểu cảnh). Giao một agent mỗi hai chương, đưa kịch bản cạnh lời tả, soát theo mấy điều:
     - Thẻ đếm người đứng đầu phải đúng số người thấy trong tranh (`1girl, 2boys`, `crowd`); `solo` chỉ khi có đúng một người, kể cả người ngủ, người đứng xa.
     - Khung bàn tay, bàn chân: `close-up, hands focus, head out of frame`, chỉ tả tay áo. Khung nhìn từ sau lưng, người ở xa: chỉ tả tóc, áo, không tả mắt.
     - Không viết câu phủ định ("no faces"), tả thứ nhìn thấy. Nằm, bò, nhảy thì phải có thẻ dáng (`lying, on stomach`, `midair`).
     - Hai người: thẻ dáng, cỡ khung, giờ, **một** nơi chốn chung ở đầu, rồi "The girl: … The old man: …", cuối cùng một hai câu nối cả hai lại. Đừng viết "On the left, … On the right, …": tranh bị cắt thành hai ô.
     - Đám đông: `crowd, multiple boys, multiple girls, from behind, wide shot`, tả áo và nón. Người nhỏ li ti nhìn từ trên cao thành cọc, thành nến.
     - Khung không người: `no humans` và bỏ hết thẻ mắt, tóc, da, không thì tự mọc ra một cô gái.
     - Cảm xúc là thứ vẽ được (`tears`, `looking away`), không phải ý nghĩ.
     - Đoạn nhận dạng của nhân vật giữ nguyên từng chữ theo bible.
  13. **Bộ lấy mẫu quyết định nét, thẻ chữ gần như không.** `er_sde` (mặc định) cho viền đen dày, bóng gắt, chủ web chê "chưa chuẩn". `euler_a` cho nét mảnh, mềm, đúng anime Nhật: ghi `"may":"euler_a"` ở `world.json → anime.may`.
  14. **Ba bộ thẻ nét theo ánh sáng** trong `world.json → anime`: `dau` ngoài trời ban ngày, `dem` ban đêm, `trong` trong nhà, trong hang. Để thẻ `airy soft light, pale tones` ở cảnh đêm là trời sáng trưng.
  15. Người lớn tuổi: `handsome elder, slender face, large gentle eyes`, bỏ `wrinkles`, không thì mặt ra người thật. Áo da ra bóng loáng như cao su, ghi `wool coat`.
  17. **Ít vân, ít nét gạch** (chủ web dặn 24/12/2026): bỏ thẻ `highres, absurdres`, `detailed`, `delicate`, `fine hair strands`; dùng `simple soft shading, smooth clean coloring, smooth surfaces, minimal texture`. `sang.py` làm mịn thêm lần nữa.
  18. Việc trong hàng vẽ nên gộp từ 20 ảnh trở lên một file, đỡ nạp model nhiều lần.
  16. Bản duyệt chân dung chưa đủ: vẽ thử hai ba khung toàn thân, cảnh đêm, hai người rồi mới chạy cả chương.
- **klein vẽ cỡ lớn hơn** (1152×1536, khoảng 180 giây) rồi thu nhỏ thì nét mảnh và mặt đẹp hơn hẳn 832×1120.

### FLUX klein

```bash
TRUYEN=<slug> caffeinate -is bash tools/ve-anh/ve-may.sh 3 4 5     # vẽ khung còn thiếu của chương 3, 4, 5
TRUYEN=<slug> node tools/ve-anh/nen-anh.mjs                        # nén lên web, ve-may.sh KHÔNG tự nén
```

- FLUX.2 klein 4B, khoảng 75 giây một khung 832×1248 trên Mac M4 16 GB. Lần đầu tự tải khoảng 5 GB vào `.may-ve/`.
- **Vẽ lại một khung:** xóa PNG trong `chapters/chXX/out/`, chạy lại với `HAT=<số khác>`, rồi nén. `RA=<thư mục>` để vẽ thử ra chỗ khác.
- **Dễ sập máy.** Ngày 22/12/2026 máy treo rồi tự khởi động lại ba lần, vì ổ đĩa đầy: chỉ mục Spotlight hỏng, tự phình 90 GB (xem `mdutil -s /System/Volumes/Data`), ổ hết chỗ thì máy hết luôn bộ nhớ đệm. Script tự chờ khi swap quá 10 GB hoặc ổ còn dưới 12 GB (`may_ranh.py`). Đừng chạy hai model hay nhiều trình duyệt cùng lúc. Bị ngắt thì chạy lại đúng lệnh cũ, khung đã có được bỏ qua.
- Model chỉ đọc khoảng 512 token đầu nên prompt ngắn: hành động, `identity_keys`, hai câu đầu của STYLE. Mỗi khung **một hành động, tối đa hai nhân vật có bản mẫu**; người khác tả thẳng trong `action_en`.
- **Model này vẽ dở mấy thứ sau, tả cách khác ngay từ đầu:**
  - **Người ở xa: ra trẻ con đầu to.** Cảnh rộng thì bỏ hẳn người, hoặc tả "the small black silhouette of one adult woman", hoặc kéo máy lại gần (từ đầu gối, từ eo trở lên). Chỉ một người thì ghi "only one person in the picture".
  - **Hai người:** ghi rõ bên, "HEN on the left …, TEP on the right …", rồi đặt `x` của bong bóng đúng bên đó. Ôm, cõng, nắm tay hay hỏng: tách thành cận mặt và cận tay.
  - Người chìm nửa mình trong bùn, nước: "up to her chest" ra người đứng trên vũng. Tả phần nhìn thấy: "the whole lower half of the picture is mud, only her head, shoulders and arms stick out".
  - Chữ "lantern" trong `scene_tint`: đèn mọc khắp nơi. Khung không có đèn thì ghi "deep teal night, pale moonlight".
  - Ví người hay vật với con vật ("like a crab"): ra đúng con vật đó.
  - Nhắc tên đồ vật có bản mẫu là cả món hiện ra, xin cận cảnh cũng không được. Vẽ xong cắt đúng chỗ cần rồi phóng lại 832×1248 (Lanczos, làm nét nhẹ): đẹp hơn vẽ lại.
  - Đáy biển cạn, bến tàu lúc nước rút: ghi "dry dark mud, no sea, no water".
  - Môi chạm kèn, tù và, tẩu: ra cây kèn rời. Quay lưng, hoặc cho miệng khuất sau vật.
  - Dấu ủng trên đất: ra bàn chân hoặc chiếc ủng nổi. Đưa ảnh đế ủng làm ảnh mẫu rồi bảo "pressed DOWN into the mud".
  - Tường bếp, bảng: ra chữ vô nghĩa. Ghi "smooth blank plank walls".
  - Khung chỉ có bàn tay: bỏ trống `cast`, tả màu da và tay áo trong `action_en`, không thì ra đồng hồ lạ, tay nhợt.
  - Lỗi nhỏ trên ảnh đẹp (thừa chiếc ủng, cột đèn, da lệch màu) thì sửa điểm ảnh, nhanh hơn vẽ lại và không mất dáng.
- **Khung gần đẹp, chỉ sai một chỗ:** đừng vẽ lại từ đầu. Đưa chính khung đó làm ảnh mẫu thứ nhất, bản mẫu nhân vật làm ảnh thứ hai (cách viết dòng JSON ở cuối mục sau), prompt bắt đầu bằng "Edit Image 1: keep … exactly as they are. Only change …". Giữ được bố cục, trúng hơn vẽ mới. Khung Codex vẽ cũng sửa được cách này; máy làm mờ mặt thì chỉ lấy đúng chỗ cần bằng `ghep-sua.py`.
- **Lời nhắc tới cái gì thì khung đó phải thấy cái đó** (cái bóng bị chém, sợi bóng ở gót, lưỡi hái). Máy không vẽ được thì vẽ thêm bằng `xuong/net.py`: đa giác trơn, nét thon hai đầu, tô bóng đổ. Mắt có tròng quá nhỏ cũng vẽ lại bằng cách này, mặt sống hẳn lên (29/12/2026).
- **Vũ khí, đồ nghề: dùng từ máy quen** (`holding a scythe`), đừng tự ghép (`long crescent sickle`): từ ghép ra mỗi khung một món khác nhau.
- Khung được phép cao thấp khác nhau: cắt dải ngang cận mắt, cận chân, hoặc nối thêm trời phía trên để bong bóng khỏi che mặt. Web lấy đúng tỉ lệ ảnh; khung thấp hơn bề ngang chỉ đóng một dấu web ở mép.
- PNG gốc của truyện vẽ bằng máy không lên git: truyện mới thì thêm một dòng `truyen/<slug>/chapters/*/out/` vào `.gitignore`. Xong truyện thì xóa `out/` và `.may-ve/`.

## Giữ nhân vật, đồ vật, nơi chốn giống nhau

1. Ngoại hình viết một lần trong `characters/<id>/bible.json`: `appearance_en` (câu đầu nói rõ giới tính, loài: "VY is a WOMAN", "LOC is a small white FOX, not a person"), `identity_keys` (3–5 điểm bắt buộc), `versions` (`"<tên>": "chX-Y: mô tả trang phục"`). Script chèn nguyên văn.
2. `appearance_en` chỉ tả thứ cố định nhìn thấy được. Tật biểu cảm để ở `voice.json`: "hay nhăn mũi" từng thành vết xước trên mặt ở 25 khung.
3. **Bản mẫu lấn át chữ.** Chữ trong bible phải khớp ảnh `default.png`; sửa bible thì vẽ lại cả bản mẫu. Trang phục khác dùng từ 10 khung trở lên cần bản mẫu riêng `characters/<id>/<version>.png` (`ve-sheet.mjs` tự vẽ).
4. **Đồ vật lặp lại:** `props/<id>.json` gồm `id`, `name`, `appearance_en`, `keys`, `match` (cụm từ; khung nào có cụm này thì tự gửi kèm mẫu), `khong` (tùy chọn: khung có cụm này thì KHÔNG gửi, ví dụ đàn đang phủ khăn dùng mẫu khác) và `props/<id>.png`. Mỗi ảnh gửi tối đa 5 mẫu theo thứ tự nhân vật, nơi chốn có `"uu_tien": true` trong `world.json`, đồ vật, nơi chốn khác, mẫu nét.
5. **Nơi chốn lặp lại:** `places/<id>.png`, `id` trùng `world.json → places`. Khung có `background_en` bắt đầu bằng `visual_en` của nơi đó thì tự gửi kèm. Nơi thay đổi theo thời gian (cây trổ hoa, cổng mở dần): khai ở `world.json → theo_chuong`, khóa là chương `"1"`, khoảng chương `"2-6"`, hay khoảng khung `"3:1-15"`, giá trị là tên file khác trong `places/`; khóa cụ thể viết trước, file chưa có thì được bỏ qua.
6. Luật chung cho mọi khung (con vật nền, bên nào đeo dao): `world.json → draw_rules_en`.
7. Mọi nhân vật có mặt trong khung phải nằm trong `cast`, kể cả chỉ lộ bàn tay. Khung chỉ thấy tay thì tả lại màu áo trong `action_en`.
8. Sau chương 1, chọn khung đẹp nhất mỗi mood làm `style/anchor-<mood>.png`.
9. Chừa 12% trên và dưới khung không có mặt người để đặt bong bóng.
10. **Đừng gài dấu hiệu lệch một bên.** Codex luôn vẽ miếng vá, vết sẹo, hình xăm vào tay gần người xem, dặn "bên trái" cũng vậy: 14 trên 28 khung vẽ sai bên (24/12/2026). Cho cả hai bên giống nhau, hoặc chọn bên hay quay ra ngoài.
11. Màn hình điện thoại: dặn "completely blank lit screen, no bubbles", không thì nó vẽ sẵn bong bóng trống nằm lệch dưới tin nhắn của web.
12. Một món đồ chỉ hiện một lần trong khung: tả áo "đang mặc nửa chừng, người kia cầm phần còn lại" là ra hai cái áo. Tả lúc đã mặc xong.

**Bản mẫu nhân vật:** nền trắng, khổ ngang 3:2, gồm mặt trước, nghiêng, 3/4, sáu biểu cảm, một toàn thân. Vẽ từng tấm một.

Vẽ bản mẫu và bìa bằng Codex (mỗi lệnh chỉ vẽ tấm còn thiếu):

```bash
CODEX=/Applications/ChatGPT.app/Contents/Resources/codex-cli/bin/codex
VE="$CODEX exec -s workspace-write --skip-git-repo-check -C ."
TRUYEN=<slug> node tools/ve-anh/ve-sheet.mjs | bash -c "$VE -"                                    # characters/<id>/default.png
TRUYEN=<slug> bash tools/ve-anh/ve-vat.sh                                                         # props/, places/
TRUYEN=<slug> node tools/ve-anh/ve-bia.mjs | bash -c "$VE -i truyen/<slug>/characters/<id>/default.png -"   # portrait.png, ref/bia.png
```

Hai lệnh `ve-sheet`, `ve-bia` chạy một lượt ngắn nên được kèm ảnh mẫu bằng `-i`. Vẽ khung thì không.

Bằng máy Mac: không có lệnh sẵn, tự viết mỗi ảnh một dòng JSON `{"out": "<file.png>", "refs": ["<ảnh mẫu tuyệt đối>"], "prompt": "..."}` rồi:

```bash
RA=<thư mục thử> HF_HUB_OFFLINE=1 .may-ve/venv/bin/python tools/ve-anh/ve-may.py < viec.jsonl   # xem ưng mới chép vào đúng chỗ
```

## Script trong `tools/ve-anh/`

| File | Việc |
| --- | --- |
| `con-thieu.mjs` | Đếm khung còn thiếu của mọi truyện |
| `ve-con-thieu.sh`, `ve.sh` | Codex: nhiều chương song song · một chương |
| `ve-may.sh`, `ve-may.py` | Máy Mac, model klein |
| `ve-anime.py`, `hang-ve.sh`, `may_ranh.py` | Máy Mac, model Anima · hàng vẽ chạy nền · luật nhường máy |
| `tao-prompt.mjs`, `khoi.mjs` | Ghép prompt từ kịch bản, bible, world (hai cách vẽ dùng chung) |
| `kiem-ve.mjs` | Soát lỗi trước khi vẽ (`ve.sh` tự chạy) |
| `ve-sheet.mjs`, `ve-vat.mjs`, `ve-vat.sh`, `ve-bia.mjs` | Codex: bản mẫu nhân vật · mẫu đồ vật, nơi chốn · bìa và chân dung |
| `cat-chan-dung.py` | Cắt chân dung từ khung truyện đã duyệt theo `characters/chan-dung.json`, khỏi vẽ riêng; xong chạy `nen-anh.mjs`. Thiếu chân dung thì `npm run check` báo lỗi |
| `ghep-bia.py` | Ghép bìa đứng từ hai lớp banner, khỏi vẽ thêm. Thiếu bìa thì `npm run check` báo lỗi |
| `tach-doi.mjs` | Cắt ảnh đôi (`ve.sh` tự chạy) |
| `nen-anh.mjs` | Chỉnh màu, dấu chìm, WebP 800px vào `public/truyen/<slug>/`, ghi `src/data/anh.json`. Ảnh PNG mới hơn thì làm lại; `--lai` làm lại hết |
| `cham-anh.mjs` | Tạo bộ chấm ảnh (`5-cham-diem.md`) |
| `doc-thu.mjs` | Chụp trang đọc cỡ điện thoại, viết đề cho người đọc lạ (`5-cham-diem.md`) |
| `ghep-cap.mjs`, `ve-cap.sh` | Codex: gợi ý ghép đôi · vẽ đúng các cặp đã chọn |
| `hang-cap.sh`, `han-muc.py` | Codex: hàng đợi nhiều chương, tự ngủ khi hết cửa sổ 5 giờ, dừng khi chạm mức tuần · đọc hạn mức còn lại |
| `ghep-kim.py` | đặt kim và số lên mặt đồng hồ vẽ trống, theo `truyen/<slug>/kim.json`. Thêm `"tay": true` ra chữ viết tay, khoá `"lich"` in cả tờ lịch tháng lên tờ giấy trong tranh (có khoanh ngày, ghi chú); cách khai ở đầu tệp |
| `so-tay.mjs` | dựng trang "sổ tay" ghi manh mối hoặc sơ đồ, khỏi tốn lượt vẽ, theo `truyen/<slug>/so-tay.json`. Dùng khi người đọc thử kêu manh mối dồn nhanh |
| `xuong/rap-gon.py` | ráp một chương vẽ bằng máy Mac từ một bảng chữ: chọn hạt, nâng sáng, đặt bóng thoại (`3b-anime-may-mac.md`, bước 6) |
| `xuong/da-toi.py` | da nâu, da tím trong bóng tối → da sáng, khoanh vùng bằng đa giác sát da. Chừa mắt vàng, tóc nâu, khăn đỏ ra ngoài vùng |
| `xuong/da-hat.py` | làm sáng da theo **điểm gieo** `"x,y x,y…"` (điểm ảnh gốc), tự dừng ở nét mực, không loang ra áo hay tường. Dùng cái này trước, `da-toi.py` chỉ khi nét mực bị đứt |
| `xuong/net.py` | bộ cọ vẽ tay thêm lên khung bằng Python: `To(ảnh, 858)` rồi `.dan` (tô đa giác, nhanh), `.vien` (nét thon), `.nhan` (bóng đổ), `.mem` (quầng sáng); `mat()` vẽ lại mắt; `manh()` chép một món đồ từ khung này sang khung khác, để cây nến, cái đĩa, lưỡi hái giống hệt nhau |
| `xuong/doi-ao.py` | áo ngả xám, ngả xanh → màu kem chuẩn, giữ nét mực |
| `sang.py` | Chỉnh sáng, dịu màu, làm mịn tranh Anima, chạy một lần mỗi ảnh |
| `xuong/` | Xưởng vẽ lại cả chương: ra hàng, thẻ soát, nhận kết quả, ráp, đặt bong bóng, in dấu giày, đồng hồ (`3b-anime-may-mac.md`) |
| `ghep-sua.py` | Lấy một vùng từ bản máy Mac sửa ghép vào ảnh gốc, chỗ khác giữ nguyên |
| `nen-png.py` | Nén lại PNG bản mẫu trước khi commit, không mất điểm ảnh nào |
| `do-token.py` | Đo credit Codex, ghi `logs/token.csv` |
| `ve-het.sh` | Bản cũ của `ve-con-thieu.sh`, đừng dùng |

Sửa `tao-prompt.mjs` hoặc `khoi.mjs` xong phải chạy thử `node tools/ve-anh/tao-prompt.mjs <chương> | head`: lỗi cú pháp làm hỏng cả lượt vẽ.

**Vẽ lại một khung mà chỉ đổi một chỗ (Codex):** đổi tên ảnh cũ thành `out/KK.cu.png`, thêm vào khung đó trong `script.json` trường `"mau": ["chNN/out/KK.cu.png"]`, viết `action_en` là "the same picture as the reference scene picture, only … changes". Ảnh mẫu đứng đầu danh sách nên góc máy, nét mặt giữ nguyên. Xong thì xoá `mau` và ảnh cũ.

## Soát mỗi chương vừa vẽ (dính lỗi nào thì vẽ lại)

Ghép tờ tổng hợp, ảnh ≥ 400px mỗi khung, so với `action_en` và thoại:
- [ ] Đúng người, đúng `identity_keys`, đồ riêng đúng người đeo, đúng bên
- [ ] Đúng nơi, đúng hành động; điện thoại, thư quay mặt chữ về người đọc
- [ ] Hai tay, năm ngón, không tay thừa hay lơ lửng, không vết lạ trên mặt
- [ ] Không chữ, không da bóng kiểu 3D, nền không rối, đúng `scene_tint`

Lỗi lặp từ ba khung trở lên thì sửa bible, bản mẫu hoặc `draw_rules_en` trước khi vẽ lại. Sửa chữ thì grep hết cả `script.json`.

Đừng thêm hạt nhiễu, đừng hạ chất lượng WebP dưới 80 (Nghĩa chê "ảnh gai gai ghê quá").
