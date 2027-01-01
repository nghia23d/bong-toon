# (chạy bằng .may-ve/venv/bin/python) hoi_tuong.py <vào.png> <ra.png> [giữ màu 0..1, mặc định .4]
# Khung hồi tưởng: kéo cả bức về màu giấy cũ, viền mờ vào màu kem. Tóc đen vẫn đen, mắt vàng mắt xanh vẫn giữ màu, để người đọc nhận ra đúng nhân vật.
import sys,cv2,numpy as np
def hoi_tuong(a,giu=.4,vien=46):
    q=cv2.cvtColor(a.astype(np.float32)/255,cv2.COLOR_BGR2LAB); L,A,B=cv2.split(q); C=np.hypot(A,B)
    den=np.clip((34-L)/16,0,1)*np.clip((11-C)/4,0,1); mat=cv2.GaussianBlur(np.clip((C-44)/14,0,1),(0,0),1.2)          # mảng đen không ngả màu (tóc nâu thì để nâu); chỗ màu gắt như con ngươi
    g=giu+(1-giu)*mat; am=(1-den)*np.clip(1-(L-88)/22,.45,1)
    A2=A*g+2.2*am*(1-mat); B2=B*g+11*am*(1-mat); L2=np.minimum(L*.965+1,95)
    r=cv2.cvtColor(cv2.merge([L2,A2*(1-.6*den*(1-mat)),B2*(1-.6*den*(1-mat))]),cv2.COLOR_LAB2BGR)*255
    h,w=L.shape; y,x=np.mgrid[:h,:w]; d=np.minimum(np.minimum(x,w-1-x),np.minimum(y,h-1-y)).astype(np.float32)
    m=np.clip(1-d/vien,0,1)[...,None]**1.6; return np.clip(r*(1-m)+np.float32([214,229,238])*m,0,255).round().astype(np.uint8)
if __name__=='__main__': cv2.imwrite(sys.argv[2],hoi_tuong(cv2.imread(sys.argv[1]),float(sys.argv[3]) if len(sys.argv)>3 else .4))
