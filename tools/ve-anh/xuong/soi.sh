#!/bin/zsh
# TRUYEN=<slug> zsh soi.sh NN: xếp cả chương thành tờ lớn, mỗi tờ 7 khung cao 1000 → .may-ve/soi/NN-1.jpg …
cd "${0:A:h}/../../.."; mkdir -p .may-ve/soi; N=$1; F=(truyen/${TRUYEN:-chay-truoc-bien}/chapters/ch$N/out/*.png)
i=1; k=1; while (( i <= $#F )); do .may-ve/venv/bin/python tools/ve-anh/xuong/to_anh.py $PWD/.may-ve/soi/$N-$k.jpg 7 1000 ${F[i,i+6]} > /dev/null; (( i+=7, k+=1 )); done; echo "$#F khung, $((k-1)) tờ"
