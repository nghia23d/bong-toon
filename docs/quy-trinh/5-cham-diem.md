# 5. Chấm điểm và vòng sửa

Đọc khi: xong một việc lớn (dàn ý, kịch bản, bản mẫu nhân vật, một chương tranh, giao diện).

## Luật

- Người chấm là **agent Claude mới** (không phải agent đã viết/sửa), model `sonnet`, dặn chấm khắt khe. Tự chấm thường cao hơn thật khoảng 1 điểm. **Codex chỉ dùng để vẽ** (Nghĩa chốt 16/12: credit Codex dồn cho ảnh).
- Sửa theo danh sách rồi chấm lại; dừng khi đạt hoặc **hết 3 vòng** (Nghĩa chốt 16/12); còn thiếu gì ghi vào thẻ truyện.

| Chấm gì | Đạt khi |
| --- | --- |
| **Nhân vật** (trước khi viết truyện) | vai chính và phản diện ≥ 9,5, mọi người còn lại ≥ 9, đoán đúng nam nữ và tuổi khi chưa đọc hồ sơ (Nghĩa chốt 24/12/2026) |
| Dàn ý, kịch bản | > 9. Hết 3 vòng chưa tới thì tự quyết: hay là làm tiếp, ghi điểm thật vào thẻ truyện (Nghĩa chốt 22/12) |
| Từng khung tranh | nhất quán ≥ 8,5 và điểm chung ≥ 8 |
| Một chương | mọi khung đạt, không khung nào thiếu, chữ không đè mặt; người lạ kể lại đúng; người đọc thấp hơn cho **lời thoại ≥ 8,5 và bong bóng ≥ 8,5 (nhắm 9), tranh ≥ 8 (nhắm 8,5), dễ hiểu và đọc tiếp ≥ 8** (Nghĩa chốt 31/12) |
| Logic cả truyện | trên 8 ở mọi cột, nhắm 9: `LOGIC=1 python3 tools/ve-anh/doc-chu.py 1 2 …`, chấm **sau** lần sửa lời cuối cùng |
| Giao diện web | > 9 |

**Còn cột nào dưới mốc thì chưa đăng, chưa báo xong.** Hết 3 vòng vẫn thiếu thì sửa tiếp đúng chỗ bị chê, không hạ mốc. Báo điểm cho Nghĩa phải đủ mọi cột, kể cả cột thấp nhất.

- Chỉ đưa cho người chấm đúng dữ liệu cần (bản in thoại gọn, ảnh chụp), không đưa cả repo: đỡ token.
- Không nhận góp ý làm sai giọng nhân vật hoặc sai thuật ngữ đã chốt; ghi lý do bỏ.

## Chấm ẢNH: quy trình CỐ ĐỊNH (bắt buộc, Nghĩa chốt 17/12)

Mọi lượt chấm ảnh đều làm y như sau, không tự chế lệnh khác:

1. `[TRUYEN=<slug>] node tools/ve-anh/cham-anh.mjs <chương> [tên khung ...]` → tạo `tools/ve-anh/out/cham/<slug>-chXX/`: lưới ảnh, tờ bản mẫu, `lenh.txt` (hồ sơ nhân vật + đề bài từng khung + danh sách khung BẮT BUỘC soi ảnh gốc + mẫu trả lời).
2. Giao **agent Sonnet mới** đúng một câu: `Đọc <đường dẫn lenh.txt> và làm đúng từng bước.` Không tóm tắt lại, không thêm bớt.
3. Bài chấm phải có dòng `ĐÃ LÀM: bản mẫu ✓ | lưới n/n ✓ | ảnh gốc đã mở: ...`. Thiếu dòng này, hoặc không mở đủ ảnh gốc bắt buộc → **bài không tính**, giao lại agent mới.
4. Mỗi khung có **điểm nhất quán (NQ) riêng, mục tiêu 9, đạt từ 8.5** (Nghĩa chốt 17/12: lệch nhỏ đọc lướt không thấy thì được): nhân vật, đồ vật xuyên suốt (`props/`), bối cảnh lặp lại (`places/`) phải giống bản mẫu và giống nhau giữa các khung. NQ < 8.5 là vẽ lại dù điểm chung cao. Điểm chung (đúng đề bài, giải phẫu, không chữ, nét đồng đều) đạt ≥ 8.
5. Khung NQ < 8.5 hoặc chung < 8 → vẽ lại bằng câu sửa trong bài chấm → chấm lại **chỉ các khung đó** bằng `cham-anh.mjs <chương> <tên khung>`; tối đa 3 vòng.

