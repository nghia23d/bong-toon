#!/usr/bin/env bash
# Vẽ hết 2 truyện qua nhiều lần reset credit: chờ credit → ảnh mẫu còn thiếu → song song 4 luồng mọi chương còn thiếu → hết credit thì chờ tiếp → đủ thì dừng.
# Mỗi chương ve.sh tự chạy kiem-ve (lỗi thì không vẽ) và dừng khi 1 phiên không ra ảnh. Nhật ký: logs/lam-het.txt, token: logs/token.csv
cd ~/bong-toon; CODEX=/Applications/ChatGPT.app/Contents/Resources/codex-cli/bin/codex; L=logs/lam-het.txt; CHI="muoi-ngay-huu-thu ho-phai-thua"
thieu() { node -e "const fs=require('fs');let n=0;for(const s of process.argv.slice(1))for(const c of fs.readdirSync('truyen/'+s+'/chapters')){const d='truyen/'+s+'/chapters/'+c,j=d+'/script.json';if(!fs.existsSync(j))continue;const S=require('./'+j);n+=S.panels.filter((p,i)=>!p.reuse&&!fs.existsSync(d+'/out/'+(p.image||String(i+1).padStart(2,'0'))+'.png')).length}console.log(n)" $CHI; }
cho() { while echo "Trả lời: OK" | $CODEX exec -s read-only --skip-git-repo-check -C /tmp - 2>&1 | grep -q "out of credits"; do sleep 600; done; echo "$(date '+%d/%m %H:%M') có credit, còn $(thieu) khung" >> $L; }
while [ "$(thieu)" -gt 0 ]; do
  cho
  for S in $CHI; do TRUYEN=$S bash tools/ve-anh/ve-vat.sh >> $L 2>&1 & sleep 15; done; wait
  mkdir -p logs/cu; mv logs/ve-*-ch*-*.txt logs/cu/ 2>/dev/null
  CHI="$CHI" DOI=1 bash tools/ve-anh/ve-con-thieu.sh 4 >> $L 2>&1
  git add truyen/*/chapters truyen/*/places truyen/*/props public/truyen src/data/anh.json >/dev/null 2>&1; git commit -qm "Vẽ tiếp truyện 3-4 (tự động, $(date '+%d/%m %H:%M'))" >/dev/null 2>&1
  echo "$(date '+%d/%m %H:%M') hết lượt, còn $(thieu) khung" >> $L
  [ -e logs/.dung ] || { echo "dừng không phải vì hết credit: xem log" >> $L; break; } # lỗi thật thì không vòng lại đốt credit
  sleep 900
done
echo "$(date '+%d/%m %H:%M') XONG: còn $(thieu) khung, chờ chấm + bìa" >> $L
