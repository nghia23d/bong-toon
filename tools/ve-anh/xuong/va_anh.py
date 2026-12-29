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
def sang(a,ps,chua,F,ti,S0,c0=14,c1=19,mem=.8):
    """Da nằm trong bóng → sáng: nhân màu S0 (màu da đang có) lên F*ti. ps: đa giác da; chua: đa giác mắt, miệng. F: màu da sáng muốn có; ti .95 cho mặt, .78 cho cổ dưới cằm."""
    z=vung(a.shape[:2],ps)
    for p in chua: cv2.fillPoly(z,[np.int32(p)],0)
    L,C,H=_sac(a); F=np.array(F,np.float32); k=np.clip((C-c0)/(c1-c0),0,1)*np.clip((H-15)/6,0,1)
    return _tron(a,np.minimum(a*(F*ti/np.array(S0,np.float32)),np.maximum(F,a)),cv2.GaussianBlur(z*k.astype(np.float32),(0,0),mem))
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
def hinh(hw,p,Z=4):
    """Mặt nạ 0..1 viền mịn từ đa giác p. Ghép nền mới: a*(1-m)+nền*m, rồi kẻ lại nét viền người bằng t.net cho kín mép."""
    m=np.zeros((hw[0]*Z,hw[1]*Z),np.uint8); cv2.fillPoly(m,[np.int32(np.array(p,float)*Z*8)],255,cv2.LINE_AA,3); return cv2.resize(m,(hw[1],hw[0]),interpolation=cv2.INTER_AREA).astype(np.float32)/255
def ruoi(a,x,y,r=2.6,c=(26,22,30)):
    Z=8; b=cv2.resize(a[y-10:y+11,x-10:x+11],None,fx=Z,fy=Z,interpolation=cv2.INTER_CUBIC); cv2.circle(b,(int(10.5*Z),)*2,int(r*Z),c,-1,cv2.LINE_AA); a[y-10:y+11,x-10:x+11]=cv2.resize(b,(21,21),interpolation=cv2.INTER_AREA); return a
def xoabong(a,ps,F,r=61,nguong=330):
    """Trả nền sáng cho vùng bóng đổ, giữ đường gạch. ps khoanh trùm bóng cộng viền rìa chừng 6 điểm. F=([y…],[(b,g,r)…]): màu nền sáng theo chiều dọc, đo ở nền sáng cạnh đó."""
    H,W=a.shape[:2]; z=vung((H,W),ps); y=np.where(z.any(1))[0]; x=np.where(z.any(0))[0]; y0,y1,x0,x1=max(0,y[0]-r),min(H,y[-1]+r),max(0,x[0]-r),min(W,x[-1]+r); c=a[y0:y1,x0:x1]; m=z[y0:y1,x0:x1]
    toi=((c.astype(int).sum(2)<nguong)&(m>0)).astype(np.float32); n=np.maximum(cv2.GaussianBlur(toi,(0,0),r/3),1e-3)[...,None]; nen=cv2.GaussianBlur(c.astype(np.float32)*toi[...,None],(0,0),r/3)/n
    Fy=np.stack([np.interp(np.arange(y0,y1),F[0],[v[k] for v in F[1]]) for k in range(3)],1)[:,None,:].astype(np.float32); ti=np.clip(c/np.maximum(nen,1),0,1.03); ti=np.where((ti.mean(2)>.86)[...,None],1.,ti)
    o=a.copy(); o[y0:y1,x0:x1]=_tron(c,Fy*ti,cv2.GaussianBlur(m.astype(np.float32),(0,0),1.)); return o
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
    assert abs(c[100,100].astype(int)-a[100,100]).max()<12 and c[80,100].sum()<c[100,100].sum()*.7,(c[100,100],c[80,100]); e=np.full((60,60,3),235,np.uint8); cv2.circle(e,(30,30),12,(40,60,110),-1); cv2.circle(e,(30,30),4,(8,8,8),-1); g=mat_mau(e,30,30,12,12); assert int(g[30,22,2])-int(g[30,22,0])>90 and g[30,30].max()<30,(g[30,22],g[30,30]); print('✓ va_anh')
