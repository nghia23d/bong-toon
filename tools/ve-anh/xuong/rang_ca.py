# Mặt dây chuyền răng cá mập (Út Lượm): máy vẽ mỗi khung một kiểu nên xoá đi, vẽ lại một mẫu.
#   from rang_ca import rang;  o = rang(o, (x,y) đầu dây, cao, xoa=[đa giác phủ mặt dây cũ], sang=1.0 ngày / 0.75 đêm, nghieng=độ)
import cv2, numpy as np
def rang(o, dau, cao, xoa=None, sang=1., nghieng=0, lanh=.0):
    o=o.copy(); H,W=o.shape[:2]
    if xoa is not None:
        m=np.zeros((H,W),np.uint8); cv2.fillPoly(m,[np.array(xoa,np.int32)],255); v=cv2.dilate(m,np.ones((9,9),np.uint8))-m
        nen=np.median(o[v>0],axis=0); f=cv2.GaussianBlur(m.astype(np.float32)/255,(0,0),1.2)[...,None]; o=(o*(1-f)+nen*f).astype(np.uint8)
    Z=8; r=int(cao*1.1)+6; x,y=dau; x0,y0,x1,y1=[int(v) for v in (max(0,x-r),max(0,y-8),min(W,x+r),min(H,y+cao+10))]
    c=cv2.resize(o[y0:y1,x0:x1],None,fx=Z,fy=Z,interpolation=cv2.INTER_CUBIC).astype(np.float32); a=np.deg2rad(nghieng)
    def P(pts): return np.array([[((x+(px*np.cos(a)-py*np.sin(a))*cao)-x0)*Z,((y+(px*np.sin(a)+py*np.cos(a))*cao)-y0)*Z] for px,py in pts],np.float32)
    def cong(pts,n=20):
        p=P(pts); q=[]; N=len(p)
        for i in range(N):
            A,B,C,D=p[i-1],p[i],p[(i+1)%N],p[(i+2)%N]
            for t in np.linspace(0,1,n,endpoint=False): q.append(.5*(2*B+(C-A)*t+(2*A-5*B+4*C-D)*t*t+(3*B-A-3*C+D)*t**3))
        return np.array(q,np.int32)
    def to(q,mau,mo=1.8):
        m=np.zeros(c.shape[:2],np.uint8); cv2.fillPoly(m,[q],255,cv2.LINE_AA); m=cv2.GaussianBlur(m.astype(np.float32)/255,(0,0),mo)[...,None]; c[:]=c*(1-m)+np.array(mau,np.float32)*m
    k=lambda b,g,r_: tuple(v*sang*(1+lanh*d) for v,d in zip((b,g,r_),(1,.2,-1)))
    # thân răng: tam giác hơi cong, chân răng nâu xám có hai mấu
    than=cong([(-.33,.24),(-.02,.16),(.33,.24),(.21,.55),(.06,1.0),(-.10,.62)]); goc=cong([(-.38,.10),(-.16,.02),(.02,.08),(.18,.02),(.38,.10),(.34,.28),(.02,.22),(-.34,.28)])
    vien=max(2,int(Z*max(1.1,cao*.035)))
    for q in (than,goc): cv2.polylines(c,[q],True,(40,30,34),vien*2,cv2.LINE_AA)
    to(than,k(206,222,230)); to(cong([(.05,.22),(.33,.24),(.21,.55),(.06,1.0),(.08,.6)]),k(166,184,194),3); to(goc,k(120,138,152)); to(cong([(-.34,.12),(-.16,.06),(0,.12),(-.04,.19),(-.3,.2)]),k(150,168,182),3)
    cv2.circle(c,tuple(int(v) for v in P([(0,.09)])[0]),max(2,int(cao*.035*Z)),(40,30,34),-1,cv2.LINE_AA)
    o[y0:y1,x0:x1]=np.clip(cv2.resize(c,(x1-x0,y1-y0),interpolation=cv2.INTER_AREA),0,255).astype(np.uint8); return o
