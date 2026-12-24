# (chạy bằng .may-ve/venv/bin/python) noi.py <vào.png> <ra.png> [tren=N] [duoi=N] [cat=Y] [catdau=Y]: nối thêm khoảng tối phía trên, phía dưới để có chỗ cho bong bóng.
# Mép tranh mờ dần về đúng màu nền giữa các khung của trang đọc, nên nhìn như tranh tan vào nền. cat: chỉ lấy tới hàng Y trước khi nối; catdau: bỏ các hàng trên Y.
import cv2,numpy as np,sys
NEN=np.array([22,16,11],np.float32)
def noi(a,tren=0,duoi=0,cat=0,catdau=0,mo=150):
    a=a[catdau:cat or None].astype(np.float32); H,W=a.shape[:2]
    for ben,n in (('t',tren),('d',duoi)):
        if not n: continue
        m=min(mo,H//4); k=(np.arange(m)+.5)/m; k=(k*k*(3-2*k))[:,None,None]  # 0 ở mép ngoài, 1 ở trong
        if ben=='t': a[:m]=a[:m]*k+NEN*(1-k); a=np.vstack([np.tile(NEN,(n,W,1)),a])
        else: a[-m:]=a[-m:]*k[::-1]+NEN*(1-k[::-1]); a=np.vstack([a,np.tile(NEN,(n,W,1))])
        H=a.shape[0]
    return a.clip(0,255).astype(np.uint8)
if __name__=='__main__':
    k=dict((x.split('=')[0],int(x.split('=')[1])) for x in sys.argv[3:]); cv2.imwrite(sys.argv[2],noi(cv2.imread(sys.argv[1]),**k))
