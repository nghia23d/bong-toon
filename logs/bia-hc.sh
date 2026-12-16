#!/usr/bin/env bash
# Vẽ lại chân dung Vân + bìa Hương Cuối sau khi đổi bản mẫu Vân.
cd ~/bong-toon; CODEX=/Applications/ChatGPT.app/Contents/Resources/codex-cli/bin/codex; H=truyen/huong-cuoi
REFS=(); for f in $H/characters/*/default.png $H/chapters/ch10/out/16b.png $H/chapters/ch03/out/06.png; do [ -f "$f" ] && REFS+=(-i "$f"); done
TRUYEN=huong-cuoi node tools/ve-anh/ve-bia.mjs --main=van,luc,giang,man | $CODEX exec -s workspace-write --skip-git-repo-check -C . "${REFS[@]}" - > logs/ve-bia-huong-cuoi.txt 2>&1
ls $H/ref/bia.png $H/characters/*/portrait.png 2>&1
TRUYEN=huong-cuoi node tools/ve-anh/nen-anh.mjs; echo "$(date '+%H:%M') XONG bìa"
