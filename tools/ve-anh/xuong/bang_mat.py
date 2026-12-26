#!/usr/bin/env python3
# Bảng mọi khuôn mặt lớn, để soi thứ nhỏ trên mặt: bông tai, sẹo, băng dán, tàn nhang, màu mắt.
# TRUYEN=<slug> .may-ve/venv/bin/python tools/ve-anh/xuong/bang_mat.py [chương từ-đến] [mặt rộng tối thiểu, px]
# ra tools/ve-anh/out/mat/<slug>/1.jpg, 2.jpg…  nhãn = chương:khung
import sys,os,glob,json
sys.argv,ts=sys.argv[:1],sys.argv[1:]
from mau_mat import B,mat,cv2,np
S=os.environ.get('TRUYEN','chay-truoc-bien'); O=B+f'truyen/{S}/chapters/'; D=B+f'tools/ve-anh/out/mat/{S}/'; os.makedirs(D,exist_ok=True)
a,b=(list(map(int,ts[0].split('-')))*2)[:2] if ts else (1,99); R=int(ts[1]) if len(ts)>1 else 130; K,C,H=230,11,5; Z=[]
for f in sorted(glob.glob(O+'ch*/out/*.png')):
    n=int(f.split('/ch')[-1][:2]); k=f.split('/')[-1][:-4]
    if not a<=n<=b or not os.path.exists(B+f'public/truyen/{S}/{n:02d}/{k}.webp'): continue
    im=cv2.imread(f); h0,w0=im.shape[:2]
    for x,y,w,h in mat(im):
        if w<R: continue
        m=int(w*.4); c=im[max(0,y-m):min(h0,y+h+m),max(0,x-m):min(w0,x+w+m)]; q=K/max(c.shape[:2]); c=cv2.resize(c,None,fx=q,fy=q,interpolation=cv2.INTER_AREA)
        z=np.zeros((K,K,3),np.uint8); z[:c.shape[0],:c.shape[1]]=c; cv2.rectangle(z,(0,K-17),(62,K),(0,0,0),-1); cv2.putText(z,f'{n}:{k}',(3,K-4),0,.45,(0,255,255),1,cv2.LINE_AA); Z.append(z)
for i in range(0,len(Z),C*H):
    T=Z[i:i+C*H]; T+=[np.zeros((K,K,3),np.uint8)]*(-len(T)%C); f=D+f'{i//(C*H)+1}.jpg'; cv2.imwrite(f,np.vstack([np.hstack(T[j:j+C]) for j in range(0,len(T),C)]),[1,88]); print(f)
