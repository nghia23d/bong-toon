# khâu chữ X bằng chỉ cam lên đế giày: khau(a,[(p,q),(p,q)],be,n) → ảnh to gấp K lần, thu lại bằng cv2.resize(…,fx=1/K,fy=1/K,INTER_AREA)
import cv2,numpy as np
K=3
bgr=lambda r,g,b:(b,g,r); P=lambda l:(np.array(l,float)*K).round().astype(np.int32)
def khau(a,cap,be=11,n=8):
    """khâu chữ X bằng chỉ cam: cap = hai đoạn [(p,q),(p,q)] trên tranh a"""
    b=cv2.resize(a,None,fx=K,fy=K,interpolation=cv2.INTER_CUBIC); s=be/11
    for p0,q0 in cap:
        p0,q0=np.array(p0,float),np.array(q0,float); d=np.hypot(*(q0-p0)); u=(q0-p0)/d; v=np.array([-u[1],u[0]]); L=(d-8*s*(n-1))/n
        for i in range(n):
            p=p0+u*i*(L+8*s); q=p+u*L
            for c in (p,q): cv2.circle(b,tuple(P(c)),int(4*s*K),bgr(24,12,10),-1,cv2.LINE_AA)
            cv2.line(b,tuple(P(p)),tuple(P(q)),bgr(58,22,14),int(17*s*K),cv2.LINE_AA); cv2.line(b,tuple(P(p)),tuple(P(q)),bgr(226,104,42),int(11*s*K),cv2.LINE_AA)
            cv2.line(b,tuple(P(p+v*-2.6*s+u*3*s)),tuple(P(q+v*-2.6*s-u*3*s)),bgr(250,170,108),int(2*s*K),cv2.LINE_AA)
            for t in (.25,.5,.75): c=p+u*L*t; cv2.line(b,tuple(P(c+v*4.6*s-u*2.5*s)),tuple(P(c-v*4.6*s+u*2.5*s)),bgr(170,62,22),max(1,int(K*s)),cv2.LINE_AA)
    return b
