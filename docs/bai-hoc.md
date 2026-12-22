# Bài học

Mỗi dòng: lỗi đã gặp → cách tránh. Gặp lỗi mới thì cập nhật ngay. **Giữ gọn:** chỉ ghi điều sẽ lặp lại ở truyện khác; trùng thì gộp; đã thành luật trong `quy-trinh/` thì xóa ở đây; tối đa khoảng 40 dòng.

## Chữ

- AI tự chấm cao hơn thật khoảng 1 điểm (tự chấm 8,5, Codex chấm 7,5) → luôn để AI khác chấm; lượt "đọc như người mới" bắt nhiều lỗi nhất.
- Đổi thuật ngữ nhưng sót ở tên chương, câu móc, giới thiệu truyện, hồ sơ nhân vật → ghi từ cũ vào `glossary.json → _cam`; `npm run check` tự chặn.
- Hồ sơ nhân vật trên web lệch tranh (nón lá, áo thêu chớp không có trong tranh) → viết `cast[].look` từ `bible.json`, không viết từ trí nhớ.
- Thuật ngữ Hán Việt hiếm làm người đọc khựng → trong thoại dùng từ thuần, từ Hán Việt để ở tên riêng.
- **Bong bóng đặt sai người nói**: kịch bản viết trước khi vẽ hay đặt mặc định x=34 / x=66 → vẽ xong, soát bằng mắt từng khung có thoại (tờ lưới ảnh chụp), sửa `x`/`y` theo tranh thật. Đừng chỉ tin AI chấm: Codex cũng đặt nhầm (đảo dải trên/dưới).
- Codex chấm logic theo **trang truyện**, không theo `world.json`: luật hay động cơ chỉ ghi trong dàn ý bị coi là lỗ hổng → mọi luật dùng để phá án phải được một nhân vật nói ra trên trang trước khi dùng; tự rà danh sách lỗi vòng trước trước khi gửi chấm lại.
- Truyện bí ẩn: twist dễ lộ sớm nếu nhân vật "đánh lạc hướng" bị lật quá nhanh → cho nghi phạm giả một "bằng chứng" đứng vững 2–3 chương rồi mới giải thích.

## Hình

- Hạt nhiễu (film grain) cho "chất giấy in" làm ảnh web gai lợn cợn, nặng gấp ~4 (chủ dự án: "ảnh gai gai ghê quá") → đã bỏ ở `nen-anh.mjs` và prompt; đừng thêm lại. Muốn ảnh nhẹ thì hạ cỡ ảnh, đừng hạ chất lượng dưới 80.
- Tả chung chung ("đẹp", "ngầu") → model ra concept art bóng bẩy, nhiều chi tiết. Dùng STYLE BLOCK cố định + ảnh chuẩn nét + dòng CLEAN.
- Model vẽ nữ tóc dài thành nam, linh thú thành người (cả ở chân dung) → câu đầu bible nói rõ giới tính/loài; script tự thêm "ANIMAL PORTRAIT" cho con vật.
- Script tự chọn nhân vật lên bìa theo tên thư mục → bìa thiếu nhân vật chính. Luôn chỉ định `--main=` / `truyen.json → main`.
- Khung chỉ thấy tay / một phần người dễ bị vẽ sai trang phục → trong `action_en` tả lại màu áo, món đồ của người đó và thêm họ vào `cast`.
- **Dùng lại ảnh quá tay làm truyện chán** (Hương Cuối 44% reuse, chương 9 có 8 khung cùng một ảnh điện thoại; chủ dự án: "ảnh bị crop crop, không bằng bộ cũ") → luật cứng ở `quy-trinh/2-kich-ban.md` (≤25%, mỗi nguồn 1 lần). Thiếu credit thì vẽ đôi `DOI=1`, không lấy reuse bù.
- Reuse sai bối cảnh / cắt trượt người (ảnh điện thoại bệnh viện dùng cho cảnh ở nhà; 3.11 cắt trúng Vãn thay vì Mạn; 3.18 vẽ mặt lưng điện thoại nên tin nhắn đè lên mặt) → vẽ xong soát mọi khung reuse và khung tin nhắn trên lưới ảnh chụp; khung sms phải thấy rõ màn hình.

## Web

