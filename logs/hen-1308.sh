while [ $(date +%s) -lt 1797401308 ]; do sleep 60; done; cd ~/bong-toon && CHI="huong-cuoi" DOI=1 bash tools/ve-anh/ve-con-thieu.sh 5 > logs/ve-con-thieu.txt 2>&1
