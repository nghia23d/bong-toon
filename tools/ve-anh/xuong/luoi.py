# (chạy bằng .may-ve/venv/bin/python) luoi.py <cột> <glob…> : tờ xem nhanh các bản vẽ, nhãn khung-hạt → .may-ve/xem.jpg
import cv2,numpy as np,glob,sys,os
B=os.path.abspath(__file__).split('/tools/ve-anh/')[0]+'/'; TR=os.environ.get('TRUYEN','chay-truoc-bien')
F=[f for g in sys.argv[2:] for f in sorted(glob.glob(g))]; c=int(sys.argv[1]); L=[]; w=min(400,int(2576/c)); h=w*3//2
for f in F:
    a=cv2.imread(f); i=np.zeros((h,w,3),np.uint8); s=min(w/a.shape[1],h/a.shape[0]); b=cv2.resize(a,None,fx=s,fy=s,interpolation=3); i[:b.shape[0],:b.shape[1]]=b
    cv2.putText(i,os.path.basename(f)[5:-4],(8,34),0,.95,(0,0,0),6); cv2.putText(i,os.path.basename(f)[5:-4],(8,34),0,.95,(0,255,255),2); L.append(i)
while len(L)%c: L.append(np.zeros((h,w,3),np.uint8))
cv2.imwrite(B+'.may-ve/xem.jpg',np.vstack([np.hstack(L[i:i+c]) for i in range(0,len(L),c)])); print(len(F))