- Bong bóng: đè nhau, đuôi chỉ lệch, đo sai lúc đang hiệu ứng thu nhỏ, font tải muộn làm bong bóng rộng ra → đã xử lý trong `src/scripts/bubbles.js` (đo ở cỡ thật, theo dõi đổi cỡ, đuôi `--tx`, lời dẫn đứng yên). Vẫn quét bằng Playwright trước khi deploy; trình quét cũng phải đo ở cỡ thật (`.bb-do`).
- Bong bóng hét không đuôi thì không biết ai hét → mọi loại bong bóng nói đều có đuôi.
- Sau `npm run deploy`, `dist/` mang đường dẫn `/bong-toon/` → chạy lại `npm run build` trước khi chụp ở máy. Ngược lại, lỗi chỉ có ở web thật (đường dẫn ngoài `src`/`href` như `data-k` không được prefix-base gắn `/bong-toon`) → soát cả bản build thật chạy dưới `/bong-toon/` (http.server + symlink dist).
- Pages CMS ghi lại **cả mảng** khi lưu → mọi khóa của khung trong `script.json` phải khai trong `.pages.yml` (khóa có thể null thêm `default: null`); `npm run check` bắt file hỏng.
- `<input type=search>` nuốt phím Esc đầu tiên → bắt Esc ở `keydown`.
- Thứ hiện sau khi JS chạy (Đọc tiếp, lượt xem) làm trang bị đẩy → giữ chỗ trước hoặc ẩn hẳn tới khi có số thật.

## Chủ dự án (Nghĩa) thích / không thích

- Thích: nhất quán hơn hết; mobile first rồi PC kỹ như nhau; menu hamburger; thanh tiến độ thẳng mảnh; chuyển cảnh mềm; nội dung hấp dẫn nhưng trang chủ gọn (đề cử, đọc thử; bỏ mục "Mới cập nhật", không cần sâu vậy); chương 20–25 khung; nhân vật có ngoại hình và tính cách riêng, nhìn là biết; làm tới đâu deploy tới đó (thiếu vài khung/bìa vẫn ra, bổ sung sau); nền chấm bi thưa và nhạt (dày quá thì rối, nhất là trên điện thoại), sáng dịu, tối không đen; chống copy nhưng không hại SEO; 8–9/10 là đạt.
- Không thích: cốt truyện làng nhàng (Gió Ngược bị chê "middle"), điều hướng dưới đáy, số % tiến độ, họa tiết riêng của một truyện làm chữ ký cho cả web, slogan sáo, mục liệt kê tính năng cơ bản, ảnh rối nhiều chi tiết, nhân vật "AI" chung chung, bong bóng to, ảnh lặp / crop nhiều lần, ảnh gai / hạt nhiễu.

## Quy trình

