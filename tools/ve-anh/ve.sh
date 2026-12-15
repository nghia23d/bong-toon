#!/usr/bin/env bash
# Vẽ các khung còn thiếu của một chương bằng Codex CLI (công cụ vẽ ảnh có sẵn trong Codex, không cần API key).
# Chạy từ gốc repo: bash tools/ve-anh/ve.sh <số chương>   → ảnh PNG vào tools/ve-anh/out/<chương>/, sau đó chạy node tools/ve-anh/nen-anh.mjs
# Lặp tối đa 4 lượt cho tới khi đủ khung; khung đã có thì không vẽ lại (muốn vẽ lại một khung: xóa file PNG của khung đó).
set -uo pipefail
CH=$(printf '%02d' "$1"); DIR=tools/ve-anh; CODEX=${CODEX:-/Applications/ChatGPT.app/Contents/Resources/codex-cli/bin/codex}
mkdir -p "$DIR/out/$CH" "$DIR/log"
REFS=(-i "$DIR/ref/sheet-a.png" -i "$DIR/ref/sheet-b.png" -i "$DIR/ref/sheet-mat.png"); [ -f "$DIR/ref/neo.png" ] && REFS+=(-i "$DIR/ref/neo.png")
# Ảnh mẫu nét vẽ (chỉ để ở máy, không đưa lên git vì là ảnh chụp truyện của người khác): tools/ve-anh/mau-net/*.jpg
for f in "$DIR"/mau-net/*.jpg "$DIR"/mau-net/*.png; do [ -f "$f" ] && REFS+=(-i "$f"); done
TOTAL=$(node -e "import('./src/data/gio-nguoc.js').then(m=>console.log(m.CHAPTERS.find(c=>c.n===$1).panels.length))")
for TRY in 1 2 3 4; do
  HAVE=$(ls "$DIR/out/$CH"/[0-9][0-9].png 2>/dev/null | wc -l | tr -d ' ')
  [ "$HAVE" -ge "$TOTAL" ] && break
  node "$DIR/tao-prompt.mjs" "$1" | "$CODEX" exec -s workspace-write --skip-git-repo-check -C "$DIR" "${REFS[@]}" - > "$DIR/log/$CH-$TRY.txt" 2>&1
done
echo "chương $1: $(ls "$DIR/out/$CH"/[0-9][0-9].png 2>/dev/null | wc -l | tr -d ' ')/$TOTAL khung"
