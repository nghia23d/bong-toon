#!/usr/bin/env bash
# Chuỗi việc tự chạy (16/12): 13:08 chấm chữ + vẽ bản mẫu truyện 3 (song song với lượt vẽ Hương Cuối), có bản mẫu thì vẽ cả truyện 3 song song.
cd ~/bong-toon; S=muoi-ngay-huu-thu; R=truyen/$S; C=logs/cham-$S; CODEX=/Applications/ChatGPT.app/Contents/Resources/codex-cli/bin/codex
while [ $(date +%s) -lt 1797401340 ]; do sleep 30; done
mkdir -p $C && cp $R/story/outline.md $R/world.json docs/truyen/$S.md $C/
python3 - <<PY
import json,glob
o=[]
for f in sorted(glob.glob('$R/chapters/ch*/script.json')):
    d=json.load(open(f)); o.append(f"=== CH {d['n']} {d['title']}")
    for i,p in enumerate(d['panels'],1):
        o.append(f"[{d['n']}.{i}] ({p['action_en'][:90]})"); o+=[f"  {x['who'] or '-'}/{x['type']}: {x['text']}" for x in p['dialogue']]
open('$C/thoai.txt','w').write('\n'.join(o))
PY
cham() { echo "$2" | $CODEX exec -s read-only --skip-git-repo-check -C $C - > $C/$1.txt 2>&1; }
cham thoai 'Bạn là biên tập viên webtoon tiếng Việt khó tính. Đọc thoai.txt: toàn bộ lời thoại truyện "Mười Ngày Hưu Thư" (ngôn tình cổ trang; trong ngoặc là mô tả tranh). Nhân vật, xưng hô, tật nói, thuật ngữ: xem muoi-ngay-huu-thu.md. narr = lời dẫn. Chấm LỜI THOẠI thang 10 theo: dễ hiểu khi đọc lướt, tự nhiên như người Việt nói, đúng giọng từng nhân vật, không thừa/lặp ý, có câu đáng nhớ, logic nối giữa các khung. Trả lời NGẮN: DIEM: x/10, rồi SUA: tối đa 15 dòng "[chương.khung] "câu cũ" -> "câu mới" | lý do ≤8 chữ". Giữ nguyên thuật ngữ đã chốt.' &
cham logic 'Đọc outline.md, world.json và thoai.txt của truyện "Mười Ngày Hưu Thư". Liệt kê mọi lỗ hổng: nhân quả, động cơ, thời gian, luật thế giới, chỗ nhân vật hành động tiện cho tác giả. Mỗi lỗi 1 dòng + cách vá bằng thoại. Chấm logic /10. [Ấn tượng] Ý tưởng có lạ không, có gì chỉ truyện này có, có đoạn nào "đi đường" nhạt không. Chấm ấn tượng /10. [Twist] Manh mối có công bằng không, người đọc mới đoán ra ở chương mấy, twist có bất ngờ không. Chấm twist /10.' &
cham nguoimoi 'Bạn là người đọc lần đầu, không biết gì về truyện. Đọc thoai.txt theo thứ tự. Mỗi khi khựng lại (không biết ai nói, ai là ai, chuyện gì vừa xảy ra, từ lạ), ghi "[chương.khung] chỗ khựng → câu sửa". Tối đa 15 dòng, rồi chấm "dễ hiểu" /10.' &
MAU=$(node --input-type=module -e "process.env.TRUYEN='$S';const m=await import('./tools/ve-anh/khoi.mjs');console.log(m.MAU||'/khong-co')")
REFS=(); for f in "${MAU:-/khong-co}"/*; do [ -f "$f" ] && REFS+=(-i "$f"); done
for lan in 1 2; do # bản mẫu 5 nhân vật, thiếu thì thử lại 1 lần
  ls $R/characters/*/default.png 2>/dev/null | wc -l | grep -q 5 && break
  TRUYEN=$S node tools/ve-anh/ve-sheet.mjs | $CODEX exec -s workspace-write --skip-git-repo-check -C . "${REFS[@]}" - > logs/ve-$S-sheet-$lan.txt 2>&1
done
wait
[ "$(ls $R/characters/*/default.png 2>/dev/null | wc -l)" -ge 5 ] || { echo "DỪNG: thiếu bản mẫu nhân vật"; exit 0; }
echo "XONG: chờ duyệt điểm + bản mẫu rồi mới vẽ truyện 3"
