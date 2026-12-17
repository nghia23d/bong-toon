#!/usr/bin/env bash
# Chờ credit Codex (thử 10 phút/lần) rồi vẽ song song chương thử truyện 3 + truyện 4 (9 khung Hương Cuối còn lại do logs/tu-dong.sh lo).
cd ~/bong-toon; CODEX=/Applications/ChatGPT.app/Contents/Resources/codex-cli/bin/codex
while echo "Trả lời: OK" | $CODEX exec -s read-only --skip-git-repo-check -C /tmp - 2>&1 | grep -q "out of credits"; do sleep 600; done
echo "$(date '+%H:%M') có credit, vẽ chương thử truyện 3 + 4"
for S in muoi-ngay-huu-thu ho-phai-thua; do (TRUYEN=$S DOI=1 bash tools/ve-anh/ve.sh 1 && TRUYEN=$S node tools/ve-anh/nen-anh.mjs; echo "$(date '+%H:%M') xong ch1 $S") & done
wait; echo XONG
