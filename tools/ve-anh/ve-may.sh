#!/usr/bin/env bash
# Vẽ các khung còn thiếu bằng model chạy trên máy Mac (FLUX.2 klein 4B, Apache 2.0): miễn phí, 40–75 giây/ảnh, không tốn credit Codex.
# Chạy từ gốc repo: TRUYEN=<slug> bash tools/ve-anh/ve-may.sh <số chương> [chương nữa…]   · RA=<thư mục> để ảnh thử ra chỗ khác · HAT=<số> đổi hạt giống khi vẽ lại
# Lần đầu tự cài vào .may-ve/ (~5 GB, không lên git); xong truyện thì xoá: rm -rf .may-ve
set -euo pipefail
M=$PWD/.may-ve; export HF_HOME=$M/hf
[ -x "$M/venv/bin/mflux-generate-flux2-edit" ] || { mkdir -p "$M"; uv venv -q --python 3.12 "$M/venv"; uv pip install -q --python "$M/venv/bin/python" mflux==0.25.0; }
[ -f "$M/model/transformer/0.safetensors" ] || "$M/venv/bin/hf" download AITRADER/FLUX2-klein-4B-mlx-4bit --local-dir "$M/model"
mkdir -p logs
for N; do MAY=1 node tools/ve-anh/tao-prompt.mjs "$N" | HF_HUB_OFFLINE=1 nice -n 10 "$M/venv/bin/python" tools/ve-anh/ve-may.py 2> logs/ve-may.txt || { tail -3 logs/ve-may.txt; exit 1; }; done
