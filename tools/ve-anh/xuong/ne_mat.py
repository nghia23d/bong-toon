#!/usr/bin/env python3
# Dò mặt nhân vật ở mọi khung để dấu chìm né ra (nen-anh.mjs đọc). Chỉ dò khung mới hơn lần trước.
# TRUYEN=<slug> .may-ve/venv/bin/python tools/ve-anh/xuong/ne_mat.py   → truyen/<slug>/mat.json {"8:23": [[trái, trên, rộng, cao] theo %]}
# Mặt nghiêng, mặt nhắm mắt máy hay sót: thêm tay "ne": [trái, trên, rộng, cao] vào khung đó trong script.json.
import sys,os,glob,json
sys.argv=sys.argv[:1]
from mau_mat import B,mat,cv2
S=os.environ.get('TRUYEN','chay-truoc-bien'); J=B+f'truyen/{S}/mat.json'; D=json.load(open(J)) if os.path.exists(J) else {}; cu=os.path.getmtime(J) if D else 0; n=0
for f in sorted(glob.glob(B+f'truyen/{S}/chapters/ch*/out/*.png')):
    k=f"{int(f.split('/ch')[-1][:2])}:{os.path.basename(f)[:-4]}"
    if k in D and os.path.getmtime(f)<cu: continue
    a=cv2.imread(f); H,W=a.shape[:2]; n+=1
    D[k]=[[round(100*v/s) for v,s in ((max(0,x-w*.12),W),(max(0,y-h*.30),H),(w*1.24,W),(h*1.36,H))] for x,y,w,h in mat(a)]   # nới lên trán, tóc mái và cằm
json.dump(dict(sorted(D.items(),key=lambda i:(int(i[0].split(':')[0]),i[0]))),open(J,'w')); open(J,'a').write('\n'); print(f'dò mặt: {n} khung mới, {sum(map(bool,D.values()))}/{len(D)} khung có mặt')
