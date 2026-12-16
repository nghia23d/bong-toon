#!/usr/bin/env bash
# Vẽ nốt mọi ảnh còn thiếu của mọi truyện (truyện gốc + truyen/*), rồi nén. Chạy từ gốc repo: bash tools/ve-anh/ve-con-thieu.sh
# Dùng khi lượt vẽ bị ngắt (hết credit Codex, mất mạng…): chỉ chương nào còn khung vẽ chưa có ảnh mới chạy.
# Hết credit giữa chừng thì dừng hẳn (log có "out of credits"), không thử tiếp vô ích.
set -uo pipefail
thieu() { node -e "const fs=require('fs'),s=require('./$1/script.json');console.log(s.panels.filter(p=>!p.reuse&&!fs.existsSync('$1/out/'+p.image+'.png')).length)"; }
for R in . truyen/*; do
  [ -d "$R/chapters" ] || continue
  SLUG=; [ "$R" != . ] && SLUG=$(basename "$R")
  for D in "$R"/chapters/ch*/; do
    D=${D%/}; N=$((10#${D##*ch}))
    [ "$(thieu "$D")" -gt 0 ] || continue
    echo "== ${SLUG:-gio-nguoc} chương $N: thiếu $(thieu "$D") ảnh"
    TRUYEN=$SLUG bash tools/ve-anh/ve.sh "$N"
    if grep -qs "^ERROR:.*out of credits" logs/ve-${SLUG:+$SLUG-}ch$(printf '%02d' "$N")-*.txt; then echo "Codex hết credit, dừng."; exit 1; fi
  done
  TRUYEN=$SLUG node tools/ve-anh/nen-anh.mjs
done
echo XONG
