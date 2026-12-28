#!/usr/bin/env bash
# Hàng đợi vẽ Codex theo cặp khung, chạy nền cả nhiều chương. Chạy từ gốc repo:
#   TRUYEN=<slug> bash tools/ve-anh/hang-cap.sh <việc.txt> [số luồng, mặc định 3] [% cửa sổ 5 giờ tối đa, mặc định 95] [% tuần tối đa, mặc định 88]
# việc.txt: mỗi dòng "<chương> <các cặp>", ví dụ "1 01+12 02+04 03+09" (chép từ ghep-cap.mjs). Khung có ảnh rồi thì bỏ qua, chạy lại không tốn thêm.
# Chạm mức 5 giờ thì ngủ tới lúc cửa sổ mở lại rồi làm tiếp; chạm mức tuần thì dừng hẳn.
set -uo pipefail
V=$1 L=${2:-3} M5=${3:-95} MT=${4:-88}
cho() { while :; do read -r p g t < <(python3 tools/ve-anh/han-muc.py); [ "$t" -ge "$MT" ] && { echo "DỪNG: tuần đã dùng $t%"; exit 3; }; [ "$p" -lt "$M5" ] && return; echo "$(date +%H:%M) cửa sổ đã dùng $p%, chờ $((g / 60)) phút"; sleep $((g + 20)); done; }
lam() { read -r n c <<< "$1"; local d=truyen/$TRUYEN/chapters/ch$(printf '%02d' "$n")/out con=; for x in $c; do local thieu=0; for k in ${x//+/ }; do [ -e "$d/$k.png" ] || thieu=1; done; [ $thieu = 1 ] && con="$con $x"; done; [ -z "$con" ] || bash tools/ve-anh/ve-cap.sh "$n" "${con# }"; }
while IFS= read -r d <&3; do
  [ -z "$d" ] && continue
  while [ "$(jobs -rp | wc -l)" -ge "$L" ]; do sleep 5; done
  cho; lam "$d" 3<&- & sleep 8
done 3< "$V"
wait; echo "$(date +%H:%M) XONG"
