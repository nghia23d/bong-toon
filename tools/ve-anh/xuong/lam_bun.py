# lam_bun.py: áo quần lấm bùn, phẳng nét anime, mọi khung một kiểu (máy vẽ quên bùn ở khung sau, klein vẽ thì sần và nhuộm luôn ủng)
# from lam_bun import bun ; o=bun(o, vung=[đa giác vải], y=(bắt đầu lấm, lấm hết), mau=(L,a,b) của bùn, tru=[đa giác chừa ra], hat=1, xien=0, nham=1, to=1)
#   bac: độ chênh hai bậc màu (áo sáng 4.5, quần sẫm để 0, không là ra vải rằn ri)
#   tran: bùn sáng hơn vải tối đa bao nhiêu (ủng da đen đặt 18 và den=(2,4), không là bùn chìm mất)
#   xien: trục nghiêng (thêm xien*(x-xgiữa) vào y) cho dáng nằm, chạy ; nham: mép lởm chởm nhiều ít ; to: cỡ vệt so với khung 832
import cv2,numpy as np
def _mat(s,P,mo=1.2):
    m=np.zeros(s[:2],np.uint8)
    for p in P: cv2.fillPoly(m,[np.round(np.array(p,float)*16).astype(np.int32)],255,cv2.LINE_AA,4)
    return cv2.GaussianBlur(m.astype(np.float32)/255,(0,0),mo)
def _on(s,sx,sy,r): n=cv2.GaussianBlur(r.standard_normal(s[:2]).astype(np.float32),(0,0),sigmaX=sx,sigmaY=sy); return n/n.std()
def bun(o,vung,y,mau,tru=(),hat=1,xien=0,nham=1.,to=1.,giu=.62,day=1.,bac=4.5,tran=4,den=(5,12)):
    r=np.random.default_rng(hat); s=o.shape; m=_mat(s,vung); m=m*(1-_mat(s,tru,.8)) if len(tru) else m
    ys,xs=np.mgrid[:s[0],:s[1]].astype(np.float32); xg=np.mean([p[0] for q in vung for p in q]); t=(ys+xien*(xs-xg)-y[0])/(y[1]-y[0])   # 0: sạch … 1: lấm hết
    n=_on(s,9*to,17*to,r)*.72+_on(s,4*to,6*to,r)*.38; f=(t-.5)*3.4+n*nham; f=np.where(t<-.25,-9,f); M=np.clip(f/.16*.5+.5,0,1); M=cv2.GaussianBlur(M,(0,0),.7)*m*day
    L=cv2.cvtColor(o.astype(np.float32)/255,cv2.COLOR_BGR2LAB); M=M*np.clip((cv2.GaussianBlur(L[...,0],(0,0),2.5)-den[0])/den[1],0,1); v=m>.9; giua=cv2.GaussianBlur(np.where(v,L[...,0],0).astype(np.float32),(0,0),40)/np.maximum(cv2.GaussianBlur(v.astype(np.float32),(0,0),40),.05)
    toi=np.clip((_on(s,13*to,10*to,r)-.25)/.12,0,1)*bac; vien=4*M*(1-M)*7   # hai bậc màu như tô cel, viền sẫm mảnh quanh vệt
    lk=np.clip(mau[0]+(L[...,0]-giua)*giu-toi,2,100); Z=L.copy(); Z[...,0]=L[...,0]*(1-M)+M*np.minimum(lk,L[...,0]+tran)-vien*m; nh=np.clip(Z[...,0]/(mau[0]*.8),0,1); Z[...,1]=L[...,1]*(1-M)+M*mau[1]*nh; Z[...,2]=L[...,2]*(1-M)+M*mau[2]*nh; Z[...,0]=np.clip(Z[...,0],0,100)
    return (cv2.cvtColor(Z.astype(np.float32),cv2.COLOR_LAB2BGR)*255).clip(0,255).round().astype(np.uint8)
