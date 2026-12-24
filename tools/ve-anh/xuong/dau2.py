# Dấu giày LÕM trên bùn, vẽ kiểu tranh: lòng dấu tối, bóng dày ở mép gần đèn, viền sáng mảnh ở mép xa đèn, gai và chữ X là rãnh sâu hơn, gót đọng nước.
# in_dau(a, dau=[(4 góc mũi-trái, mũi-phải, gót-phải, gót-trái, trái?, độ rõ)], keo=[mặt nạ 0..1], sang=(x,y) hướng tới đèn trên tranh)
import cv2,numpy as np
import dau_giay as dg
T3=np.ones((3,3),np.uint8)
def u(m,s): return cv2.GaussianBlur(m,(0,0),max(.4,s))
def cung(m,s,ng=.5,mem=6.): return np.clip((u(m,s)-ng)*mem+.5,0,1)
def doi(m,dx,dy): return cv2.warpAffine(m,np.float32([[1,0,dx],[0,1,dy]]),(m.shape[1],m.shape[0]),borderMode=cv2.BORDER_REPLICATE)
def de(L,trai,hat,ho=True):
    """ho: để hở dải bùn giữa mũi và gót (gót ủng cao không in phần giữa) cho ra dấu ủng, không ra chiếc dép"""
    le=int(L*.12); M=[cv2.copyMakeBorder(i,le,le,le,le,cv2.BORDER_CONSTANT,value=0).astype(np.float32)/255 for i in dg.de(L,trai)]
    h,w=M[0].shape; r=np.random.default_rng(hat)
    n=lambda sc,am: cv2.resize(r.standard_normal((max(3,int(h/sc)),max(3,int(w/sc)))).astype(np.float32),(w,h),interpolation=cv2.INTER_CUBIC)*am
    yy,xx=np.mgrid[0:h,0:w].astype(np.float32); X=xx+n(L*.16,L*.0055)+n(L*.045,L*.0028); Y=yy+n(L*.16,L*.0055)+n(L*.045,L*.0028)
    D,G,K,Xx=[cv2.remap(m,X,Y,cv2.INTER_LINEAR) for m in M]
    mo=np.clip(.62+n(L*.13,.55),0,1)
    if ho: yk=(Y-le)/L-.025*np.sin((X-w*.5)/w*6); hr=np.clip((.036-np.abs(yk-.600))*L/5,0,1); D=D*(1-hr); K=K*0; D=np.clip((cv2.GaussianBlur(D,(0,0),L*.014)-.5)*L*.04+.5,0,1); Xx=Xx*D
    return D,G*mo*(D>.5),K,Xx  # gai chỗ rõ chỗ mờ, như bùn thật