## SOÁT MẠCH: trước khi chấm ảnh

Người chấm từng khung không thấy lỗi nối giữa các khung (Hến lún bùn tới bụng, khung sau áo trắng tinh). Lần đầu soát 11 chương Dấu Giày Dưới Đáy Biển ra 16 lỗi thật mà mọi vòng chấm trước đều bỏ qua.

1. `TRUYEN=<slug> .may-ve/venv/bin/python tools/ve-anh/xuong/soat-mach.py <chương…>` → `tools/ve-anh/out/mach/<slug>/`: lời từng khung, lưới tranh, `lenh.txt`. Một agent ôm tối đa 6 chương.
2. Giao **agent Sonnet mới** đúng một câu: `Đọc <đường dẫn lenh.txt> và làm đúng từng bước. Không sửa file nào.` Thiếu dòng `ĐÃ XEM: …` thì bài không tính.
3. Tự mở ảnh gốc xác nhận từng lỗi. Sửa theo giá: đổi một câu lời, vá bằng tính toán, nhờ klein sửa tranh cũ, cuối cùng mới vẽ lại.

## ĐỌC THỬ: bắt buộc trước khi đăng mỗi chương

Người chấm đã biết truyện luôn thấy dễ hiểu, nên điểm của họ không tính (Nghĩa từng chê chương 1 Dấu Giày Dưới Đáy Biển khó hiểu trong khi người chấm cho 8,2).

1. Ghi tóm tắt chương vừa xong vào `<truyện>/story/da-ke.json` (`{"1": "...", "2": "..."}`), chỉ gồm điều người đọc đã biết, không lộ bí mật.
2. `TRUYEN=<slug> node tools/ve-anh/doc-thu.mjs <chương>` → mỗi ảnh là một, hai khung nguyên vẹn (nét gấp đôi màn hình điện thoại), tờ ghép `to-*.jpg` sáu ảnh một tờ, `lenh.txt`. **Tự soi từng khung cỡ lớn trước, gom hết lỗi sửa một lượt rồi mới gọi người chấm**: bong bóng chỉ đúng người, không che mặt, lời khớp tranh, mặt nhân vật giống nhau giữa các khung, tay chân, đồ vật đúng thời, đúng luật của truyện. Chữ tràn mép, bóng đè nhau thì để máy dò: `TRUYEN=<slug> DA_DUNG=1 node tools/ve-anh/soat-bong.mjs <chương>`.
3. Giao **hai agent Sonnet mới, không biết nhau** (Nghĩa chốt 29/12: "nhớ chấm kĩ"), mỗi người đúng một câu: `Đọc <đường dẫn lenh.txt> và làm đúng từng bước.` Thiếu dòng `ĐÃ ĐỌC: <đủ số ảnh>` thì bài không tính. Lấy **điểm thấp hơn** ở từng cột; cả hai cùng đạt mốc ở bảng trên (lời và bong bóng 8,5, còn lại 8) mới đăng. Khung bị cả hai cùng chê, hoặc bị chê hai vòng liền, thì đổi cách kể hoặc vẽ lại, không vá thêm.
   Rẻ hơn: khung chốt vừa vẽ lại thì hỏi riêng một agent với đúng tấm đó, không kèm chữ, "nhìn thấy gì lạ?"; trả lời trúng ý rồi mới chấm cả chương.
4. Kể sai, hoặc dễ hiểu dưới 8: sửa chữ rồi giao agent mới khác. Cột nào dưới 8 cũng làm vậy. Sau 3 vòng vẫn kẹt ở một cột thì đổi cách (đổi cảnh, đổi khung), đừng đăng.

Chỗ người đọc hay khựng: nhân vật phụ không được nhắc tên trong chương (thêm thẻ tên ở lần đầu xuất hiện), không nói ai làm gì và vì sao, tranh có chi tiết lạ mà không ai giải thích.

## In thoại gọn cho người chấm

```bash
mkdir -p /tmp/cham && cd ~/bong-toon
# in thoại gọn: [chương.khung] (mô tả cảnh 90 ký tự) rồi từng câu "người/loại: chữ"
python3 -c "
import json,glob
o=[]
for f in sorted(glob.glob('chapters/ch*/script.json')):   # truyện khác: 'truyen/<slug>/chapters/ch*/script.json'
    d=json.load(open(f)); o.append(f\"=== CH {d['n']} {d['title']}\")
    for i,p in enumerate(d['panels'],1):
        o.append(f\"[{d['n']}.{i}] ({p['action_en'][:90]})\")
        o+= [f\"  {x['who'] or '-'}/{x['type']}: {x['text']}\" for x in p['dialogue']]
open('/tmp/cham/thoai.txt','w').write('\n'.join(o))"
```

