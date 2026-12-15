#!/usr/bin/env bash
# Vẽ các khung còn thiếu của một chương bằng Codex CLI. Chạy từ gốc repo: bash tools/ve-anh/ve.sh <số chương>
# Ảnh PNG vào chapters/chXX/out/; sau đó chạy node tools/ve-anh/nen-anh.mjs. Lặp tối đa 4 lượt tới khi đủ; khung đã có thì bỏ qua.
set -uo pipefail
N=$1; CH=$(printf '%02d' "$N"); OUT=chapters/ch$CH/out; CODEX=${CODEX:-/Applications/ChatGPT.app/Contents/Resources/codex-cli/bin/codex}
mkdir -p "$OUT" logs
REFS=(); for f in characters/*/default.png style/anchor-*.png tools/ve-anh/mau-net/*; do [ -f "$f" ] && REFS+=(-i "$f"); done
NEED=$(node -e "const s=require('./chapters/ch$CH/script.json');console.log(s.panels.filter(p=>!p.reuse).length)")
for TRY in 1 2 3 4; do
  HAVE=$(ls "$OUT"/[0-9][0-9].png 2>/dev/null | wc -l | tr -d ' ')
  [ "$HAVE" -ge "$NEED" ] && break
  node tools/ve-anh/tao-prompt.mjs "$N" | "$CODEX" exec -s workspace-write --skip-git-repo-check -C . "${REFS[@]}" - > "logs/ve-ch$CH-$TRY.txt" 2>&1
done
HAVE=$(ls "$OUT"/[0-9][0-9].png 2>/dev/null | wc -l | tr -d ' ')
echo "$(date '+%Y-%m-%d %H:%M'),ch$CH,$HAVE/$NEED khung,$TRY lượt" >> logs/cost.csv
echo "chương $N: $HAVE/$NEED khung"
