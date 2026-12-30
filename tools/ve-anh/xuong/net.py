# (dùng trong .may-ve/venv/bin/python) Vẽ tay thêm lên khung: bóng đổ, lưỡi hái, vệt chém, sợi mực… Toạ độ theo bề rộng mình đang nhìn (rong), tự đổi ra ảnh thật, vẽ ở cỡ ×3 rồi thu lại cho mịn.
#   t=To("vào.png",858); t.mau(t.da(tron([(x,y),…])),(B,G,R)); t.nhan(mặt_nạ,(.4,.33,.3)) để tối đi như bóng đổ; t.mau(t.net(tron([…]),4,giua=15),mực); t.ghi("ra.png")
import cv2,numpy as np
class To:
    def __init__(s,f,rong,Z=3):
        s.a=cv2.imread(f);s.H,s.W=s.a.shape[:2];s.Z=Z;s.k=s.W/rong*Z
        s.L=cv2.resize(s.a,(s.W*Z,s.H*Z),interpolation=cv2.INTER_CUBIC).astype(np.float32)
    def pts(s,p): return np.int32(np.array(p,float)*s.k*8)
    def da(s,p):
        m=np.zeros(s.L.shape[:2],np.uint8);cv2.fillPoly(m,[s.pts(p)],255,cv2.LINE_AA,3);return m.astype(np.float32)/255
    def el(s,x,y,rx,ry,g=0):
        m=np.zeros(s.L.shape[:2],np.uint8);cv2.ellipse(m,tuple(int(v) for v in s.pts([(x,y)])[0]),(int(rx*s.k*8),int(ry*s.k*8)),g,0,360,255,-1,cv2.LINE_AA,3);return m.astype(np.float32)/255
    def mem(s,m,r): return cv2.GaussianBlur(m,(0,0),r*s.k)
    def mau(s,m,c):   # chỉ tính trong khung bao của mặt nạ: ảnh ghép lớn vẽ trăm nét vẫn nhanh
        r=np.flatnonzero(m.any(1))
        if not len(r): return
        y0,y1=r[0],r[-1]+1;k=np.flatnonzero(m[y0:y1].any(0));x0,x1=k[0],k[-1]+1;n=m[y0:y1,x0:x1,None]
        s.L[y0:y1,x0:x1]=s.L[y0:y1,x0:x1]*(1-n)+np.array(c,np.float32)*n
    def nhan(s,m,c): s.L=s.L*(1-m[...,None])+s.L*np.array(c,np.float32)*m[...,None]
    def net(s,p,r0,r1=None,giua=None):   # nét thon: bề rộng r0→r1, hoặc phình ở giữa
        return s.da(s.vien(p,r0,r1,giua))
    def vien(s,p,r0,r1=None,giua=None):
        p=np.array(p,float);n=len(p);d=np.gradient(p,axis=0);d/=np.maximum(np.hypot(*d.T),1e-6)[:,None];nn=np.c_[-d[:,1],d[:,0]]
        u=np.linspace(0,1,n);w=(r0+((r1 if r1 is not None else r0)-r0)*u) if giua is None else r0+(giua-r0)*np.sin(np.pi*u)
        return np.vstack([p+nn*w[:,None]/2,(p-nn*w[:,None]/2)[::-1]])
    def dan(s,p,c,che=None,dam=1.):   # như mau(da(p)) nhưng chỉ tính trong khung bao: vẽ hàng trăm nét vẫn nhanh
        q=np.array(p,float)*s.k;h,w=s.L.shape[:2];x0,y0=np.maximum(np.floor(q.min(0)).astype(int)-2,0);x1,y1=np.minimum(np.ceil(q.max(0)).astype(int)+3,(w,h))
        if x1<=x0 or y1<=y0: return
        m=np.zeros((y1-y0,x1-x0),np.uint8);cv2.fillPoly(m,[np.int32((q-[x0,y0])*8)],255,cv2.LINE_AA,3);m=m.astype(np.float32)/255*dam
        if che is not None: m=m*che[y0:y1,x0:x1]
        s.L[y0:y1,x0:x1]=s.L[y0:y1,x0:x1]*(1-m[...,None])+np.array(c,np.float32)*m[...,None]
    def ghi(s,f): cv2.imwrite(f,np.clip(cv2.resize(s.L,(s.W,s.H),interpolation=cv2.INTER_AREA),0,255).astype(np.uint8))