## Câu lệnh mẫu cho người chấm

**Nhân vật đẹp** (hai agent Sonnet mới, mỗi người chấm cả dàn)
```
Bạn là độc giả webtoon khó tính, mỗi ngày lướt cả chục bộ, thấy nhân vật xấu là bỏ. Mở từng ảnh: <đường dẫn tờ mẫu và chân dung của mọi nhân vật>.
Bước 1, CHƯA đọc hồ sơ: mỗi người ghi nam hay nữ, khoảng mấy tuổi, tính cách, cảm giác đầu tiên.
Bước 2, chấm gắt thang 10 từng mục: MẶT (đẹp, cân, mắt có hồn) · TÓC và DÁNG (khối, ánh sáng, tỉ lệ, bàn tay) · TRANG PHỤC (có gu, có món đồ riêng) · DỄ NHỚ (bóng dáng khác hẳn người khác trong dàn) · MUỐN ĐỌC TIẾP vì người này.
Mốc: 10 = ngang nhân vật chính của webtoon top đầu; 9 = rất đẹp; 8 = đẹp thường; 7 = thấy thiếu; 5 = xấu. Phản diện, người già, trẻ con chấm cùng mốc, đẹp theo kiểu của họ.
Bước 3, đọc <đường dẫn bible.json>, ghi chỗ vẽ sai hồ sơ.
Trả lời mỗi người một dòng: id | đoán: … | năm điểm | TỔNG | một câu tiếng Anh sửa gì để lên 9,5. Cuối cùng: ai yếu nhất, hai người nào dễ lẫn nhau.
```


**Lời thoại**
```
Bạn là biên tập viên webtoon tiếng Việt khó tính. Đọc thoai.txt: toàn bộ lời thoại truyện "<tên>" (trong ngoặc là mô tả tranh). Nhân vật: <id: vai, xưng hô, tật nói — chép từ docs/truyen/<slug>.md>. narr = lời dẫn.
Chấm LỜI THOẠI thang 10 theo: dễ hiểu khi đọc lướt, tự nhiên như người Việt nói, đúng giọng từng nhân vật, không thừa/lặp ý, có câu đáng nhớ, logic nối giữa các khung.
Trả lời NGẮN: DIEM: x/10, rồi SUA: tối đa 12 dòng "[chương.khung] "câu cũ" -> "câu mới" | lý do ≤8 chữ". Giữ nguyên thuật ngữ: <danh sách>.
```
Vòng sau thêm: "Đây là bản đã sửa sau lượt chấm trước (x). Chấm lại công tâm, không cố tìm lỗi vặt."

**Logic cốt truyện** (truyện có bí ẩn / twist: thêm câu cuối)
```
Đọc outline.md, world.json và thoai.txt. Liệt kê mọi lỗ hổng: nhân quả, động cơ, thời gian, luật thế giới, chỗ nhân vật hành động tiện cho tác giả. Mỗi lỗi 1 dòng + cách vá bằng thoại. Chấm logic /10.
[Ấn tượng] Ý tưởng có lạ không, có gì chỉ truyện này có, có đoạn nào "đi đường" nhạt không. Chấm ấn tượng /10.
[Twist] Manh mối có công bằng không (gieo trước, đọc lại thấy hợp lý), người đọc mới đoán ra ở chương mấy, twist có bất ngờ không. Chấm twist /10.
```

**Đọc như người mới** (chỉ khi chưa có tranh; có tranh thì dùng mục ĐỌC THỬ)
```
Bạn là người đọc lần đầu, không biết gì về truyện. Đọc thoai.txt theo thứ tự. Mỗi khi khựng lại (không biết ai nói, ai là ai, chuyện gì vừa xảy ra, từ lạ), ghi "[chương.khung] chỗ khựng → câu sửa". Tối đa 15 dòng.
```

**Tranh / giao diện**: giao đường dẫn ảnh chụp, yêu cầu tự đặt 6–8 tiêu chí, chấm /10, liệt kê lỗi cụ thể + cách sửa. Tranh: kèm bản mẫu nhân vật để so `identity_keys`. Giao diện: ảnh 390 và 1440, sáng và tối.

## Kết quả đã có

Ghi điểm từng vòng vào `logs/cham-<slug>/diem.md`; thẻ truyện chỉ ghi điểm cuối.
