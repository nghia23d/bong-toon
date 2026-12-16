#!/usr/bin/env bash
# Vẽ các khung còn thiếu của một chương bằng Codex CLI. Chạy từ gốc repo: bash tools/ve-anh/ve.sh <số chương>
# Truyện khác truyện ở gốc: TRUYEN=<slug> bash tools/ve-anh/ve.sh <số chương>  (dữ liệu ở truyen/<slug>/)
# Vẽ đôi (tốn credit bằng nửa, khung thấp hơn ~11%): DOI=1 bash tools/ve-anh/ve.sh <số chương>
# Ảnh PNG vào chapters/chXX/out/; sau đó chạy node tools/ve-anh/nen-anh.mjs. Lặp tối đa 4 lượt tới khi đủ; khung đã có thì bỏ qua.
set -uo pipefail
N=$1; CH=$(printf '%02d' "$N"); R=${TRUYEN:+truyen/$TRUYEN}; R=${R:-.}; OUT=$R/chapters/ch$CH/out; TAG=${TRUYEN:+$TRUYEN-}; CODEX=${CODEX:-/Applications/ChatGPT.app/Contents/Resources/codex-cli/bin/codex}
mkdir -p "$OUT" logs
MAU=$(node --input-type=module -e "const m=await import('./tools/ve-anh/khoi.mjs');console.log(m.MAU||'/khong-co')")
# chỉ đính kèm bản mẫu nhân vật có mặt trong các khung còn thiếu (đỡ credit)
CAST=$(node -e "const fs=require('fs'),s=require('./$R/chapters/ch$CH/script.json');console.log([...new Set(s.panels.filter((p,i)=>!p.reuse&&!fs.existsSync('$OUT/'+(p.image||String(i+1).padStart(2,'0'))+'.png')).flatMap(p=>p.cast.map(c=>c.id)))].join(' '))")
REFS=(); for c in $CAST; do f=$R/characters/$c/default.png; [ -f "$f" ] && REFS+=(-i "$f"); done
for f in "$R"/style/anchor-*.png "$MAU"/*; do [ -f "$f" ] && REFS+=(-i "$f"); done
# số khung (không reuse) đã có ảnh; tên ảnh = trường image, chưa có thì số thứ tự
have() { node -e "const fs=require('fs'),s=require('./$R/chapters/ch$CH/script.json');console.log(s.panels.filter((p,i)=>!p.reuse&&fs.existsSync('$OUT/'+(p.image||String(i+1).padStart(2,'0'))+'.png')).length)"; }
NEED=$(node -e "const s=require('./$R/chapters/ch$CH/script.json');console.log(s.panels.filter(p=>!p.reuse).length)")
for TRY in 1 2 3 4; do
  HAVE=$(have)
  [ "$HAVE" -ge "$NEED" ] && break
  node tools/ve-anh/tao-prompt.mjs "$N" | "$CODEX" exec -s workspace-write --skip-git-repo-check -C . "${REFS[@]}" - > "logs/ve-${TAG}ch$CH-$TRY.txt" 2>&1
  [ "${DOI:-}" = 1 ] && node tools/ve-anh/tach-doi.mjs "$OUT" # vẽ đôi: cắt ảnh 2 khung thành 2 file
  grep -qE "^ERROR:.*(out of credits|usage limit)" "logs/ve-${TAG}ch$CH-$TRY.txt" && { echo "Codex hết credit"; break; }
done
HAVE=$(have)
echo "$(date '+%Y-%m-%d %H:%M'),${TAG}ch$CH,$HAVE/$NEED khung,$TRY lượt" >> logs/cost.csv
echo "chương $N: $HAVE/$NEED khung"
