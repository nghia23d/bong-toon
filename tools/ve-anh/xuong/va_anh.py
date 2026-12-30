# Bộ hàm sửa tranh bằng tính toán, rút từ Kẻ Mượn Bóng chương 5 (29/12/2026). Ảnh BGR của cv2, toạ độ theo điểm ảnh thật.
# Dùng: .may-ve/venv/bin/python -c "import sys; sys.path.insert(0,'tools/ve-anh/xuong'); from va_anh import *; …"
# Thứ tự hay dùng cho một khung: sang() da mặt, tay → mat2() mắt → trang() răng → ruoi() → xoabong() nếu nhân vật không được có bóng → bang() → lưu.
# Đo toạ độ bằng xem_goc.py, luoi.py. Lấy màu gốc bằng mau(a,x,y). Khoanh đa giác rộng cũng được: ngưỡng độ đậm màu tự chừa tóc và nét đen.
import cv2,numpy as np
from net import To,tron,tron_kin
lab=lambda a:cv2.cvtColor(a.astype(np.float32)/255,cv2.COLOR_BGR2LAB)
bgr=lambda L:cv2.cvtColor(L.astype(np.float32),cv2.COLOR_LAB2BGR)*255
mau=lambda a,x,y,r=3:np.median(a[y-r:y+r+1,x-r:x+r+1].reshape(-1,3),0).astype(np.float32)
def vung(hw,ps):
    m=np.zeros(hw,np.uint8)
    for p in ps: cv2.fillPoly(m,[np.int32(p)],1)
    return m
_tron=lambda a,b,w:(a*(1-w[...,None])+b*w[...,None]).clip(0,255).astype(np.uint8)
def _sac(a): L=lab(a); return L,np.hypot(L[...,1],L[...,2]),np.degrees(np.arctan2(L[...,2],L[...,1]))
def sang(a,ps,chua,F,ti,S0,c0=14,c1=19,mem=.8,l0=0):
    """Da nằm trong bóng → sáng: nhân màu S0 (màu da đang có) lên F*ti. ps: đa giác da; chua: đa giác mắt, miệng. F: màu da sáng muốn có; ti .95 cho mặt, .78 cho cổ dưới cằm; l0: bỏ qua chỗ tối hơn mức này (32 khi áo đỏ sẫm nằm sát da)."""
    z=vung(a.shape[:2],ps)
    for p in chua: cv2.fillPoly(z,[np.int32(p)],0)
    L,C,H=_sac(a); F=np.array(F,np.float32); k=np.clip((C-c0)/(c1-c0),0,1)*np.clip((H-15)/6,0,1)*(np.clip((L[...,0]-l0)/6,0,1) if l0 else 1)
    return _tron(a,np.minimum(a*(F*ti/np.array(S0,np.float32)),np.maximum(F,a)),cv2.GaussianBlur(z*k.astype(np.float32),(0,0),mem))
def da_deu(a,ps,chua=(),muc=80,nang=26):
    """Như sang() mà khỏi đo màu: tự lấy màu da chính trong đa giác ps, nâng lên mức `muc` (0..100) nhưng không quá `nang` bậc, giữ sắc ấm. Dùng cho bàn tay, mặt máy không dò ra; cả chương thì chạy do-da.py."""
    z=vung(a.shape[:2],ps)
    for p in chua: cv2.fillPoly(z,[np.int32(p)],0)
    L,C,H=_sac(a); k=(z>0)&(C>7)&(H>15)&(H<78)&(L[...,0]>24); n,c=np.histogram(L[...,0][k],24); i=int(n.argmax()); S=np.median(L[k&(np.abs(L[...,0]-(c[i]+c[i+1])/2)<5)],0); M=max(S[0],min(muc,S[0]+nang)); D=np.float32([[[M,min(S[1],9+(84-M)*.22),min(S[2],15+(84-M)*.3)]]]); F,G=bgr(D)[0,0],np.maximum(bgr(np.float32([[S]]))[0,0],1)
    w=z*np.clip((C-6)/4,0,1)*np.clip((H-12)/6,0,1)*np.clip((L[...,0]-max(12,S[0]*.4))/6,0,1); return _tron(a,np.minimum(a*(F/G),np.maximum(F,a)),cv2.GaussianBlur(w.astype(np.float32),(0,0),.8))
