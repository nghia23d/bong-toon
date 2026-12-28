# Đổi áo xám, xanh nhạt lệch màu về màu chuẩn (mặc định: kem mơ), giữ nguyên nét mực và nếp gấp.
# python doi-ao.py in.png out.png "x,y x,y …; đa giác 2" [a=133] [b=141] [sáng=1.0] [ngưỡng chroma=11]      toạ độ tính theo bề ngang ảnh
# Chỉ đụng điểm ít màu nằm trong đa giác: da, tóc, dây bùa có màu đậm nên tự chừa ra. Khoanh sát mép vai để không ăn sang tuyết.
import sys,cv2,numpy as np
i,o,p=sys.argv[1:4]; A,B,G,C=[float(x) for x in (sys.argv[4:]+['133','141','1','11'][len(sys.argv)-4:])]
a=cv2.imread(i); H,W=a.shape[:2]; l=cv2.cvtColor(a.astype(np.float32)/255,cv2.COLOR_BGR2LAB)   # L 0..100, a b quanh 0
m=np.zeros((H,W),np.uint8)
for q in p.split(';'): cv2.fillPoly(m,[np.int32([[float(v)*W for v in t.split(',')] for t in q.split()])],255)
m=cv2.GaussianBlur(m,(0,0),1.5)/255.
c=cv2.GaussianBlur(np.hypot(l[...,1],l[...,2]),(0,0),1.2); lanh=(cv2.GaussianBlur(l[...,2],(0,0),1.2)<3)
f=m*np.where(lanh,np.clip((C+6-c)/4,0,1),np.clip((C-c)/4,0,1)); f=cv2.GaussianBlur(f.astype(np.float32),(0,0),.8)
L=l[...,0]; n=np.interp(L,[0,28,45,62,75,90,100],[0,28,58,80,89,95,99]).astype(np.float32)*G; k=np.clip((n-20)/50,0,1)
l[...,0]=L*(1-f)+n*f; l[...,1]=l[...,1]*(1-f)+(A-128)*k*f; l[...,2]=l[...,2]*(1-f)+(B-128)*k*f
cv2.imwrite(o,np.uint8(np.clip(cv2.cvtColor(l,cv2.COLOR_LAB2BGR)*255,0,255)))