def tron(p,n=24):
    p=np.array(p,float);q=np.vstack([2*p[0]-p[1],p,2*p[-1]-p[-2]]);o=[]
    for i in range(1,len(q)-2):
        a,b,c,d=q[i-1:i+3]
        for t in np.linspace(0,1,n,endpoint=False): o.append(.5*((2*b)+(-a+c)*t+(2*a-5*b+4*c-d)*t*t+(-a+3*b-3*c+d)*t**3))
    return np.array(o+[p[-1]])
def tron_kin(p,n=10):
    p=[tuple(q) for q in p];c=tron(p[-2:]+p+p[:3],n);return c[2*n:(2+len(p))*n]
def manh(t,f,polys,p0,p1,q0,q1):
    """Lấy mảnh (các đa giác, toạ độ 858) từ ảnh f dán sang t, đặt sao cho p0→q0, p1→q1. Dùng để đồ vật giống hệt nhau giữa các khung."""
    b=cv2.imread(f).astype(np.float32);k=b.shape[1]/858;m=np.zeros(b.shape[:2],np.uint8)
    for p in polys: cv2.fillPoly(m,[np.int32(np.array(p,float)*k*8)],255,cv2.LINE_AA,3)
    a=complex(*(np.array(q1,float)-q0))/complex(*(np.array(p1,float)-p0));A=np.array([[a.real,-a.imag],[a.imag,a.real]]);d=np.array(q0,float)-A@np.array(p0,float)
    M=np.hstack([A*t.k/k,(d*t.k)[:,None]]).astype(np.float32);h=(t.L.shape[1],t.L.shape[0]);c=cv2.warpAffine(b,M,h,flags=cv2.INTER_CUBIC);m=cv2.warpAffine(m,M,h).astype(np.float32)[...,None]/255
    t.L=t.L*(1-m)+c*m;return m[...,0]
def mat(t,ong,x,y,rx,ry,tren=(38,74,150),duoi=(92,172,248),long_trang=(214,208,206),bong=.5):
    """Vẽ lại một con mắt: ong = các điểm viền tròng trắng theo chiều kim đồng hồ, (x,y,rx,ry) = tròng mắt."""
    L,k=t.L,t.k;ong=tron_kin(ong);s=cv2.GaussianBlur(t.da(ong),(0,0),.35*k);yy=(np.mgrid[0:L.shape[0],0:L.shape[1]][0]/k).astype(np.float32)
    cao=max(p[1] for p in ong)-min(p[1] for p in ong);dinh=min(p[1] for p in ong)
    t.mau(s,long_trang);t.mau(s*np.clip((dinh+cao*.24-yy)/(cao*.09),0,1)*bong,[v*.68 for v in long_trang])
    t.mau(s*t.el(x,y,rx,ry),(24,20,30));m=(s*t.el(x,y+ry*.02,rx*.86,ry*.89))[...,None];u=np.clip((yy-(y-ry*.86))/(ry*1.76),0,1)[...,None]
    t.L=t.L*(1-m)+(np.array(tren,np.float32)*(1-u)+np.array(duoi,np.float32)*u)*m
    t.mau(s*t.el(x,y-ry*.06,rx*.36,ry*.43),(22,18,30));t.mau(s*t.el(x-rx*.35,y-ry*.43,rx*.22,ry*.21),(250,248,250));t.mau(s*t.el(x+rx*.35,y+ry*.45,rx*.12,ry*.12),(190,220,250))
