#!/usr/bin/env bash
# Deploy từ bản sạch (đúng commit HEAD) khi agent khác đang sửa dở thư mục làm việc. Chạy: bash scripts/deploy-sach.sh
# Bản sao gọn (~80 MB): bỏ PNG gốc (out/, bản mẫu, ảnh chuẩn nét) vì web chỉ dùng ảnh đã nén trong public/. Đừng dùng git worktree đầy đủ: từng làm đầy ổ.
set -euo pipefail
# Chỉ có commit HEAD lên web: truyện mà script ở HEAD còn thiếu ảnh sẽ lên với khung trống (16/12 Tin Nhắn Lúc 23 Giờ 11 bị vậy, lúc đó phải dùng mẹo script cũ + npm run deploy).
git diff --quiet HEAD -- src public truyen || echo "⚠ Có sửa chưa commit trong src/public/truyen: bản này KHÔNG đưa lên."
REPO=$PWD W=$(mktemp -d)/wt; trap 'cd "$REPO"; git worktree remove --force "$W" 2>/dev/null; git worktree prune' EXIT
git worktree add -q --no-checkout "$W" HEAD
git -C "$W" sparse-checkout set --no-cone '/*' '!/chapters/*/out/*.png' '!/truyen/*/chapters/*/out/*.png' '!/tools/ve-anh/ref/' '!/characters/*/*.png' '!/truyen/*/characters/*/*.png' '!/style/' '!/truyen/*/style/'
git -C "$W" checkout -q
ln -s "$PWD/node_modules" "$W/node_modules"
cd "$W" && bash scripts/deploy.sh "$@"
