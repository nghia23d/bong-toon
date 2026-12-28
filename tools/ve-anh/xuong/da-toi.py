# (chạy bằng .may-ve/venv/bin/python) da trong bóng tối, ngả tím → da sáng: da-toi.py vào.png ra.png "x,y x,y …/x,y …" [mũ=.4, càng nhỏ càng sáng] [sắc=8] [bão hoà=.95] [độ sáng nhỏ nhất tính là da=64]
# Toạ độ theo ảnh gốc. Khoanh SÁT da: vùng rộng làm loang áo đỏ, tường gạch, chén gỗ.
import cv2,numpy as np,sys
a=cv2.imread(sys.argv[1]); H,W=a.shape[:2]; h=cv2.cvtColor(a,cv2.COLOR_BGR2HSV).astype(float); v=np.zeros((H,W),np.uint8)
for p in sys.argv[3].split('/'): cv2.fillPoly(v,[np.int32([[float(t) for t in q.split(',')] for q in p.split()])],1)
g,s,b,t=[float(x) for x in sys.argv[4:]+['.4','8','.95','64'][len(sys.argv)-4:]]
hh=h[...,0]; m=((hh<22)|(hh>152))&(h[...,1]>35)&(h[...,1]<175)&(h[...,2]>t)&(v>0)
m=cv2.GaussianBlur(cv2.morphologyEx(m.astype(np.uint8)*255,cv2.MORPH_CLOSE,np.ones((3,3))),(3,3),0)[...,None]/255.
n=h.copy(); k=((hh-s+90)%180)-90; n[...,0]=(s+k*.25)%180; n[...,2]=255*(h[...,2]/255)**g; n[...,1]*=b
n=cv2.cvtColor(np.clip(n,0,255).astype(np.uint8),cv2.COLOR_HSV2BGR); cv2.imwrite(sys.argv[2],np.clip(a*(1-m)+n*m,0,255).astype(np.uint8))
