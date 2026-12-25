# Chỉnh sáng tranh Anima: mặt trong bóng thì nâng nhẹ, ảnh đã sáng thì gần như để nguyên, trắng và màu gắt thì dịu xuống.
# .may-ve/venv/bin/python tools/ve-anh/sang.py <vào.png> <ra.png> [mức]: 1 cho cảnh ngày (mặc định), 0.7 cho cảnh đêm. Chạy một lần mỗi tấm.
# Bản cũ (tới 25/12/2026) nâng đều mọi ảnh và phủ quầng sáng 0.35: cảnh ngày trắng loá, chủ web chê chói. Đừng quay lại kiểu đó.
import sys,cv2,numpy as np
X=np.array([0,12,30,50,65,78,90,100],float)
def sang(a,m=1.,loc=True):
    if loc:
        for c in (36,28): a=cv2.bilateralFilter(a,9,c,5)  # bớt vân nhỏ trên đá, gỗ, vải; nét viền đậm vẫn sắc
    L=cv2.cvtColor(a.astype(np.float32)/255,cv2.COLOR_BGR2LAB); l=L[...,0]; tb=float(l[l>8].mean() if (l>8).any() else 0)
    tran=float(np.interp(tb,[40,62],[96,91])); m=m*float(np.clip((58-tb)/26,.2,1))  # ảnh càng sáng thì trần trắng càng thấp, nâng càng ít
    y=X+m*np.array([0,.5,4,10,12,9,2,0]); y=np.where(y>84,84+(y-84)*(tran-84)/16,y); L[...,0]=np.interp(l,X,y).astype(np.float32)
    C=np.hypot(L[...,1],L[...,2])+1e-3; L[...,1:]*=(np.where(C>34,34+(C-34)*.55,C)*.95/C)[...,None]  # màu gắt (vàng áo mưa, đỏ đèn lồng) kéo về dịu
    o=np.clip(cv2.cvtColor(L,cv2.COLOR_LAB2BGR),0,1)
    o=1-(1-o)*(1-cv2.GaussianBlur(o,(0,0),a.shape[1]/46)*.12*min(1,m+.1))  # quầng sáng rất nhẹ quanh đèn
    k=0.45*np.clip(1-o.max(2,keepdims=True)/0.28,0,1); o=o*(1-k)+np.array([.27,.17,.21],np.float32)*k  # nét đen thành nâu tím cho mềm
    return np.clip(o*255,0,255).round().astype(np.uint8)
if __name__=='__main__': cv2.imwrite(sys.argv[2],sang(cv2.imread(sys.argv[1]),float(sys.argv[3]) if len(sys.argv)>3 else 1.))
