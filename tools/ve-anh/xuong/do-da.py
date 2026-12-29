# (chạy bằng .may-ve/venv/bin/python) Đo da mặt từng tranh, báo khung nào da sậm hơn mức muốn có; thêm --sua thì tự làm sáng mặt và cổ.
#   do-da.py ảnh.png …                     → in độ sáng da từng mặt, khung sậm có dấu ✗
#   do-da.py --sua <thư mục ra> ảnh.png …  → ghi bản đã sáng (chỉ những khung ✗) vào thư mục ra, tên giữ nguyên. Bàn tay thì khoanh thêm bằng sang() trong va_anh.py.
#   ảnh.png@x,y,rộng,cao;x,y,rộng,cao  → tự chỉ chỗ có da (mặt, bàn tay) khi máy dò sót; toạ độ ảnh thật
# MUC=84 độ sáng da muốn có (0..100). Cảnh đêm nên để MUC=76. Mặt nghiêng máy hay sót: nhìn lại bằng mắt.
import sys,os
A=sys.argv[1:]; sys.argv=sys.argv[:1]
from mau_mat import mat,cv2
import numpy as np
from va_anh import lab,_tron
MUC=float(os.environ.get('MUC','84')); ra=None
if A and A[0]=='--sua': ra=A[1]; A=A[2:]; os.makedirs(ra,exist_ok=True)
def do(a,o):
    """màu da giữa mặt: (L,a,b) và mặt nạ da quanh mặt"""
    x,y,w,h=o; H,W=a.shape[:2]; L=lab(a); C=np.hypot(L[...,1],L[...,2]); hh=np.degrees(np.arctan2(L[...,2],L[...,1])); da=(C>7)&(C<48)&(hh>18)&(hh<76)&(L[...,0]>34)
    g=np.zeros((H,W),bool); g[int(y+h*.30):int(y+h*.95),int(x+w*.18):int(x+w*.82)]=1; k=da&g
    if k.sum()<60: return None
    n,cn=np.histogram(L[...,0][k],24); i=int(n.argmax()); S=np.median(L[k&(np.abs(L[...,0]-(cn[i]+cn[i+1])/2)<5)],0)   # mảng da lớn nhất của mặt
    v=np.zeros((H,W),bool); v[max(0,int(y-h*.25)):int(y+h*1.55),max(0,int(x-w*.25)):int(x+w*1.25)]=1; gan=v&(C>5)&(np.abs(hh-np.degrees(np.arctan2(S[2],S[1])))<24)&(L[...,0]>max(26,S[0]*.55))&(C<np.hypot(S[1],S[2])*1.75+6)
    return S,gan
for f in A:
    f,_,tay=f.partition('@'); a=cv2.imread(f); M=[(o,do(a,o)) for o in ([tuple(map(int,q.split(','))) for q in tay.split(';')] if tay else mat(a) or mat(cv2.convertScaleAbs(a,alpha=1.15,beta=14)) or mat(cv2.convertScaleAbs(a,alpha=1.35,beta=24)))]; M=[(o,r) for o,r in M if r]; ds=[]; o_=a   # tranh tối thì nâng sáng rồi dò lại
    for o,(S,gan) in M:
        toi=S[0]<MUC-7; ds.append(f"{'✗' if toi else '✓'} L{S[0]:.0f} đậm{np.hypot(S[1],S[2]):.0f}")
        if toi and ra:
            # da đang rất sậm thì chỉ nâng tối đa 26 bậc và giữ sắc ấm, kéo hết cỡ là trắng bệch
            n,lb,st,_=cv2.connectedComponentsWithStats(gan.astype(np.uint8),connectivity=4); x,y,w,h=o; giua=np.zeros_like(gan); giua[int(y+h*.2):int(y+h*1.05),int(x+w*.1):int(x+w*.9)]=1; giu=np.bincount(lb[giua],minlength=n)>=.45*st[:,4]; giu[0]=False; k=giu[lb]
            M_=min(MUC,S[0]+26); D=np.float32([[[M_,min(S[1],9.+(84-M_)*.22),min(S[2],15.+(84-M_)*.3)]]]); goc=cv2.cvtColor(np.float32([[S]]),cv2.COLOR_LAB2BGR)*255; dich=cv2.cvtColor(D,cv2.COLOR_LAB2BGR)*255
            o_=_tron(o_,np.minimum(o_*(dich/np.maximum(goc,1)),np.maximum(dich,o_)),cv2.GaussianBlur(cv2.dilate(k.astype(np.uint8),np.ones((3,3),np.uint8)).astype(np.float32),(0,0),.8))
    print(os.path.basename(f),' · '.join(ds) or '(không dò ra mặt)')
    if ra and any('✗' in d for d in ds): cv2.imwrite(os.path.join(ra,os.path.basename(f)),o_)
