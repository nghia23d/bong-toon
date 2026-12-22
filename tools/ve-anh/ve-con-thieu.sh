#!/usr/bin/env bash
# Vẽ nốt mọi ảnh còn thiếu bằng Codex, rồi nén. Chạy từ gốc repo: CHI="huong-cuoi" bash tools/ve-anh/ve-con-thieu.sh [số luồng, mặc định 3]
# CHI (bắt buộc) = các truyện được vẽ: truyện vẽ bằng máy Mac mà lọt vào đây là lệch nét và tốn credit.
# Chạy song song nhiều luồng Codex: mỗi chương bị khoá (thư mục out/.dang-ve chứa PID) nên hai luồng không bao giờ vẽ trùng một chương.
# Không lẫn ảnh giữa các luồng: mỗi phiên Codex lưu ảnh ở ~/.codex/generated_images/<mã phiên>/ riêng.
# Hết credit / hết hạn mức thì mọi luồng dừng (log có dòng "ERROR: ...", cờ logs/.dung), không thử tiếp vô ích.
set -uo pipefail
: "${CHI:?cần đặt CHI = các truyện được vẽ, ví dụ CHI=huong-cuoi}"
thieu() { node -e "const fs=require('fs'),s=require('./$1/script.json');console.log(s.panels.filter(p=>!p.reuse&&!fs.existsSync('$1/out/'+p.image+'.png')).length)"; }
khoa() { mkdir -p "$1/out"; local L=$1/out/.dang-ve; if mkdir "$L" 2>/dev/null || { ! kill -0 "$(cat "$L/pid" 2>/dev/null)" 2>/dev/null && rm -rf "$L" && mkdir "$L" 2>/dev/null; }; then echo $$ > "$L/pid"; return 0; fi; return 1; }
luong() { # một luồng: đi qua mọi chương, chương nào thiếu ảnh và chưa ai khoá thì vẽ
  for R in . truyen/*; do
    [ -d "$R/chapters" ] || continue
    SLUG=; [ "$R" != . ] && SLUG=$(basename "$R")
    [[ " $CHI " != *" ${SLUG:-gio-nguoc} "* ]] && continue # CHI="huong-cuoi gio-nguoc": chỉ vẽ các truyện này
    for D in "$R"/chapters/ch*/; do
      D=${D%/}; N=$((10#${D##*ch}))
      [ -e logs/.dung ] && return
      [ "$(thieu "$D")" -gt 0 ] && khoa "$D" || continue
      echo "== [luồng $1] ${SLUG:-gio-nguoc} chương $N: thiếu $(thieu "$D") ảnh"
      TRUYEN=$SLUG bash tools/ve-anh/ve.sh "$N"
      rm -rf "$D/out/.dang-ve"
      # chỉ xét log của lượt này (mới hơn mốc MOC): log cũ còn dòng hết credit từng làm dừng nhầm cả lượt
      if find logs -name "ve-${SLUG:+$SLUG-}ch$(printf '%02d' "$N")-*.txt" -newer "$MOC" -exec grep -qsE "^ERROR:.*(out of credits|usage limit)" {} \; -print 2>/dev/null | grep -q .; then echo "Codex hết credit/hạn mức, dừng."; touch logs/.dung; return; fi
    done
  done
}
rm -f logs/.dung; MOC=$(mktemp); export MOC; trap 'rm -f "$MOC"' EXIT # mốc thời gian để cuối lượt dọn đồ Codex sinh ra
for i in $(seq 1 "${1:-3}"); do luong "$i" & sleep 20; done
wait
for R in . truyen/*; do [ -d "$R/chapters" ] && TRUYEN=$([ "$R" != . ] && basename "$R") node tools/ve-anh/nen-anh.mjs; done
python3 tools/ve-anh/do-token.py "$MOC" # ghi token đợt này vào logs/token.csv trước khi xóa log
# dọn đồ Codex của lượt này (ảnh đã copy vào out/; mỗi phiên vẽ ~30 MB vì chứa ảnh base64) để không đầy ổ
find ~/.codex/generated_images -type f -newer "$MOC" -delete 2>/dev/null; find ~/.codex/sessions -name '*.jsonl' -newer "$MOC" -print0 2>/dev/null | xargs -0 grep -l -m1 '"cwd":"[^"]*bong-toon' 2>/dev/null | tr '\n' '\0' | xargs -0 rm -f
[ -e logs/.dung ] && echo "DỪNG vì hết credit" || echo XONG
