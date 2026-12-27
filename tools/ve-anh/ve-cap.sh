#!/usr/bin/env bash
# Vẽ đúng các khung mình chọn, tự ghép đôi, một phiên Codex. Chạy từ gốc repo:
#   TRUYEN=<slug> bash tools/ve-anh/ve-cap.sh <chương> "05+16 07+08 21"
# "05+16" = hai khung chung một ảnh ngang (nửa credit); "21" = vẽ riêng. Ghép hai khung dùng chung nhân vật, nơi chốn, đồ vật để ảnh mẫu không quá 5 (in thử: CAP="05+16" XEM=0 node tools/ve-anh/tao-prompt.mjs <chương> | grep Refs).
# Khung đã có PNG trong out/ thì bỏ qua. Mở vài phiên song song được, mỗi phiên khoảng 3 ảnh.
set -uo pipefail
N=$1; export CAP="$2" XEM=0 LO=9 DOI=1; CH=$(printf '%02d' "$((10#$N))"); R=${TRUYEN:+truyen/$TRUYEN}; OUT=${R:-.}/chapters/ch$CH/out; mkdir -p "$OUT" logs
node tools/ve-anh/kiem-ve.mjs "$N" > /dev/null || { node tools/ve-anh/kiem-ve.mjs "$N"; exit 1; }
LOG=logs/ve-${TRUYEN:+$TRUYEN-}ch$CH-$(echo "$CAP" | tr ' +' '__' | cut -c1-40).txt
F=(--disable multi_agent --disable plugins --disable apps --disable browser_use --disable computer_use --disable goals --disable skill_search --disable tool_suggest --disable in_app_browser)
echo "$(date +%H:%M) ch$CH $CAP"
node tools/ve-anh/tao-prompt.mjs "$N" | "${CODEX:-/Applications/ChatGPT.app/Contents/Resources/codex-cli/bin/codex}" exec -s workspace-write --skip-git-repo-check -C . "${F[@]}" - > "$LOG" 2>&1
for c in $CAP; do case $c in *+*) f="$OUT/_doi-${c/+/-}.png"; [ -e "$f" ] || { echo "thiếu $c, xem $LOG"; continue; }; T=$(mktemp -d); mv "$f" "$T/"; node tools/ve-anh/tach-doi.mjs "$T"; mv "$T"/*.png "$OUT/"; rm -rf "$T";; esac; done # cắt trong thư mục riêng để các phiên song song không giẫm nhau
echo "$(date +%H:%M) xong ch$CH $CAP"
