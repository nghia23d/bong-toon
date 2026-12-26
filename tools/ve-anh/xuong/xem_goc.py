# xem_goc.py ra.jpg cao  tep:x0,y0,x1,y1 …  : cắt chỗ cần sửa, phóng to, kẻ thước mỗi 50 điểm ảnh gốc
import cv2,sys,numpy as np
I=[]; H=int(sys.argv[2])
for s in sys.argv[3:]:
    f,b=s.rsplit(':',1); x0,y0,x1,y1=map(int,b.split(',')); a=cv2.imread(f)[y0:y1,x0:x1]; k=H/a.shape[0]; a=cv2.resize(a,None,fx=k,fy=k,interpolation=cv2.INTER_CUBIC)
    for x in range((x0//50+1)*50,x1,50): X=int((x-x0)*k); cv2.line(a,(X,0),(X,10),(0,255,255),1); cv2.putText(a,str(x),(X+2,12),0,.42,(0,255,255),1)
    for y in range((y0//50+1)*50,y1,50): Y=int((y-y0)*k); cv2.line(a,(0,Y),(10,Y),(0,255,255),1); cv2.putText(a,str(y),(2,Y-2),0,.42,(0,255,255),1)
    I+= [a,np.full((H,8,3),(255,0,255),np.uint8)]
cv2.imwrite(sys.argv[1],np.hstack(I))
