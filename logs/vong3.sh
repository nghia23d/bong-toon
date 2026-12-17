#!/usr/bin/env bash
# 18/12: chờ credit → vẽ lại 17 khung sau chấm (lam-het.sh) → vẽ bìa 2 truyện cổ trang (thử lại tối đa 30 lần, mỗi lần chờ credit).
cd ~/bong-toon; CODEX=/Applications/ChatGPT.app/Contents/Resources/codex-cli/bin/codex; L=logs/lam-het.txt
XEM=0 DOI=1 bash logs/lam-het.sh
cho() { while echo "Trả lời: OK" | $CODEX exec -s read-only --skip-git-repo-check -C /tmp - 2>&1 | grep -q "out of credits"; do sleep 120; done; }
bia() { for i in $(seq 30); do [ -f truyen/$1/ref/bia.png ] && break; cho; bash logs/bia-moi.sh "$@" >> $L 2>&1; [ -f truyen/$1/ref/bia.png ] || sleep 600; done; }
bia ho-phai-thua cam,mun,thua,bach truyen/ho-phai-thua/chapters/ch04/out/23c.png
bia muoi-ngay-huu-thu tien,dien,hac truyen/muoi-ngay-huu-thu/chapters/ch05/out/20.png
echo "$(date '+%d/%m %H:%M') XONG vòng 3 + bìa, chờ chấm" >> $L
