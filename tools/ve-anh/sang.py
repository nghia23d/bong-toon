# Nâng sáng mặt người cho tranh Anima: máy hay đặt nắng phía sau nên da nằm trong bóng, hơi xám. Kéo vùng sáng vừa lên, giữ trắng của nắng, làm mềm nét đen.
# .may-ve/venv/bin/python tools/ve-anh/sang.py <vào.png> <ra.png> [mức]: 1.2 cho cảnh ngày (mặc định), khoảng 0.7 cho cảnh đêm. Chạy một lần mỗi tấm, chạy lại là sáng thêm.
import sys,cv2,numpy as np
a=cv2.imread(sys.argv[1]); m=float(sys.argv[3]) if len(sys.argv)>3 else 1.2
for c in (36,28): a=cv2.bilateralFilter(a,9,c,5)  # bớt vân nhỏ trên đá, gỗ, vải; nét viền đậm vẫn sắc (chủ web dặn giảm texture, 24/12/2026)
L=cv2.cvtColor(a.astype(np.float32)/255,cv2.COLOR_BGR2LAB); l=L[...,0]
x=np.array([0,12,30,50,65,78,90,100],float); y=x+m*np.array([0,.5,4,10,13,11,5,0]); L[...,0]=np.interp(l,x,y).astype(np.float32)
L[...,1:]*=1+0.06*m
o=np.clip(cv2.cvtColor(L,cv2.COLOR_LAB2BGR),0,1)
# Quầng sáng nhẹ rồi đổi nét đen thành nâu tím: tranh mềm như anime Nhật, bớt vẻ mực đen kiểu truyện Mỹ.
o=1-(1-o)*(1-cv2.GaussianBlur(o,(0,0),a.shape[1]/46)*0.35)
k=0.45*np.clip(1-o.max(2,keepdims=True)/0.28,0,1); o=o*(1-k)+np.array([.27,.17,.21],np.float32)*k
cv2.imwrite(sys.argv[2],np.clip(o*255,0,255).round().astype(np.uint8))
