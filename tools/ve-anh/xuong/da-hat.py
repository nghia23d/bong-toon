# (chạy bằng .may-ve/venv/bin/python) như da-toi.py nhưng tự bám nét viền: chỉ cần chỉ vài điểm nằm trên da.
# da-hat.py vào.png ra.png "x,y x,y …" [mũ=.5] [sắc=9] [bão hoà=.8] [độ sáng coi là nét viền=62] ["vùng cấm x,y x,y …/…"]
import cv2,numpy as np,sys
a=cv2.imread(sys.argv[1]); H,W=a.shape[:2]; h=cv2.cvtColor(a,cv2.COLOR_BGR2HSV).astype(float)
d=sys.argv[4:]+['.5','9','.8','62',''][len(sys.argv)-4:]; g,s,b,t=[float(x) for x in d[:4]]
hh=h[...,0]; da=(((hh<22)|(hh>152))&(h[...,1]>35)&(h[...,1]<180)&(h[...,2]>t)).astype(np.uint8)
for p in filter(None,d[4].split('/')): cv2.fillPoly(da,[np.int32([[float(x) for x in q.split(',')] for q in p.split()])],0)
n,nh=cv2.connectedComponents(da,connectivity=4); m=np.zeros((H,W),np.uint8)
for q in sys.argv[3].split():
    x,y=[int(float(i)) for i in q.split(',')]; k=nh[y,x]; print(q,'không trúng da' if not k else int((nh==k).sum()))
    if k: m[nh==k]=255
m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((3,3))); m=cv2.GaussianBlur(cv2.dilate(m,np.ones((2,2))),(3,3),0)[...,None]/255.
n=h.copy(); k=((hh-s+90)%180)-90; n[...,0]=(s+k*.25)%180; n[...,2]=255*(h[...,2]/255)**g; n[...,1]*=b
n=cv2.cvtColor(np.clip(n,0,255).astype(np.uint8),cv2.COLOR_HSV2BGR); cv2.imwrite(sys.argv[2],np.clip(a*(1-m)+n*m,0,255).astype(np.uint8))