def trang(a,ps,g,lo=34,c=16,tran=242):
    """Răng, lòng trắng mắt: màu xám nhạt (độ đậm dưới c, sáng trên lo) nhân g cho trắng lên."""
    L,C,_=_sac(a); k=vung(a.shape[:2],ps)*np.clip((L[...,0]-lo)/8,0,1)*np.clip((c-C)/4,0,1)
    return _tron(a,np.minimum(a*np.array(g,np.float32),tran),cv2.GaussianBlur(k.astype(np.float32),(0,0),.6))
def mat2(a,p,ng,sang_=(205,214,228),goc=(75,82,103),ir=(1.1,1.45,1.65)):
    """Một con mắt nằm trong bóng. p: viền trong; ng=(x,y,rx,ry): tròng, đo sát viền tròng kẻo ra quầng; goc: màu lòng trắng đang có; ir: nhân màu tròng."""
    f=a.astype(np.float32); m=vung(a.shape[:2],[p]).astype(np.float32); n=np.zeros_like(m); cv2.ellipse(n,(int(ng[0]),int(ng[1])),(int(ng[2]),int(ng[3])),0,0,360,1.,-1)
    w=cv2.GaussianBlur(m*(1-n),(0,0),.6)[...,None]; f=f*(1-w)+np.minimum(f*(np.array(sang_,np.float32)/np.array(goc,np.float32)),238)*w
    w=cv2.GaussianBlur(m*n,(0,0),.6)[...,None]; return (f*(1-w)+np.minimum(f*np.array(ir,np.float32),250)*w).clip(0,255).astype(np.uint8)
def mat_mau(a,x,y,rx,ry,Lt=56.,ab=(24.,50.)):
    """Tròng mắt về đúng một màu ở mọi khung (mặc định: hổ phách của Mun), chừa con ngươi và chấm sáng. Lt: độ sáng muốn có; ab: sắc màu (a*, b* của LAB)."""
    m=np.zeros(a.shape[:2],np.float32); cv2.ellipse(m,(x,y),(rx,ry),0,0,360,1.,-1); L,C,_=_sac(a); l=L[...,0]; k=m*np.clip((l-13)/7,0,1)*np.clip((84-l)/6,0,1)*np.clip((C-7)/6,0,1); s=k>.6
    if s.sum()<12: print('mat_mau: ít điểm màu ở',x,y); return a
    r=float(np.clip(Lt/np.median(l[s]),.8,1.7)); N=L.copy(); N[...,0]=np.clip(l*r,0,82); g=np.clip(N[...,0]/Lt,.35,1.15); N[...,1]=ab[0]*g*.6+L[...,1]*.4*r**.5; N[...,2]=ab[1]*g*.75+L[...,2]*.25*r**.5; return _tron(a,bgr(N),cv2.GaussianBlur(k.astype(np.float32),(0,0),.6))
def doi_mat(a,ps,ab,Lf=1.,sat=1.):
    """Tròng mắt sang sắc khác mà giữ sáng tối (mắt Rưỡi bị lộn bên vàng, bên xanh). ps: [(x,y,rx,ry,góc)…] đo sát viền tròng; ab: hướng màu LAB, xanh (-6,-30), vàng (8,60), lục (-26,16); sat: nhân độ đậm."""
    L,C,_=_sac(a); z=np.zeros(a.shape[:2],np.float32)
    for x,y,rx,ry,g in ps: m=np.zeros_like(z); cv2.ellipse(m,(int(x*8),int(y*8)),(int(rx*8),int(ry*8)),g,0,360,1.,-1,cv2.LINE_AA,3); z=np.maximum(z,m)
    d=np.array(ab,np.float32)/np.hypot(*ab); N=L.copy(); N[...,0]=L[...,0]*Lf; N[...,1]=C*sat*d[0]; N[...,2]=C*sat*d[1]; return _tron(a,bgr(N),cv2.GaussianBlur((z*np.clip((C-9)/6,0,1)).astype(np.float32),(0,0),.5))
