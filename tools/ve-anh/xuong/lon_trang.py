# lọn tóc trắng của Khơi: from lon_trang import lon; a=lon(a,[(x,y) dọc lọn],[bề rộng ở từng điểm], sang)
import cv2,numpy as np
def cong(p,n=16):
    p=np.array(p,float); q=np.vstack([2*p[0]-p[1],p,2*p[-1]-p[-2]]); r=[]
    for i in range(1,len(q)-2):
        A,B,C,D=q[i-1:i+3]
        for t in np.linspace(0,1,n,endpoint=False): r.append(.5*(2*B+(C-A)*t+(2*A-5*B+4*C-D)*t*t+(3*B-A-3*C+D)*t**3))
    r.append(p[-1]); return np.array(r)
def lon(a,song,rong,mau=(226,222,216),vien=(26,22,24),Z=6,soi=((-.18,.05,.8),(.22,.2,.95))):
    s=cong(song); w=np.interp(np.linspace(0,1,len(s)),np.linspace(0,1,len(rong)),rong); t=np.gradient(s,axis=0); n=np.stack([-t[:,1],t[:,0]],1); n/=np.linalg.norm(n,axis=1,keepdims=True)+1e-6
    P=np.vstack([s+n*w[:,None]/2,(s-n*w[:,None]/2)[::-1]]); x0,y0=np.maximum(P.min(0)-8,0).astype(int); x1,y1=np.minimum(P.max(0)+8,[a.shape[1],a.shape[0]]).astype(int)
    c=cv2.resize(a[y0:y1,x0:x1],None,fx=Z,fy=Z,interpolation=cv2.INTER_CUBIC); g=lambda q:((np.asarray(q)-[x0,y0])*Z).round().astype(np.int32)
    cv2.fillPoly(c,[g(P)],mau,cv2.LINE_AA); cv2.polylines(c,[g(P)],True,vien,int(1.3*Z),cv2.LINE_AA)
    for k,b,e in soi:
        i,j=int(b*len(s)),int(e*len(s)); cv2.polylines(c,[g((s+n*w[:,None]*k)[i:j])],False,(150,140,134),int(.8*Z),cv2.LINE_AA)
    a=a.copy(); a[y0:y1,x0:x1]=cv2.resize(c,(x1-x0,y1-y0),interpolation=cv2.INTER_AREA); return a
