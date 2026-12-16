#!/usr/bin/env bash
# Chờ credit → THỬ NHỎ 1 chương (Hương Cuối ch9: 6 khung = 3 ảnh đôi = đúng 1 lô) → đo → ổn mới chạy song song. Kết quả: logs/thu.txt
cd ~/bong-toon; CODEX=/Applications/ChatGPT.app/Contents/Resources/codex-cli/bin/codex; L=logs/thu.txt
while echo "Trả lời: OK" | $CODEX exec -s read-only --skip-git-repo-check -C /tmp - 2>&1 | grep -q "out of credits"; do sleep 600; done
echo "$(date '+%d/%m %H:%M') có credit → thử ch9 Hương Cuối" >> $L
M=$(mktemp); touch $M; sleep 1
TRUYEN=huong-cuoi DOI=1 bash tools/ve-anh/ve.sh 9 >> $L 2>&1
D=$(python3 tools/ve-anh/do-token.py $M); echo "ĐO: $D" >> $L
find ~/.codex/generated_images -type f -newer $M -delete 2>/dev/null; rm -f $M
CO=$(ls truyen/huong-cuoi/chapters/ch09/out/{06b,08b,11b,16c,19b,23c}.png 2>/dev/null | wc -l | tr -d ' ')
MOI=$(echo "$D" | sed -n 's/.*~\([0-9.]*\)\/lệnh vẽ.*/\1/p')
# đạt: đủ 6 khung và phần chữ ≤ 2.5 credit/lệnh vẽ (trước sửa: 5.1)
if [ "$CO" -ge 6 ] && awk "BEGIN{exit !($MOI <= 2.5)}"; then
  echo "$(date '+%H:%M') ĐẠT ($CO/6 khung, $MOI credit chữ/lệnh) → chạy song song" >> $L
  ( CHI=huong-cuoi DOI=1 bash tools/ve-anh/ve-con-thieu.sh 2 >> $L 2>&1 ) &
  for S in muoi-ngay-huu-thu ho-phai-thua; do ( M2=$(mktemp); [ $S = muoi-ngay-huu-thu ] && [ ! -f truyen/$S/characters/kinhtrieu/default.png ] && TRUYEN=$S node tools/ve-anh/ve-sheet.mjs | $CODEX exec -s workspace-write --skip-git-repo-check -C . - >> logs/ve-$S-sheet.txt 2>&1; TRUYEN=$S DOI=1 bash tools/ve-anh/ve.sh 1 >> $L 2>&1; TRUYEN=$S node tools/ve-anh/nen-anh.mjs >/dev/null 2>&1; echo "ĐO ch1 $S: $(python3 tools/ve-anh/do-token.py $M2)" >> $L; rm -f $M2 ) & sleep 20; done
  wait; find ~/.codex/generated_images -type f -mmin +5 -delete 2>/dev/null
  echo "$(date '+%H:%M') XONG, chờ Claude soát ch1 truyện 3+4" >> $L
else
  echo "$(date '+%H:%M') CHƯA ĐẠT ($CO/6 khung, $MOI credit chữ/lệnh) → DỪNG, không chạy song song" >> $L
fi
