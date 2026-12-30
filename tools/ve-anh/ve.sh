#!/usr/bin/env bash
# Vẽ các khung còn thiếu của một chương bằng Codex CLI. Chạy từ gốc repo: bash tools/ve-anh/ve.sh <số chương>
# Truyện khác truyện ở gốc: TRUYEN=<slug> bash tools/ve-anh/ve.sh <số chương>  (dữ liệu ở truyen/<slug>/)
# Vẽ đôi (tốn credit bằng nửa, khung thấp hơn ~11%): DOI=1 bash tools/ve-anh/ve.sh <số chương>
# Ảnh PNG vào chapters/chXX/out/; sau đó chạy node tools/ve-anh/nen-anh.mjs. Mỗi phiên Codex 1 lô 3 ảnh, lặp phiên tới khi đủ (1 phiên không thêm khung là dừng hẳn); khung đã có thì bỏ qua.
set -uo pipefail
[ "${TRUYEN:-}" = gio-nguoc ] && TRUYEN= # Ai Nhốt Gió? nằm ở gốc repo
N=$1; CH=$(printf '%02d' "$N"); R=${TRUYEN:+truyen/$TRUYEN}; R=${R:-.}; OUT=$R/chapters/ch$CH/out; TAG=${TRUYEN:+$TRUYEN-}; CODEX=${CODEX:-/Applications/ChatGPT.app/Contents/Resources/codex-cli/bin/codex}
mkdir -p "$OUT" logs
# Không đính kèm ảnh vào hội thoại (-i): ảnh đính kèm bị gửi lại ở MỌI lượt. Prompt ghi sẵn đường dẫn "Refs:" cho từng khung, công cụ vẽ tự đọc.
# Tắt công cụ không dùng cho gọn ngữ cảnh mỗi lượt (đo: 90K → 71K ký tự).
FLAGS=(--disable multi_agent --disable plugins --disable apps --disable browser_use --disable computer_use --disable goals --disable skill_search --disable tool_suggest --disable in_app_browser)
node tools/ve-anh/kiem-ve.mjs "$N" || { echo "kiem-ve báo lỗi, không vẽ chương $N"; exit 1; } # bắt lỗi trước khi tốn credit
# số khung (không reuse) đã có ảnh; tên ảnh = trường image, chưa có thì số thứ tự
have() { node -e "const fs=require('fs'),s=require('./$R/chapters/ch$CH/script.json');console.log(s.panels.filter((p,i)=>!p.reuse&&fs.existsSync('$OUT/'+(p.image||String(i+1).padStart(2,'0'))+'.png')).length)"; }
NEED=$(node -e "const s=require('./$R/chapters/ch$CH/script.json');console.log(s.panels.filter(p=>!p.reuse).length)")
# mỗi phiên 1 lô 3 ảnh; dừng khi đủ, hoặc 2 phiên liền không thêm được khung nào
TRUOC=-1; KHONG=0
for TRY in $(seq 1 $((NEED / 2 + 6))); do
  HAVE=$(have)
  [ "$HAVE" -ge "$NEED" ] && break
  [ "$HAVE" -le "$TRUOC" ] && KHONG=$((KHONG + 1)) || KHONG=0; [ "$KHONG" -ge 1 ] && { echo "phiên trước không thêm khung nào: DỪNG, xem log, không đốt credit thử lại"; break; }; TRUOC=$HAVE
  node tools/ve-anh/tao-prompt.mjs "$N" | "$CODEX" exec -s workspace-write --skip-git-repo-check -C . "${FLAGS[@]}" - > "logs/ve-${TAG}ch$CH-$TRY.txt" 2>&1
  [ "${DOI:-}" = 1 ] && node tools/ve-anh/tach-doi.mjs "$OUT" # vẽ đôi: cắt ảnh 2 khung thành 2 file
  grep -qE "^ERROR:.*(out of credits|usage limit)" "logs/ve-${TAG}ch$CH-$TRY.txt" && { echo "Codex hết credit"; break; }
done
HAVE=$(have)
echo "$(date '+%Y-%m-%d %H:%M'),${TAG}ch$CH,$HAVE/$NEED khung,$TRY lượt" >> logs/cost.csv
echo "chương $N: $HAVE/$NEED khung"