def tach_nen(a,mam,tol=5,them=()):
    """Tách hình vẽ trên nền trắng (lời tả có `simple white background`): loang màu nền từ các điểm `mam`, thêm `them` cho chỗ nền bị vây kín. Trả ảnh có kênh trong suốt, dán lên cảnh khác bằng dat_vat hoặc tự ghép."""
    H,W=a.shape[:2]; mk=np.zeros((H+2,W+2),np.uint8); b=a.copy()
    for x,y in list(mam)+list(them): cv2.floodFill(b,mk,(int(x),int(y)),0,(tol,)*3,(tol,)*3,4|cv2.FLOODFILL_MASK_ONLY|(255<<8))
    n=cv2.dilate((mk[1:-1,1:-1]>0).astype(np.uint8),np.ones((3,3),np.uint8)); al=1-cv2.GaussianBlur(n.astype(np.float32),(0,0),.7); return np.dstack([a.astype(np.float32),al*255]).clip(0,255).astype(np.uint8)
def noi_tren(a,n):
    """Nới thêm n điểm trời trơn phía trên để bong bóng thoại khỏi che đầu nhân vật. Mép trên phải là trời hay tuyết trống; có chỗ sẫm thì lấy màu nền chung thay vào."""
    W=a.shape[1]; h=a[:3].astype(np.float32).mean(0); sg=h.min(1)>232; h=np.where(sg[:,None],h,np.median(h[sg],0) if sg.sum()>40 else h); h=cv2.GaussianBlur(h[None],(0,0),sigmaX=26,sigmaY=.1); a=a.copy(); u=np.linspace(0,1,10)[:,None,None]; a[:10]=(np.repeat(h,10,0)*(1-u)+a[:10]*u).astype(np.uint8); return np.vstack([np.repeat(h,n,0).clip(0,255).astype(np.uint8),a])
def cat_vat(a,vien,ra):
    """Cắt một đồ vật đẹp thành vật mẫu nền trong suốt (ra: .png) để đặt vào mọi khung, khỏi mỗi khung một kiểu. vien: đa giác khoanh sát viền ngoài."""
    H,W=a.shape[:2]; p=vung((H,W),[vien]); o=lambda n:np.ones((n,n),np.uint8); g=np.full((H,W),cv2.GC_BGD,np.uint8); g[cv2.dilate(p,o(13))>0]=cv2.GC_PR_BGD; g[p>0]=cv2.GC_PR_FGD; g[cv2.erode(p,o(17))>0]=cv2.GC_FGD
    cv2.grabCut(a,g,None,np.zeros((1,65)),np.zeros((1,65)),6,cv2.GC_INIT_WITH_MASK); m=((g==1)|(g==3)).astype(np.uint8); _,lb,st,_=cv2.connectedComponentsWithStats(m); m=cv2.morphologyEx((lb==1+int(np.argmax(st[1:,4]))).astype(np.uint8),cv2.MORPH_CLOSE,o(5))
    y,x=np.where(m); s=np.s_[max(0,y.min()-3):y.max()+4,max(0,x.min()-3):x.max()+4]; cv2.imwrite(ra,np.dstack([a[s],(cv2.GaussianBlur(m.astype(np.float32),(0,0),.8)[s]*255).astype(np.uint8)]))