- Mỗi chương vẽ xong: (1) tờ tổng hợp so `identity_keys`, (2) lưới ảnh chụp khung có thoại, (3) quét đè / tràn ở 390 và 1440 → rồi mới deploy chương đó.
- **Tự chấm trước khi đưa Codex** (16/12, Hương Cuối bị Codex bắt toàn lỗi cơ bản): đối chiếu TỪNG khung trong lưới với `action_en` + thoại: đúng người và đồ riêng (vòng chỉ đỏ chỉ Vân đeo), đúng địa điểm, đúng hành động thoại cần, điện thoại/thư quay về người đọc, crop dùng lại thấy người nói, bong bóng không che mặt / sát mép. Sửa xong mới gửi Codex. Chụp lưới: Playwright `reducedMotion: 'reduce'` + thêm class `in`, đừng chèn `transform:none` (làm lệch bong bóng); số khung đặt ngoài ảnh, che ảnh thì Codex báo nhầm lời dẫn bị cắt.
- Khung tin nhắn: tả "POV, front screen facing viewer, no camera lenses"; nhắc "ốp trong, lá ô liu" là AI vẽ mặt lưng điện thoại. Codex cũng bỏ sót / báo nhầm: xem tận mắt khung đó trước khi ra lệnh vẽ lại.
- Lỗi giải phẫu (tay thừa, tay lơ lửng, vết X trên mặt) lọt nhiều ở Hương Cuối vì lưới 300px quá nhỏ để thấy: chấm ảnh phải có lượt soát giải phẫu riêng trên ảnh ≥ 400px/khung. Câu lệnh vẽ giờ bắt Codex đếm tay trước khi lưu; mô tả tư thế nói rõ tay nào làm gì.
- `appearance_en` chỉ tả thứ CỐ ĐỊNH nhìn thấy được. Tật biểu cảm ("hay nhăn mũi") AI vẽ thành vết xước chữ X trên mặt ở ~25 khung Vân → tật để ở `voice.json` hoặc tả bằng mắt/tay; mặt ghi rõ "clean, no marks". Sửa bible thì PHẢI vẽ lại cả `default.png`: bản mẫu cũ đã dính lỗi, đính kèm vào là AI chép lại (Vân: chân dung/bìa hỏng 2 lần dù bible đã sạch).
- Sửa script đang được lượt vẽ dùng (`tao-prompt.mjs`, `khoi.mjs`): sửa xong chạy thử ngay (`node tools/ve-anh/tao-prompt.mjs <n> | head`) — một lỗi cú pháp sẽ làm hỏng cả lượt vẽ.
- Dò lỗi trong log Codex phải khớp dòng lỗi thật (`^ERROR:`): log chứa cả docs Codex đọc, grep trơn từng dừng nhầm cả lượt vẽ.
- Ổ đầy làm tê liệt mọi công cụ (không xóa nổi file): `git worktree` đầy đủ kéo ~1 GB PNG, phiên Codex ~30 MB/lượt vẽ → dùng `scripts/deploy-sach.sh`; `ve-con-thieu.sh` tự dọn đồ Codex cuối lượt; trước việc nặng xem `df -h /` (cần > 3 GB). Script nào `mktemp` phải có `trap 'rm -rf' EXIT` (deploy.sh từng để lại 72 bản sao web ~6 GB); `logs/tu-dong.sh` dọn định kỳ.
- **Tiết kiệm credit Codex** (đo log 16/12, đợt 18h: 57 lệnh vẽ, chỉ phần chữ đã ~289 credit ≈ 5 credit/lệnh vẽ, ngang tiền vẽ ảnh): (1) mỗi lượt hội thoại gửi lại toàn bộ ngữ cảnh, mà mỗi ảnh tốn 3 lượt (vẽ → xem → chép) → giờ gộp 3 ảnh/lô, 2 lượt/lô; (2) `-i` đính kèm 8–10 ảnh to vào hội thoại → bỏ, dùng dòng `Refs:`; (3) mỗi lệnh vẽ gửi 6–7 ảnh tham chiếu (bản mẫu + 5 anchor), ảnh tham chiếu cũng tính token ảnh → còn bản mẫu của khung + 1 anchor đúng mood; (4) 10/17 phiên tự đọc SKILL.md imagegen → prompt ghi sẵn mẫu lệnh; (5) xem ảnh 1024×1536 nằm lại trong ngữ cảnh → xem bản thu 768px; (6) `--disable` công cụ không dùng (90K → 71K ký tự mỗi lượt). Mỗi đợt `ve-con-thieu.sh` ghi `logs/token.csv` (do `do-token.py`) để so trước/sau. Đừng giết luồng giữa chừng: đợt 18h 57 lệnh vẽ chỉ giữ 31 ảnh.
- **Quy trình mỗi lần có credit Codex** (chốt 16/12, script mẫu `logs/thu-roi-chay.sh`):
  1. Có đổi prompt, cờ hay cách gộp → **thử nhỏ trước**: 1 chương, 1 lô (3 ảnh đôi = 6 khung). Chưa đổi gì thì bỏ qua bước này.
  2. **Đo** bằng `python3 tools/ve-anh/do-token.py <file mốc>` (ghi vào `logs/token.csv`).
     - Đạt khi đủ khung và phần chữ ≤ 2,5 credit/lệnh vẽ (trước khi sửa: 5,1). Không đạt thì dừng, sửa rồi thử lại.
  3. Đạt mới **chạy song song**: `CHI=<slug> DOI=1 ve-con-thieu.sh <số luồng>`. Không giết luồng giữa chừng (đợt 18h phí 26/57 lệnh vẽ vì thế).
  4. Chương 1 của truyện mới: vẽ xong thì **dừng**, soát (bối cảnh, nét, giải phẫu, đồng nhất). Đạt mới vẽ chương 2–10.
  5. **Chấm**: tự soát từng khung trước, rồi giao agent Sonnet mới tinh chấm (ảnh 8–9, tối đa 3 vòng). Codex chỉ vẽ, không chấm.
  6. Claude không ngồi canh: script tự chạy và ghi log, khi được gọi mới đọc log. Việc máy móc giao Haiku/Sonnet.
