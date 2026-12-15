#!/usr/bin/env bash
# Vẽ lần lượt nhiều chương rồi nén ảnh. Chạy từ gốc repo: bash tools/ve-anh/ve-het.sh 1 10
for n in $(seq "$1" "$2"); do bash tools/ve-anh/ve.sh "$n"; node tools/ve-anh/nen-anh.mjs; done
