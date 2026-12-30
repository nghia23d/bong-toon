#!/bin/bash
# Áp một vòng sửa lời rồi in lại cho biên tập và cho người đọc lạ: tools/loi/vong.sh <slug> <vòng> [chương…]
cd "$(dirname "$0")/../.."; export TRUYEN=$1; v=$2; shift 2; O=tools/ve-anh/out/loi/$TRUYEN
python3 tools/loi/ap-loi.py --thu "$@" || exit 1
python3 tools/loi/ap-loi.py "$@" && mkdir -p $O/v$v && mv $O/ch[0-9][0-9].txt $O/v$v/
python3 tools/loi/in-loi.py; python3 tools/loi/cho-doc.py "$@"
node tools/kiem-tra.mjs | grep -i "$TRUYEN\|✓\|✗" | tail -8
