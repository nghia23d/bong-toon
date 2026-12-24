# đuôi khăn vẽ tua xoè như bàn tay → cắt tua, vẽ mép khăn phẳng với tua thật ngắn. tua(a, đa giác vùng tua, mép [p,q], màu vải, màu viền)
import cv2,numpy as np
def tua(a,poly,mep,vai,vien,dai=5,n=9,Z=4):
    m=np.zeros(a.shape[:2],np.uint8); cv2.fillPoly(m,[np.array(poly,np.int32)],255)
    ngoai=cv2.dilate(m,np.ones((3,3),np.uint8),iterations=12)>0; f=a.astype(np.float32); cam=(f[...,2]-f[...,0]>18)|(f.max(2)<70)
    ro=(ngoai&(m==0)&~(cv2.dilate(cam.astype(np.uint8),np.ones((3,3),np.uint8),iterations=2)>0)).astype(np.float32); tu=np.zeros_like(f); mau=np.zeros(m.shape,np.float32)+1e-6
    for s in (3,7,15): w=cv2.GaussianBlur(ro,(0,0),s)*(30./s**2); tu+=cv2.GaussianBlur(f*ro[...,None],(0,0),s)*(30./s**2); mau+=w
    k=cv2.GaussianBlur(cv2.dilate(m,np.ones((3,3),np.uint8)),(0,0),.8)[...,None]/255.; b=(tu/mau[...,None]*k+f*(1-k)).clip(0,255).astype(np.uint8)
    z=cv2.resize(b,None,fx=Z,fy=Z,interpolation=cv2.INTER_CUBIC); p,q=np.array(mep,np.float64); u=(q-p)/np.hypot(*(q-p)); v=np.array([-u[1],u[0]]); c=np.mean(np.array(poly,np.float64),0); v=v if np.dot(c-(p+q)/2,v)>0 else -v
    vai=tuple(np.median(a[[int(((p+q)/2+u*s-v*8)[1]) for s in range(-8,9)],[int(((p+q)/2+u*s-v*8)[0]) for s in range(-8,9)]].astype(np.float64),0).tolist()); P=lambda w: tuple((np.array(w)*Z).round().astype(int)); r=np.random.default_rng(3); L=np.hypot(*(q-p))
    ds=[p-v*4.5]+[p]+[p+u*L*(i+.5*(j))/n+v*(dai*(1 if j else .25)*(.8+.4*r.random())) for i in range(n) for j in (0,1)]+[q,q-v*4.5]
    cv2.fillPoly(z,[np.array([P(w) for w in ds],np.int32)],vai,cv2.LINE_AA); cv2.polylines(z,[np.array([P(w) for w in ds[1:-1]],np.int32)],False,vien,max(2,int(1.3*Z)),cv2.LINE_AA)
    return cv2.resize(z,(a.shape[1],a.shape[0]),interpolation=cv2.INTER_AREA)
