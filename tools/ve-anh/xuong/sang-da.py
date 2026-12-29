# (chạy bằng .may-ve/venv/bin/python) sang-da.py <vào.png> <ra.png> <mức 0..1> x,y,rx,ry [x,y,rx,ry …]
# Kéo sáng da: mặt, cổ, bàn tay. Bầu dục chỉ để chỉ chỗ; máy lấy trọn từng mảng màu da khép kín trong nét viền mà phần lớn nằm trong bầu dục,
# nên nền trời, dù, đất cùng màu da không bị loang vệt tròn. Chừa tóc, viền, áo đỏ, nền vàng. Vẽ bầu dục rộng hơn mặt một chút.
# Dùng khi máy vẽ tô da sậm vì nền hoàng hôn. Mức 0.2 tới 0.4 là đủ, quá thì mặt như dán.
# Mặt cận nửa nắng nửa bóng mà bị sáng lốm đốm: thay bầu dục bằng đa giác khoanh đúng mặt, "p:x,y;x,y;x,y…" (mọi điểm ấm màu trong đó đều sáng lên, tóc râu xám tự được chừa).
import sys,cv2,numpy as np
im=cv2.imread(sys.argv[1]); muc=float(sys.argv[3]); h,w=im.shape[:2]
hsv=cv2.cvtColor(im,cv2.COLOR_BGR2HSV); m=((hsv[...,0]<17)&(hsv[...,1]>45)&(hsv[...,2]>70)&((hsv[...,0]>=5)|(hsv[...,1]<115))).astype(np.uint8); mau=cv2.cvtColor(im.astype(np.float32)/255,cv2.COLOR_BGR2LAB); ra=np.zeros_like(m); dg=np.zeros((h,w),np.float32)
for a in sys.argv[4:]:
    if a.startswith('p:'):
        q=np.zeros_like(m); cv2.fillPoly(q,[np.array([[int(v) for v in d.split(',')] for d in a[2:].split(';')])],1); c=np.hypot(mau[...,1],mau[...,2])*np.clip(mau[...,1]/4,0,1); dg=np.maximum(dg,q*np.clip((c-7)/8,0,1)); continue
    x,y,rx,ry=map(int,a.split(',')); box,loi=np.zeros_like(m),np.zeros_like(m); cv2.ellipse(box,(x,y),(rx,ry),0,0,360,1,-1); cv2.ellipse(loi,(x,y),(rx//2,ry//2),0,0,360,1,-1)
    A,B=np.median(mau[(loi&m)>0][:,1:],0); gan=(m>0)&(abs(mau[...,1]-A)<9)&(abs(mau[...,2]-B)<11)   # đúng màu da của chỗ được chỉ, không lấy áo nâu đỏ
    n,lab,st,_=cv2.connectedComponentsWithStats(cv2.erode(gan.astype(np.uint8),np.ones((3,3),np.uint8)),connectivity=4)
    giu=np.bincount(lab[box>0],minlength=n)>=.72*st[:,4]; giu[0]=False
    ra|=cv2.dilate(giu[lab].astype(np.uint8),np.ones((3,3),np.uint8))&m
m=ra
m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((5,5),np.uint8)).astype(np.float32); m=cv2.GaussianBlur(np.maximum(m,dg),(3,3),0)[...,None]
print(f'{m.mean()*100:.1f}% ảnh')
lab=cv2.cvtColor(im.astype(np.float32)/255,cv2.COLOR_BGR2LAB); L=lab[...,0]
lab[...,0]=L+(100-L)*muc*np.clip((L-8)/34,0,1); lab[...,1]*=1-0.4*muc; lab[...,2]*=1-0.45*muc
cv2.imwrite(sys.argv[2],(im*(1-m)+cv2.cvtColor(lab,cv2.COLOR_LAB2BGR)*255*m).clip(0,255).astype(np.uint8))