- **Ước tính sản lượng** (16/12, chưa đo thật, cập nhật sau lượt thử):
  - Một lần reset ≈ 600–700 credit; credit hết sau 23–43 phút chứ không chờ đủ 5 giờ.
  - Mỗi lệnh vẽ: trước ~12 credit (chữ 5 + tham chiếu 2 + vẽ 5), sau khi sửa ~7.
  - Mỗi lần reset được ~85–95 lệnh vẽ, tức **~140–170 khung đạt** (ảnh đôi, trừ ~15% vẽ lại).
  - Truyện 3 + 4 (~420 khung) cần ~3 lần reset.
  - Nếu số đo thật lệch nhiều, sửa lại mục này.
- **Phí credit là do LỖI, không do song song** (17/12: truyện 4 phí ~8 phiên): credit tính theo token, song song chỉ làm hết nhanh hơn. Chặn lỗi trước khi vẽ: `ve.sh` tự chạy `tools/ve-anh/kiem-ve.mjs` (miễn phí). Script này bắt nhân vật thiếu hồ sơ hoặc bản mẫu, phiên bản trang phục không có, mô tả ghi lẫn chương ("from ch2"), đường dẫn tham chiếu hỏng, prompt lỗi, và nhắc ảnh mẫu đồ vật/bối cảnh chưa vẽ. Lượt thử nhỏ phải có **≥ 2 lô** và **mỗi truyện mới chạy thử riêng**: lỗi "Codex dừng sau lô đầu" lọt vì lượt thử chỉ có 1 lô.
- **17/12: khung vẽ lại cùng tên không lên web** (nen-anh bỏ qua khi webp đã có): đã sửa, webp làm lại khi PNG mới hơn. **Nhân vật nhắc tên trong action_en mà thiếu trong cast** thì Codex không nhận bản mẫu, vẽ sai (voi Bạch xám): kịch bản mới phải ghi đủ cast cho mọi nhân vật có mặt trong khung, kể cả chỉ lộ một phần (vòi, vạt áo).
- **Truyện vẽ dở vẫn ra mắt được**: `ra: N` trong src/data/<slug>.json chỉ hiện chương 1..N, cuối chương N báo "đang vẽ". Bỏ `draft`, status "Đang ra".
- **A/B 17/12 (đo bằng % hạn mức 5h, do-token.py):** A tự xem + vẽ đôi 6 khung/7% (~1,2%/khung) · B KHÔNG tự xem + vẽ đôi 4 khung/3% (~0,75%/khung) · C không tự xem + vẽ đơn 3 khung/4% (~1,3%/khung). Chọn **XEM=0 DOI=1**: ~130 khung/lượt. Bước tự kiểm của Codex (13:39 ngày 16/12) là thứ làm sụt từ ~200 xuống ~60–80 khung/lượt; lỗi để Sonnet chấm bắt. Số % là số nguyên nên đo thô, đo lại sau mỗi lượt.
- **17/12: bản mẫu nhân vật lấn át chữ.** Nhân vật đổi trang phục (vua vi hành) bị vẽ theo áo trong default.png → prompt giờ ghi "OUTFIT thay quần áo trong bản mẫu" cho mọi phiên bản khác default. **Con vật nền không có trong cast** (hổ trong chuồng) ra màu mặc định của loài → `world.json` có `draw_rules_en` (luật chung chèn vào MỌI prompt ảnh): truyện có con vật/đồ vật đặc trưng lặp lại thì viết luật ở đây từ đầu.
- **Giới hạn 3 vòng:** HPT ch1 khung 05, 16 hết 3 vòng vẫn NQ 7,5 (Mun ra nâu): giữ nguyên, chương vẫn đạt trung bình.

## 17/12: công cụ vẽ Codex nhận tối đa 5 ảnh mẫu mỗi lần
- Lỗi `referenced_image_paths must contain at most 5 paths`: ảnh ghép đôi gộp ảnh mẫu của 2 khung (6–8 ảnh) nên bị từ chối, ve.sh thấy phiên không thêm khung nào thì DỪNG chương đó, mất nửa lượt.
- tao-prompt: refs() cắt còn 5, ưu tiên nhân vật > đồ vật > nơi chốn > mẫu nét; khung đôi dùng chung 1 dòng Refs.
- Sau mỗi lượt reset nên grep "Script error" trong ~/.codex/sessions ngay 5 phút đầu.

