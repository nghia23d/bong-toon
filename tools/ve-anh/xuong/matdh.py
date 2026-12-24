# mặt đồng hồ của Khơi (vật xuyên suốt): trắng trơn, vạch đen, hai kim. ve(a, tâm, bán kính x, y, nghiêng elip, góc số 12, giờ, phút)
import cv2,numpy as np
def ve(a,c,r1,r2,ng,g12,gio,phut,nen=(206,220,232),Z=6):
    c=np.array(c,np.float64); q=cv2.resize(a,None,fx=Z,fy=Z,interpolation=cv2.INTER_CUBIC); C=tuple((c*Z).astype(int))
    t=np.deg2rad(ng); R=np.array([[np.cos(t),-np.sin(t)],[np.sin(t),np.cos(t)]])
    def P(goc,k): u=np.deg2rad(goc+g12-ng); return tuple(((c+R@np.array([np.sin(u)*r1*k,-np.cos(u)*r2*k]))*Z).astype(int))
    cv2.ellipse(q,C,(int(r1*Z),int(r2*Z)),ng,0,360,nen,-1,cv2.LINE_AA)
    s=max(1.,(r1/45.)**.78); 
    for i in range(12): cv2.line(q,P(i*30,.72 if i%3 else .62),P(i*30,.88),(48,38,42),int((2.6 if i%3 else 4)*s*Z),cv2.LINE_AA)
    for g,l,b in ((gio*30+phut*.5,.46,4.6),(phut*6,.70,3.2)): cv2.line(q,P(g+180,.10),P(g,l),(40,30,34),int(b*s*Z),cv2.LINE_AA)
    cv2.circle(q,C,int(3.6*s*Z),(40,30,34),-1,cv2.LINE_AA); return cv2.resize(q,(a.shape[1],a.shape[0]),interpolation=cv2.INTER_AREA)
