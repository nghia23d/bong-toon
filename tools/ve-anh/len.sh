#!/bin/zsh
# TRUYEN=<slug> zsh tools/ve-anh/len.sh "lời ghi" [deploy]: nén ảnh → soát chữ (hỏng là dừng) → ghi git, đẩy → (đưa lên web). KY="Co-Authored-By: …" nếu cần ghi tên ở cuối
cd "${0:A:h}/../.."
[ -x .may-ve/venv/bin/python ] && nice .may-ve/venv/bin/python tools/ve-anh/xuong/ne_mat.py   # dấu chìm né mặt
nice node tools/ve-anh/nen-anh.mjs | tail -1
k=$(npm run -s check 2>&1 | tail -4); echo "$k"; [[ "$k" == *"✗"* ]] && { echo "DỪNG: lỗi chữ"; exit 1 }
git add -A; git diff --cached --quiet || git commit -qm "$1" ${KY:+-m "$KY"}
git pull -q --rebase && git push -q || { echo "DỪNG: git"; exit 1 }; git log -1 --oneline
[[ "$2" == deploy ]] || exit 0
nice npm run deploy > .may-ve/deploy.log 2>&1; echo "deploy: $?"; tail -1 .may-ve/deploy.log
git add -A; git diff --cached --quiet || { git commit -qm "Ảnh nhỏ" ${KY:+-m "$KY"}; git push -q }
