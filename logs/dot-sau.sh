#!/usr/bin/env bash
# Lần reset sau: chờ credit → vẽ nốt ảnh mẫu bối cảnh (2 truyện song song) → khung 13 truyện 3 + 5 khung còn lại ch1 truyện 4 → dừng chờ chấm. Kết quả: logs/dot-sau.txt
cd ~/bong-toon; CODEX=/Applications/ChatGPT.app/Contents/Resources/codex-cli/bin/codex; L=logs/dot-sau.txt
while echo "Trả lời: OK" | $CODEX exec -s read-only --skip-git-repo-check -C /tmp - 2>&1 | grep -q "out of credits"; do sleep 600; done
echo "$(date '+%d/%m %H:%M') có credit" >> $L; M=$(mktemp)
for S in muoi-ngay-huu-thu ho-phai-thua; do TRUYEN=$S bash tools/ve-anh/ve-vat.sh >> $L 2>&1 & sleep 15; done; wait
for S in muoi-ngay-huu-thu ho-phai-thua; do (TRUYEN=$S DOI=1 bash tools/ve-anh/ve.sh 1 >> $L 2>&1; TRUYEN=$S node tools/ve-anh/nen-anh.mjs >/dev/null 2>&1) & sleep 15; done; wait
echo "ĐO: $(python3 tools/ve-anh/do-token.py $M)" >> $L; find ~/.codex/generated_images -type f -newer $M -delete; rm -f $M
echo "$(date '+%H:%M') XONG, chờ chấm ch1 truyện 3+4" >> $L
