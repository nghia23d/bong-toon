#!/usr/bin/env bash
# Vẽ tiếp qua các lần reset credit Codex: 30 phút/lần, truyện nào vẽ ghi ở logs/chi.txt (sửa file là đổi, không cần chạy lại). Không có ảnh thiếu thì đứng chờ (thêm truyện vào chi.txt là tự vẽ).
cd ~/bong-toon
con() { node -e "const fs=require('fs');let n=0;for(const s of process.argv.slice(1))for(const c of fs.readdirSync('truyen/'+s+'/chapters')){const d='truyen/'+s+'/chapters/'+c,j=d+'/script.json';if(!fs.existsSync(j))continue;n+=require('./'+j).panels.filter(p=>!p.reuse&&!fs.existsSync(d+'/out/'+p.image+'.png')).length}console.log(n)" $(cat logs/chi.txt); }
while true; do
  if ! pgrep -f ve-con-thieu.sh >/dev/null; then
    N=$(con); echo "$(date '+%d/%m %H:%M') còn $N ảnh ($(cat logs/chi.txt))"
    if [ "$N" -gt 0 ]; then
    mv logs/ve-*-ch*-*.txt logs/cu/ 2>/dev/null # log cũ có dòng hết credit làm lượt mới tưởng hết credit
    CHI="$(cat logs/chi.txt)" DOI=1 bash tools/ve-anh/ve-con-thieu.sh 5 >> logs/ve-tu-dong.txt 2>&1
    fi
  fi
  find ~/.codex/generated_images -type f -mmin +30 -delete 2>/dev/null
  find "${TMPDIR:-/tmp}" -maxdepth 1 -name "tmp.*" -type d -mmin +60 -exec test -d "{}/_astro" \; -exec rm -rf {} + 2>/dev/null # bản sao web deploy sót lại
  [ "$(df -g / | awk 'NR==2{print $4}')" -lt 3 ] && echo "$(date '+%d/%m %H:%M') ⚠ ổ còn dưới 3 GB" # ảnh nháp đã chép vào out/, xoá sớm cho khỏi đầy ổ
  sleep 1800
done
