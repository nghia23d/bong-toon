#!/usr/bin/env bash
# Vẽ hết bản mẫu đồ vật + ảnh mẫu bối cảnh còn thiếu của TRUYEN, mỗi phiên Codex 3 tấm; 2 phiên liền không thêm tấm nào thì dừng.
cd "$(dirname "$0")/../.." || exit 1; [ "${TRUYEN:-}" = gio-nguoc ] && TRUYEN=; R=${TRUYEN:+truyen/$TRUYEN}; R=${R:-.}; CODEX=${CODEX:-/Applications/ChatGPT.app/Contents/Resources/codex-cli/bin/codex}
FLAGS=(--disable multi_agent --disable plugins --disable apps --disable browser_use --disable computer_use --disable goals --disable skill_search --disable tool_suggest --disable in_app_browser)
dem() { ls $R/props/*.png $R/places/[!_]*.png 2>/dev/null | wc -l | tr -d ' '; }
TRUOC=-1; KHONG=0
for TRY in $(seq 1 20); do
  [ "$(node tools/ve-anh/ve-vat.mjs | grep -c '^- ')" -eq 0 ] && break
  N=$(dem); [ "$N" -le "$TRUOC" ] && KHONG=$((KHONG + 1)) || KHONG=0; [ "$KHONG" -ge 1 ] && { echo "phiên trước không thêm tấm nào: DỪNG, xem log"; break; }; TRUOC=$N
  node tools/ve-anh/ve-vat.mjs | "$CODEX" exec -s workspace-write --skip-git-repo-check -C . "${FLAGS[@]}" - > "logs/ve-${TRUYEN:-gio-nguoc}-vat-$TRY.txt" 2>&1
  node tools/ve-anh/tach-doi.mjs "$R/places" # cắt ảnh 2 địa điểm
  grep -qE "^ERROR:.*(out of credits|usage limit)" "logs/ve-${TRUYEN:-gio-nguoc}-vat-$TRY.txt" && { echo "hết credit"; break; }
done
echo "$(date '+%H:%M') ${TRUYEN:-gio-nguoc}: $(dem) ảnh mẫu đồ vật + bối cảnh, còn thiếu $(node tools/ve-anh/ve-vat.mjs | grep -c '^- ')"
