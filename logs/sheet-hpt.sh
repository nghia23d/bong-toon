#!/usr/bin/env bash
# Bản mẫu 6 nhân vật Hổ Phải Thua (16/12 tối), thiếu thì thử lại 1 lần.
cd ~/bong-toon; S=ho-phai-thua; R=truyen/$S; CODEX=/Applications/ChatGPT.app/Contents/Resources/codex-cli/bin/codex
MAU=$(node --input-type=module -e "process.env.TRUYEN='$S';const m=await import('./tools/ve-anh/khoi.mjs');console.log(m.MAU||'/khong-co')")
REFS=(); for f in "${MAU:-/khong-co}"/*; do [ -f "$f" ] && REFS+=(-i "$f"); done
for lan in 1 2; do
  [ "$(ls $R/characters/*/default.png 2>/dev/null | wc -l)" -ge 6 ] && break
  TRUYEN=$S node tools/ve-anh/ve-sheet.mjs | $CODEX exec -s workspace-write --skip-git-repo-check -C . "${REFS[@]}" - > logs/ve-$S-sheet-$lan.txt 2>&1
done
echo "$(date '+%H:%M') bản mẫu HPT: $(ls $R/characters/*/default.png 2>/dev/null | wc -l)/6"
