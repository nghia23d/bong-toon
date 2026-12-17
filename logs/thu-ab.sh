#!/usr/bin/env bash
# Thử A/B tìm cái gì ngốn hạn mức (17/12): chờ reset, chạy LẦN LƯỢT (không song song, để % hạn mức tách bạch) 1 phiên mỗi kiểu trên Hổ Phải Thua ch9:
#  A = như cũ (Codex tự xem + vẽ lại, vẽ đôi) | B = không tự xem, vẽ đôi | C = không tự xem, vẽ đơn. Mỗi phiên do-token ghi % hạn mức 5h vào logs/token.csv. Xong thì DỪNG chờ chọn.
cd ~/bong-toon; CODEX=/Applications/ChatGPT.app/Contents/Resources/codex-cli/bin/codex; L=logs/lam-het.txt; D=truyen/ho-phai-thua/chapters/ch09
FLAGS=(--disable multi_agent --disable plugins --disable apps --disable browser_use --disable computer_use --disable goals --disable skill_search --disable tool_suggest --disable in_app_browser)
while echo "Trả lời: OK" | $CODEX exec -s read-only --skip-git-repo-check -C /tmp - 2>&1 | grep -q "out of credits"; do sleep 600; done
echo "$(date '+%d/%m %H:%M') THỬ A/B bắt đầu" >> $L
for K in "A 1 1" "B 0 1" "C 0 0"; do set -- $K
  M=$(mktemp); n0=$(ls $D/out/[!_]*.png 2>/dev/null | wc -l)
  TRUYEN=ho-phai-thua XEM=$2 DOI=$3 node tools/ve-anh/tao-prompt.mjs 9 | $CODEX exec -s workspace-write --skip-git-repo-check -C . "${FLAGS[@]}" - > logs/thu-ab-$1.txt 2>&1
  [ "$3" = 1 ] && node tools/ve-anh/tach-doi.mjs $D/out
  n1=$(ls $D/out/[!_]*.png 2>/dev/null | wc -l)
  echo "THỬ $1 (XEM=$2 DOI=$3): +$((n1 - n0)) khung | $(python3 tools/ve-anh/do-token.py $M | tail -1)" >> $L; rm -f $M
  grep -qE "^ERROR:.*(out of credits|usage limit)" logs/thu-ab-$1.txt && { echo "hết credit giữa chừng" >> $L; break; }
done
echo "$(date '+%d/%m %H:%M') THỬ A/B xong, chờ chọn kiểu" >> $L
