# Nâng sáng mặt người cho tranh Anima: máy hay đặt nắng phía sau nên da nằm trong bóng, hơi xám. Chỉ kéo vùng sáng vừa lên, giữ đen của viền và trắng của nắng.
# .may-ve/venv/bin/python tools/ve-anh/sang.py <vào.png> <ra.png> [mức]: 1.2 cho cảnh ngày (mặc định), khoảng 0.7 cho cảnh đêm. Chạy một lần mỗi tấm, chạy lại là sáng thêm.
import sys,cv2,numpy as np
a=cv2.imread(sys.argv[1]); m=float(sys.argv[3]) if len(sys.argv)>3 else 1.2
L=cv2.cvtColor(a.astype(np.float32)/255,cv2.COLOR_BGR2LAB); l=L[...,0]
x=np.array([0,12,30,50,65,78,90,100],float); y=x+m*np.array([0,.5,4,10,13,11,5,0]); L[...,0]=np.interp(l,x,y).astype(np.float32)
L[...,1:]*=1+0.06*m
cv2.imwrite(sys.argv[2],np.clip(cv2.cvtColor(L,cv2.COLOR_LAB2BGR)*255,0,255).round().astype(np.uint8))