def in_dau(a,dau=(),keo=(),sang=(-.62,-.62),hat=7,nuoc=False,mau_sang=(178,214,250),SS=2,do=1.0,toi=.70):
    H,W=a.shape[:2]; h,w=H*SS,W*SS; o=cv2.resize(a,(w,h),interpolation=cv2.INTER_CUBIC).astype(np.float32); sg=np.array(sang,np.float32); sg/=np.hypot(*sg)
    Ms=np.array(mau_sang,np.float32); Bd=np.array([.66,.50,.52],np.float32) # bóng ngả tím
    def lom(o,m,s,toi,bong,vien,ro=1.0):
        """khoét một vùng lõm sâu s điểm ảnh"""
        s=max(1.2,s); ng=np.clip(m-doi(m,-sg[0]*s,-sg[1]*s),0,1); ngsau=np.clip(m-doi(m,sg[0]*s*.55,sg[1]*s*.55),0,1)
        # ng: dải trong sát mép GẦN đèn (thành khuất sáng) ; ngsau: dải trong sát mép XA đèn (thành hứng sáng)
        o=o*(1-m[...,None]*ro*(1-toi*np.array([1.10,.97,.98],np.float32))); b=(u(ng,s*.10)*bong*ro)[...,None]; o=o*(1-b*(1-Bd)); v=(u(ngsau,s*.08)*(1-ng)*vien*ro)[...,None]; return o+(Ms-o)*v
    r=np.random.default_rng(hat); nh=lambda sc: cv2.resize(r.standard_normal((max(3,int(h/sc)),max(3,int(w/sc)))).astype(np.float32),(w,h),interpolation=cv2.INTER_CUBIC)
    for kk,s in keo:
        kk=cv2.resize(kk.astype(np.float32),(w,h)); o=lom(o,kk,s*SS,.80,.85,.45)
    for g,trai,ro in dau:
        L=900; M4=de(L,trai,hat); hh,ww=M4[0].shape; g=np.float32(g)*SS
        P=cv2.getPerspectiveTransform(np.float32([[0,0],[ww,0],[ww,hh],[0,hh]]),g); D,G,K,X=[cv2.warpPerspective(m,P,(w,h),flags=cv2.INTER_AREA) for m in M4]
        D,G,K,X=[np.clip((m-.5)*3.2+.5,0,1) for m in (D,G,K,X)]
        dai=(np.hypot(*(g[0]-g[3]))+np.hypot(*(g[1]-g[2])))/2; s=dai*.026*do
        # gờ bùn ép dồn ra ngoài mép xa đèn: mảnh, bóng đổ ra ngoài
        go=np.clip(u(D,s*.9)*1.9,0,1)*(1-D); xa=np.clip(doi(D,-sg[0]*s*1.5,-sg[1]*s*1.5)-D,0,1)*go; o=o*(1-(u(xa,s*.3)*.38*ro)[...,None]*(1-Bd))
        o=lom(o,D,s*1.35,toi,1.0,.62,ro)
        T=np.clip(G,0,1)*D; o=lom(o,T,s*.42,.80,.75,.30,ro)
        o=lom(o,K*D,s*.4,.84,.7,.25,ro)
        o=lom(o,X,s*.80,.50,.95,.72,ro)
        if nuoc: # nước đọng ở gót và mũi: phẳng, bóng, phản sáng
            hh_,ww_=M4[0].shape; yy,xx=np.mgrid[0:hh_,0:ww_].astype(np.float32); z=np.zeros((hh_,ww_),np.float32); cv2.ellipse(z,(int(ww_*.52),int(hh_*.775)),(int(ww_*.135),int(hh_*.055)),-8,0,360,1.,-1)
            z=cv2.warpPerspective(u(z,6),P,(w,h),flags=cv2.INTER_AREA); z=np.clip((z+nh(dai*.07)*.26-.42)*7,0,1)*D*ro
            toi=np.array([88,62,60],np.float32); yy2=np.mgrid[0:h,0:w][0].astype(np.float32); gl=np.clip((np.sin(yy2/(dai*.021)+nh(dai*.12)*.9)-.72)*6,0,1); q=toi*(1-gl[...,None]*.5)+Ms*(gl[...,None]*.5)
            vz=np.clip(z-doi(z,sg[0]*s*.22,sg[1]*s*.22),0,1); o=o*(1-z[...,None]*.86)+q*(z[...,None]*.86); o=o+(Ms-o)*(vz*.8)[...,None]
    return cv2.resize(o.clip(0,255),(W,H),interpolation=cv2.INTER_AREA).astype(np.uint8)
def bun_dem(n,tam,r,am=1.0):
    """tô lại nền bùn thành ban đêm: xa đèn xanh tím sẫm, gần đèn vàng cam. tam: tâm quầng sáng (tỉ lệ ngang, dọc), r: bán kính theo chiều ngang"""
    H,W=n.shape[:2]; L=n.astype(np.float32).mean(2)/168.; yy,xx=np.mgrid[0:H,0:W].astype(np.float32); d=np.hypot(xx/W-tam[0],(yy/W-tam[1]))/r
    g=np.clip(1.15*np.exp(-d*d*.9),0,1)*am; b=np.array([.0,.35,.62,.85,1.15],np.float32)
    lanh=np.array([[46,34,30],[70,50,44],[96,70,62],[118,90,80],[150,120,108]],np.float32); nong=np.array([[52,44,62],[66,74,122],[82,112,176],[110,152,218],[168,206,248]],np.float32)
    f=lambda m: np.stack([np.interp(L,b,m[:,i]) for i in range(3)],2); g=g[...,None]; return (f(lanh)*(1-g)+f(nong)*g).clip(0,255).astype(np.uint8)
def goc(cx,cy,L,do_,ti=.62):
    """dấu nhìn thẳng từ trên: tâm, dài, góc nghiêng (độ) → 4 góc"""
    le=1.24; hh,ww=L*le/2,(L*ti+L*.24)/2; t=np.deg2rad(do_); R=np.array([[np.cos(t),-np.sin(t)],[np.sin(t),np.cos(t)]]); return [tuple(R@np.array(p)+[cx,cy]) for p in ((-ww,-hh),(ww,-hh),(ww,hh),(-ww,hh))]
