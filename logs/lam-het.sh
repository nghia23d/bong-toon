#!/usr/bin/env bash
# GIAI_DOAN=1: bản mẫu nhân vật + ảnh mẫu + vẽ lại khung chương 1 rồi DỪNG chờ chấm. Mặc định (2): vẽ hết 2 truyện qua nhiều lần reset credit: chờ credit → ảnh mẫu còn thiếu → song song 4 luồng mọi chương còn thiếu → hết credit thì chờ tiếp → đủ thì dừng.
# Mỗi chương ve.sh tự chạy kiem-ve (lỗi thì không vẽ) và dừng khi 1 phiên không ra ảnh. Nhật ký: logs/lam-het.txt, token: logs/token.csv
cd ~/bong-toon; CODEX=/Applications/ChatGPT.app/Contents/Resources/codex-cli/bin/codex; L=logs/lam-het.txt; CHI="muoi-ngay-huu-thu ho-phai-thua"
thieu() { node -e "const fs=require('fs');let n=0;for(const s of process.argv.slice(1))for(const c of fs.readdirSync('truyen/'+s+'/chapters')){const d='truyen/'+s+'/chapters/'+c,j=d+'/script.json';if(!fs.existsSync(j))continue;const S=require('./'+j);n+=S.panels.filter((p,i)=>!p.reuse&&!fs.existsSync(d+'/out/'+(p.image||String(i+1).padStart(2,'0'))+'.png')).length}console.log(n)" $CHI; }
cho() { while echo "Trả lời: OK" | $CODEX exec -s read-only --skip-git-repo-check -C /tmp - 2>&1 | grep -q "out of credits"; do sleep 600; done; echo "$(date '+%d/%m %H:%M') có credit, còn $(thieu) khung" >> $L; }
ban_mau() { for S in $CHI; do (for i in 1 2 3; do [ "$(TRUYEN=$S node tools/ve-anh/ve-sheet.mjs | grep -c 'characters/.*/default.png:')" -eq 0 ] && break
    TRUYEN=$S node tools/ve-anh/ve-sheet.mjs | $CODEX exec -s workspace-write --skip-git-repo-check -C . - > logs/ve-$S-sheet-$i.txt 2>&1; done) & sleep 15; done; wait; }
if [ "${GIAI_DOAN:-2}" = 1 ]; then
  cho; ban_mau
  for S in $CHI; do TRUYEN=$S bash tools/ve-anh/ve-vat.sh >> $L 2>&1 & sleep 15; done; wait
  for S in $CHI; do (TRUYEN=$S DOI=1 bash tools/ve-anh/ve.sh 1 >> $L 2>&1; TRUYEN=$S node tools/ve-anh/nen-anh.mjs >/dev/null 2>&1) & sleep 15; done; wait
  echo "$(date '+%d/%m %H:%M') GIAI ĐOẠN 1 XONG, chờ chấm" >> $L; exit 0
fi
while [ "$(thieu)" -gt 0 ]; do
  cho; ban_mau
  for S in $CHI; do TRUYEN=$S bash tools/ve-anh/ve-vat.sh >> $L 2>&1 & sleep 15; done; wait
  mkdir -p logs/cu; mv logs/ve-*-ch*-*.txt logs/cu/ 2>/dev/null
  CHI="$CHI" DOI=${DOI:-1} bash tools/ve-anh/ve-con-thieu.sh 4 >> $L 2>&1
  git add truyen/*/chapters truyen/*/places truyen/*/props public/truyen src/data/anh.json >/dev/null 2>&1; git commit -qm "Vẽ tiếp truyện 3-4 (tự động, $(date '+%d/%m %H:%M'))" >/dev/null 2>&1
  echo "$(date '+%d/%m %H:%M') hết lượt, còn $(thieu) khung" >> $L
  [ -e logs/.dung ] || { echo "dừng không phải vì hết credit: xem log" >> $L; break; } # lỗi thật thì không vòng lại đốt credit
  sleep 900
done
echo "$(date '+%d/%m %H:%M') XONG: còn $(thieu) khung, chờ chấm + bìa" >> $L