def dat_vat(a,vat,x,y,cao,mau_=(1,1,1),che=None):
    """Đặt vật mẫu (đường dẫn .png) vào khung: (x,y) là giữa đáy, cao theo điểm ảnh; mau_: nhân màu cho hợp ánh sáng; che: mặt nạ 0..1 của tay, người đứng trước vật (làm bằng hinh())."""
    v=cv2.imread(vat,cv2.IMREAD_UNCHANGED); k=cao/v.shape[0]; w=int(v.shape[1]*k); v=cv2.resize(v,(w,int(cao)),interpolation=cv2.INTER_AREA if k<1 else cv2.INTER_LANCZOS4); h=v.shape[0]; H,W=a.shape[:2]; x0,y0=int(x-w/2),int(y-h); l,t_,r,b=max(0,-x0),max(0,-y0),min(w,W-x0),min(h,H-y0); s=np.s_[y0+t_:y0+b,x0+l:x0+r]
    m=v[t_:b,l:r,3].astype(np.float32)/255*(1 if che is None else 1-che[s]); o=a.copy(); o[s]=_tron(a[s],np.minimum(v[t_:b,l:r,:3]*np.array(mau_,np.float32),255),m); return o
def hinh(hw,p,Z=4):
    """Mặt nạ 0..1 viền mịn từ đa giác p. Ghép nền mới: a*(1-m)+nền*m, rồi kẻ lại nét viền người bằng t.net cho kín mép."""
    m=np.zeros((hw[0]*Z,hw[1]*Z),np.uint8); cv2.fillPoly(m,[np.int32(np.array(p,float)*Z*8)],255,cv2.LINE_AA,3); return cv2.resize(m,(hw[1],hw[0]),interpolation=cv2.INTER_AREA).astype(np.float32)/255
def ruoi(a,x,y,r=2.6,c=(26,22,30)):
    Z=8; b=cv2.resize(a[y-10:y+11,x-10:x+11],None,fx=Z,fy=Z,interpolation=cv2.INTER_CUBIC); cv2.circle(b,(int(10.5*Z),)*2,int(r*Z),c,-1,cv2.LINE_AA); a[y-10:y+11,x-10:x+11]=cv2.resize(b,(21,21),interpolation=cv2.INTER_AREA); return a
