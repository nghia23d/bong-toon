# (chạy bằng .may-ve/venv/bin/python) sang-da.py <vào.png> <ra.png> <mức 0..1> x,y,rx,ry [x,y,rx,ry …]
# Kéo sáng da trong từng vùng bầu dục (điểm ảnh của file gốc): mặt, cổ, bàn tay. Chỉ đụng màu da (cam, nâu), chừa tóc, viền, áo đỏ, nền vàng.
# Dùng khi máy vẽ tô da sậm vì nền hoàng hôn. Mức 0.3 tới 0.5 là đủ, quá thì mặt như dán.
import sys,cv2,numpy as np
im=cv2.imread(sys.argv[1]); muc=float(sys.argv[3]); h,w=im.shape[:2]
hsv=cv2.cvtColor(im,cv2.COLOR_BGR2HSV); m=((hsv[...,0]<17)&(hsv[...,1]>45)&(hsv[...,2]>70)&((hsv[...,0]>=5)|(hsv[...,1]<115))).astype(np.uint8); box=np.zeros_like(m)
for a in sys.argv[4:]:
    x,y,rx,ry=map(int,a.split(',')); cv2.ellipse(box,(x,y),(rx,ry),0,0,360,1,-1)
m=cv2.morphologyEx(m&box,cv2.MORPH_CLOSE,np.ones((5,5),np.uint8)).astype(np.float32); m=cv2.GaussianBlur(m,(5,5),0)[...,None]
lab=cv2.cvtColor(im.astype(np.float32)/255,cv2.COLOR_BGR2LAB); L=lab[...,0]
lab[...,0]=np.where(L>30,100-(100-L)*(1-muc),L); lab[...,1]*=1-0.4*muc; lab[...,2]*=1-0.45*muc
cv2.imwrite(sys.argv[2],(im*(1-m)+cv2.cvtColor(lab,cv2.COLOR_LAB2BGR)*255*m).clip(0,255).astype(np.uint8))
