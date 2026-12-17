#!/usr/bin/env bash
# Vẽ bìa (chỉ bìa, chưa vẽ chân dung) cho 2 truyện cổ trang; mỗi lệnh tối đa 5 ảnh mẫu. Chạy: bash logs/bia-moi.sh <slug> <main,ids> <khung neo nét>
cd ~/bong-toon; CODEX=/Applications/ChatGPT.app/Contents/Resources/codex-cli/bin/codex; S=$1; H=truyen/$S
REFS=(); for id in ${2//,/ }; do REFS+=(-i $H/characters/$id/default.png); done; REFS+=(-i $3)
TRUYEN=$S node tools/ve-anh/ve-bia.mjs --main=$2 | grep -v 'portrait.png —' | $CODEX exec -s workspace-write --skip-git-repo-check -C . "${REFS[@]}" - > logs/ve-bia-$S.txt 2>&1
ls -la $H/ref/bia.png && TRUYEN=$S node tools/ve-anh/nen-anh.mjs | tail -1; echo "$(date '+%H:%M') XONG bìa $S"