## 17/12 tối: tờ mẫu theo trang phục
- Câu "OUTFIT replaces the sheet clothing" KHÔNG đủ: phụ chính bản "nha" (6 khung ch8), vua bản "an" vẫn ra áo của tờ default; Cam bản "dao" (137 khung) hay thiếu dao vì tờ default không có dao.
- ve-sheet.mjs giờ tự vẽ characters/<id>/<version>.png cho bản dùng ≥10 khung (lấy default.png làm mẫu mặt); tao-prompt dùng tờ đó thay default nếu có.
- Luật chung HPT thêm: vị trí dao/túi/bao tay của Cam, chuông cổ tay phải của Thừa, mắt trái đục và tai khuyết của Mun.
- Chấm 10 gói song song bằng Sonnet: ~70K token/gói, ~1 phút; ra 45 khung vẽ lại (đa số lỗi lặp nói trên).

## 17/12 đêm: chữ mô tả phải khớp tờ mẫu
- Mun bị chấm "chưa gần đen" suốt 3 vòng, nhưng tờ mẫu của chính Mun là đen sọc nâu gỉ: Codex vẽ đúng tờ mẫu, người chấm chấm theo chữ. Sửa CHỮ cho khớp tờ mẫu (bible + draw_rules), không vẽ lại.
- Trước khi vẽ lại một lỗi lặp ≥3 khung: mở tờ mẫu xem chữ và ảnh có nói cùng một điều không.
- Đặc điểm đổi theo diễn biến (Mun tháo vòng cổ từ ch10 khung 04b) phải ghi vào từng khung, chấm ra 5 khung lệch.
- Runner bash đang chạy không đọc lại script khi sed sửa: sửa logs/lam-het.sh thì phải dừng và chạy lại.

## 18/12 rạng sáng: chấm 13 gói sau lượt vẽ cuối
- Lần trước chỉ sửa bible của Mun, còn câu FIX trong từng khung vẫn ghi "ALMOST BLACK / jet-black": người chấm vẫn trừ 6 khung. Sửa chữ thì sửa HẾT mọi chỗ (grep cả script.json), không chỉ bible.
- Lỗi lặp nhiều nhất: sẹo lông mày TRÁI của Diễn (sai bên/mờ), ngón chàm chỉ tay PHẢI của Tiên (vẽ cả hai tay hoặc tay trái), Tiên vừa cầm que tre vừa cài que trên búi (thành 2 que), dao/túi của Cẩm cùng một bên hông. Ghi thẳng "viewer's LEFT/RIGHT" khi nhân vật quay lưng hoặc nhìn thẳng.
- 13 gói Sonnet: 49–90K token/gói, 30–80 giây; 17 khung phải vẽ lại.
- Codex: lệnh thử "Trả lời: OK" vẫn qua nhưng lệnh vẽ báo hết credit ngay sau đó, nên kiểm credit bằng lệnh thử không đủ chắc.

## 22/12: làm lại giao diện web
- Băng ảnh trôi ngang (width:max-content) trong lưới 1 cột làm cả cột giãn theo, đẩy chữ ra 1.461px: phần tử con của grid phải có `min-width:0`, cột `minmax(0,1fr)`.
- Lề âm trên phần tử flex đầu tiên làm khung flex hẹp lại và ảnh bị co (bìa thành dải mỏng): chỉ đặt lề âm cho phần tử thứ hai trở đi, ảnh để `flex:none`.
- Chữ rỗng bằng `-webkit-text-stroke` lộ nét chồng bên trong chữ (R, dấu Ồ): tô màu nền + `paint-order:stroke fill` để nửa trong của nét bị che.
- Trang Khám phá từng gắn `data-chaps` (số chương) lên thẻ truyện, stats.js tưởng là danh sách chương: gửi thêm 24 yêu cầu đếm, bị abacus chặn 429. Đặt tên thuộc tính riêng cho từng việc.
- Nội dung tự chuyển động phải có nút dừng thật (WCAG 2.2.2) và khi Tab vào phải kéo được phần tử đang focus vào vùng nhìn.