def dien(a,m,k=8,lap=1500):
    """Đoán màu nền ở chỗ m>0 từ mọi phía chung quanh (êm như nền thật): giải ở cỡ 1/k rồi phóng lên."""
    h,w=m.shape; s=cv2.resize(a.astype(np.float32),(w//k,h//k),interpolation=cv2.INTER_AREA); ms=cv2.resize(cv2.dilate(m.astype(np.uint8),np.ones((2*k+1,2*k+1),np.uint8)),(w//k,h//k),interpolation=cv2.INTER_NEAREST)>0
    f=s.copy(); f[ms]=np.median(s[~ms].reshape(-1,3),0)
    for _ in range(lap): f[ms]=cv2.blur(f,(3,3))[ms]
    return cv2.resize(f,(w,h),interpolation=cv2.INTER_CUBIC)
def _nen_sang(a,z,nguong,r):   # nền sáng + đường gạch còn thấy trong bóng, cho cả tấm
    sm=a.astype(int).sum(2); chua=cv2.morphologyEx((sm<nguong+60).astype(np.uint8),cv2.MORPH_OPEN,np.ones((3,3),np.uint8)); N=dien(a,cv2.dilate(chua,np.ones((21,21),np.uint8))); toi=(sm<nguong)&(z>0)   # mọi chỗ tối đều là chưa biết, kẻo bóng lem vào nền
    t=toi.astype(np.float32); tb=cv2.GaussianBlur(a.astype(np.float32)*t[...,None],(0,0),r/3)/np.maximum(cv2.GaussianBlur(t,(0,0),r/3),1e-3)[...,None]; ti=(a/np.maximum(tb,1)).mean(2); ti=np.where((ti<=.8)&(cv2.erode(toi.astype(np.uint8),np.ones((9,9),np.uint8))>0),np.clip(ti*.9,.3,1),1.)   # sát mép bóng cũ thì nền trơn, kẻo còn vệt đứt đoạn
    hat=cv2.GaussianBlur(np.random.RandomState(3).randn(*z.shape).astype(np.float32),(0,0),1.1); return N*(cv2.GaussianBlur(ti.astype(np.float32),(0,0),.5)*(1+hat/hat.std()*.006))[...,None],toi
def xoabong(a,ps,F=None,r=61,nguong=330):
    """Trả nền sáng cho vùng bóng đổ, giữ đường gạch. ps khoanh trùm bóng cộng viền rìa chừng 6 điểm, đừng trùm lên giày. Để F trống thì tự đoán màu nền từ chung quanh (nên dùng);
    F=([y…],[(b,g,r)…]): tự cho màu nền theo chiều dọc khi quanh bóng không có nền sáng."""
    H,W=a.shape[:2]; z=vung((H,W),ps)
    if F is None: o,_=_nen_sang(a,z,nguong,r); return _tron(a,o,cv2.GaussianBlur(z.astype(np.float32),(0,0),1.))
    y=np.where(z.any(1))[0]; x=np.where(z.any(0))[0]; y0,y1,x0,x1=max(0,y[0]-r),min(H,y[-1]+r),max(0,x[0]-r),min(W,x[-1]+r); c=a[y0:y1,x0:x1]; m=z[y0:y1,x0:x1]
    toi=((c.astype(int).sum(2)<nguong)&(m>0)).astype(np.float32); n=np.maximum(cv2.GaussianBlur(toi,(0,0),r/3),1e-3)[...,None]; nen=cv2.GaussianBlur(c.astype(np.float32)*toi[...,None],(0,0),r/3)/n
    Fy=np.stack([np.interp(np.arange(y0,y1),F[0],[v[k] for v in F[1]]) for k in range(3)],1)[:,None,:].astype(np.float32); ti=np.clip(c/np.maximum(nen,1),0,1.03); ti=np.where((ti.mean(2)>.86)[...,None],1.,ti)
    o=a.copy(); o[y0:y1,x0:x1]=_tron(c,Fy*ti,cv2.GaussianBlur(m.astype(np.float32),(0,0),1.)); return o
def catbong(a,ps,p,q,phia=1,nguong=300,rim=(66,112,206),r=45):
    """Cắt cái bóng máy vẽ theo đường thẳng p→q (bóng của thầy Dù): phần bên phía `phia` trả lại nền gạch, mép cắt sắc, viền rim mảnh như mép bóng máy vẽ. ps trùm phần phải bỏ, rộng hơn bóng chừng 8 điểm."""
    H,W=a.shape[:2]; yy,xx=np.mgrid[0:H,0:W]; d=((q[0]-p[0])*(yy-p[1])-(q[1]-p[1])*(xx-p[0]))/np.hypot(q[0]-p[0],q[1]-p[1])*phia; z=vung((H,W),ps); bo=(z>0)&(d>0); o,toi=_nen_sang(a,z,nguong,r)
    m=((cv2.dilate((toi&bo).astype(np.uint8),np.ones((13,13),np.uint8))>0)&bo).astype(np.float32); f=_tron(a,o,cv2.GaussianBlur(m,(0,0),.8)*(d>-.5)).astype(np.float32)
    k=np.clip(1-np.abs(d-1.2)/1.6,0,1)*(cv2.erode(cv2.dilate(toi.astype(np.uint8),np.ones((5,5),np.uint8)),np.ones((7,7),np.uint8))>0)*.85; return _tron(f,np.array(rim,np.float32),k.astype(np.float32))
def da_toi(a,ps,chua,F,lo=22,amin=1.5):
    """Da nằm trong bóng xanh, cảnh đêm (màu nhạt, ngả tím): nâng đều theo độ sáng nên không loang như da_deu(). F: màu da sáng muốn có (B,G,R), mặt (174,188,222), tay (162,176,212), cổ (134,150,190); chua: tròng mắt, miệng, lần sát viền kẻo ra quầng."""
    z=vung(a.shape[:2],ps)
    for p in chua: cv2.fillPoly(z,[np.int32(p)],0)
    L=lab(a); l=L[...,0]; A=cv2.GaussianBlur(L[...,1],(0,0),1.6); k=(z>0)&(l>lo+8)&(A>amin); n,c=np.histogram(l[k],30); i=int(n.argmax()); S=np.median(a[k&(np.abs(l-(c[i]+c[i+1])/2)<3)].reshape(-1,3),0); F=np.array(F,np.float32)
    w=z*np.clip((l-lo)/9,0,1)*np.clip((A-amin)/2.5,0,1); return _tron(a,np.minimum(a*(F/np.maximum(S,1)),np.maximum(F*1.12,a).clip(0,250)),cv2.GaussianBlur(w.astype(np.float32),(0,0),.8))
def tach(a,trong,ngoai,lan=6):
    """Mặt nạ một người hay một vật: chắc là vật trong các đa giác `trong`, chắc là nền ở ngoài các đa giác `ngoai`, khoảng giữa máy tự đoán. Dùng để thay nền hay lấy tượng, đồ vật sang khung khác."""
    g=np.full(a.shape[:2],cv2.GC_BGD,np.uint8); g[vung(a.shape[:2],ngoai)>0]=cv2.GC_PR_FGD; g[vung(a.shape[:2],trong)>0]=cv2.GC_FGD; cv2.grabCut(a,g,None,np.zeros((1,65)),np.zeros((1,65)),lan,cv2.GC_INIT_WITH_MASK); m=((g==1)|(g==3)).astype(np.uint8); _,lb,st,_=cv2.connectedComponentsWithStats(m); return cv2.morphologyEx((lb==1+int(np.argmax(st[1:,4]))).astype(np.uint8),cv2.MORPH_CLOSE,np.ones((5,5),np.uint8))
def van(src,dung,s=14):
    """Lấy riêng vân (nét cọ, đường gạch) của một mảng sàn, tường, bỏ màu nền: cộng vào nền đoán bằng dien() là vá được mảng lớn mà không lộ. dung: chỗ nào của src là sàn thật; lấy vân ở chỗ khác bằng cv2.remap."""
    d=dung.astype(np.float32); B=lambda x,r:cv2.GaussianBlur(x,(0,0),r); return (src-B(src*d[...,None],s)/np.maximum(B(d,s),1e-3)[...,None])*B(cv2.erode(dung.astype(np.uint8),np.ones((9,9),np.uint8)).astype(np.float32),2)[...,None]
def khan(t,tren,duoi,nep,do,che=1,day=2.6,mep=(16,12,18)):
    """Khăn quấn cổ. t=To(...); tren, duoi: mép trên, mép dưới đi từ trái qua phải; nep: [(điểm…),bề rộng] các nếp gấp; do: màu vải; che: 1 trừ mặt nạ của tóc, tay nằm trước khăn."""
    do=np.array(do,np.float32); tr,dg=tron(tren),tron(duoi); W=t.da(np.vstack([tr,dg[::-1]]))*che; t.mau(W,do); u=np.linspace(0,1,60); T,D=[np.stack([np.interp(u,np.linspace(0,1,len(q)),q[:,k]) for k in (0,1)],1) for q in (tr,dg)]; f=lambda q:T*(1-q)+D*q
    t.mau(W*t.mem(t.da(np.vstack([f(.62),D[::-1]])),1.6)*.85,do*.66); t.mau(W*t.mem(t.da(np.vstack([T,f(.10)[::-1]])),1.2)*.8,do*.62); t.mau(W*t.mem(t.da(np.vstack([f(.22)[6:-8],f(.38)[6:-8][::-1]])),1.6)*.55,np.minimum(do*1.28+6,255))
    for q,r in nep: t.mau(t.net(tron(q),.6,giua=r)*W,mep)
    t.mau(t.net(np.vstack([tr,dg[::-1],tr[:1]]),day)*che,mep)
def bang(t,L_,R_,ys,h,nghieng,cong=10,chua=None,bong=None,net=(18,16,20)):
    """Băng vải quấn quanh tay, chân. t=To(...); L_, R_: mép trái, phải của tay theo y; ys: các vòng; nghieng: mép phải cao hơn mép trái; chua: mặt nạ 0..1 chỗ được vẽ (trừ bàn tay che trước)."""
    G=1 if chua is None else chua
    for y in ys[::-1]:
        c=lambda y0:(lambda p,q:tron([p,(p[0]+(q[0]-p[0])*.32,p[1]+(q[1]-p[1])*.32+cong),(p[0]+(q[0]-p[0])*.7,p[1]+(q[1]-p[1])*.7+cong*.9),q]))((L_(y0),y0),(R_(y0-nghieng),y0-nghieng))
        up,dn=c(y),c(y+h); M=t.da(np.vstack([up,dn[::-1]]))*G; t.mau(M,(247,246,246))
        if bong: t.mau(t.mem(M*t.da(bong),.5),(206,203,210))
        t.mau(t.net(up,1.9)*G,net); t.mau(t.net(dn,1.5)*G,(70,64,74))
        for p,q in((up[0],dn[0]),(up[-1],dn[-1])): t.mau(t.net(tron([p,(p+q)/2,q]),2.6)*G,net)
        k=len(up); t.mau(t.net(tron([up[k//4]+(1,8),up[k//2]+(0,10),up[k*2//3]+(0,8)]),.3,giua=1.3)*G,(150,146,156))
if __name__=='__main__':   # tự kiểm: nền gạch có bóng, xoá xong phải sáng lại mà đường gạch còn
    a=np.full((200,200,3),(100,150,200),np.uint8); a[::40]=(40,60,90); b=a.copy(); b[60:140,60:140]=(b[60:140,60:140]*.4).astype(np.uint8); c=xoabong(b,[[(54,54),(146,54),(146,146),(54,146)]],([0,200],[(100,150,200)]*2),r=31)
    e2=xoabong(b,[[(54,54),(146,54),(146,146),(54,146)]],r=31); assert abs(e2[100,100].astype(int)-a[100,100]).max()<14 and e2[80,100].sum()<e2[100,100].sum()*.85,(e2[100,100],e2[80,100]); e3=catbong(b,[[(50,50),(150,50),(150,150),(50,150)]],(50,100),(150,100)); assert e3[130,100].sum()>380 and e3[70,100].sum()<220,(e3[130,100],e3[70,100])
    assert abs(c[100,100].astype(int)-a[100,100]).max()<12 and c[80,100].sum()<c[100,100].sum()*.7,(c[100,100],c[80,100]); e=np.full((60,60,3),235,np.uint8); cv2.circle(e,(30,30),12,(40,60,110),-1); cv2.circle(e,(30,30),4,(8,8,8),-1); g=mat_mau(e,30,30,12,12); assert int(g[30,22,2])-int(g[30,22,0])>90 and g[30,30].max()<30,(g[30,22],g[30,30]); q=np.full((80,80,3),(60,48,52),np.uint8); q[20:60,20:60]=(96,92,128); q=da_toi(q,[[(10,10),(70,10),(70,70),(10,70)]],[],(174,188,222)); assert q[40,40].sum()>520 and q[14,14].sum()<200,(q[40,40],q[14,14]); w_=np.full((90,90,3),(200,190,180),np.uint8); cv2.circle(w_,(45,45),20,(40,30,120),-1); m_=tach(w_,[[(38,38),(52,38),(52,52),(38,52)]],[[(18,18),(72,18),(72,72),(18,72)]]); assert m_[45,60] and not m_[20,20]; print('✓ va_anh')
