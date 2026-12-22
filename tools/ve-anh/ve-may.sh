#!/usr/bin/env bash
# Vẽ các khung còn thiếu của một chương bằng model chạy trên máy Mac (FLUX.2 klein 4B, Apache 2.0): miễn phí, ~110 giây/ảnh, không tốn credit Codex.
# Chạy từ gốc repo: TRUYEN=<slug> bash tools/ve-anh/ve-may.sh <số chương>   · RA=<thư mục> để ảnh thử ra chỗ khác · HAT=<số> đổi hạt giống khi vẽ lại
# Lần đầu tự cài vào .may-ve/ (~5 GB, không lên git); xong truyện thì xoá: rm -rf .may-ve
set -euo pipefail
N=$1; M=$PWD/.may-ve; export HF_HOME=$M/hf
[ -x "$M/venv/bin/mflux-generate-flux2-edit" ] || { mkdir -p "$M"; uv venv -q --python 3.12 "$M/venv"; uv pip install -q --python "$M/venv/bin/python" mflux==0.25.0; }
[ -f "$M/model/transformer/0.safetensors" ] || "$M/venv/bin/hf" download AITRADER/FLUX2-klein-4B-mlx-4bit --local-dir "$M/model"
mkdir -p logs
MAY=1 node tools/ve-anh/tao-prompt.mjs "$N" | while IFS= read -r D; do
  OUT=$(jq -r .out <<<"$D"); [ -n "${RA:-}" ] && OUT=$RA/$(basename "$OUT"); mkdir -p "$(dirname "$OUT")"
  REFS=(); while IFS= read -r f; do REFS+=("$f"); done < <(jq -r '.refs[]' <<<"$D")
  # khung không có ảnh mẫu (cảnh vật) dùng lệnh vẽ từ chữ, nhanh gấp đôi
  if [ ${#REFS[@]} -gt 0 ]; then LENH=(mflux-generate-flux2-edit --image-paths "${REFS[@]}"); else LENH=(mflux-generate-flux2); fi
  T=$SECONDS
  HF_HUB_OFFLINE=1 "$M/venv/bin/${LENH[0]}" "${LENH[@]:1}" --model "$M/model" --base-model flux2-klein-4b --steps 4 --seed "${HAT:-7}" --low-ram --width 832 --height 1248 --prompt "$(jq -r .prompt <<<"$D")" --output "$OUT" </dev/null > logs/ve-may.txt 2>&1 || { tail -3 logs/ve-may.txt; exit 1; }
  echo "$(date '+%H:%M') $OUT $((SECONDS - T)) giây"
done
