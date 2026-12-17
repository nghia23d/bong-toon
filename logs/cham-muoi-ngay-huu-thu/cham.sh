#!/usr/bin/env bash
# usage: cham.sh N [extra note]
N=$1; NOTE="$2"
cd ~/bong-toon; S=muoi-ngay-huu-thu; R=truyen/$S; C=logs/cham-$S/v$N
CODEX=/Applications/ChatGPT.app/Contents/Resources/codex-cli/bin/codex
mkdir -p $C && cp $R/story/outline.md $R/world.json docs/truyen/$S.md $C/
cp /private/tmp/claude-501/s/776146954043/scratchpad/gio-nguoc.txt $C/gio-nguoc.txt
python3 - <<PY
import json,glob
o=[]
for f in sorted(glob.glob('$R/chapters/ch*/script.json')):
    d=json.load(open(f)); o.append(f"=== CH {d['n']} {d['title']}")
    for i,p in enumerate(d['panels'],1):
        o.append(f"[{d['n']}.{i}] ({p['action_en'][:90]})"); o+=[f"  {x['who'] or '-'}/{x['type']}: {x['text']}" for x in p['dialogue']]
open('$C/kichban.txt','w').write('\n'.join(o))
PY
cham() { echo "$2" | $CODEX exec -s read-only --skip-git-repo-check -C $C - > $C/kq-$1.txt 2>&1; }
cham thoai "Bạn là biên tập viên webtoon tiếng Việt khó tính. Đọc kichban.txt: toàn bộ kịch bản truyện \"Mười Ngày Hưu Thư\" (ngôn tình cổ trang Trung Quốc, bản Việt; trong ngoặc là mô tả tranh, narr = lời dẫn, nhan/narr = chữ trong thư). Nhân vật, xưng hô, tật nói, thuật ngữ: xem muoi-ngay-huu-thu.md. So với chất lượng thoại của gio-nguoc.txt (truyện võ hiệp khác cùng web, chỉ để so độ hay, KHÔNG so giọng: truyện này phải có giọng ngôn tình cổ trang riêng). $NOTE Chấm LỜI THOẠI thang 10 theo: dễ hiểu khi đọc lướt, tự nhiên như người Việt nói nhưng đúng chất cổ trang (ta/nàng/chàng/thiếp, không cứng Hán Việt, không từ hiện đại), đúng giọng từng nhân vật, không thừa/lặp ý, có câu đáng nhớ, logic nối giữa các khung, nhịp hình/chữ (khung im lặng). Trả lời NGẮN: dòng đầu DIEM: x/10, rồi SUA: tối đa 15 dòng \"[chương.khung] câu cũ -> câu mới | lý do ≤8 chữ\". Giữ nguyên thuật ngữ đã chốt. Không sửa file nào." &
cham logic "Đọc outline.md, world.json và kichban.txt (kịch bản đầy đủ, trong ngoặc là mô tả tranh) của truyện \"Mười Ngày Hưu Thư\". $NOTE Liệt kê mọi lỗ hổng: nhân quả, động cơ, thời gian, luật thế giới, chỗ nhân vật hành động tiện cho tác giả. Mỗi lỗi 1 dòng + cách vá bằng thoại. Chấm logic /10. [Ấn tượng] Ý tưởng có lạ không, có gì chỉ truyện này có, có đoạn nào \"đi đường\" nhạt không. Chấm ấn tượng /10. [Twist] Manh mối có công bằng không, người đọc mới đoán ra ở chương mấy, twist có bất ngờ không. Chấm twist /10. Dòng cuối cùng ghi đúng dạng: DIEM logic=x an_tuong=y twist=z. Không sửa file nào." &
cham nguoimoi "Bạn là người đọc lần đầu, không biết gì về truyện. Chỉ đọc kichban.txt theo thứ tự (trong ngoặc là mô tả tranh bạn nhìn thấy, narr = lời dẫn, nhan/narr = chữ trong thư). $NOTE Mỗi khi khựng lại (không biết ai nói, ai là ai, chuyện gì vừa xảy ra, từ lạ, luật khó hiểu), ghi \"[chương.khung] chỗ khựng → câu sửa\". Tối đa 15 dòng, rồi dòng cuối: DIEM de_hieu=x/10. Không sửa file nào." &
wait
for k in thoai logic nguoimoi; do echo "== $k"; grep -E "DIEM" $C/kq-$k.txt | tail -2; done
