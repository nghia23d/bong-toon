# (chạy bằng .may-ve/venv/bin/python, gọi từ python) quan(ảnh, [đa giác ống chân …]) : máy vẽ quên quần, ống chân để trần → ống quần xanh đậm, hơi rộng, giữ nét gối.
# Chỉ ăn màu da trong đa giác, nên vẽ đa giác rộng hơn ống chân một chút cũng được; lá cây, áo không bị loang.
import cv2,numpy as np
def quan(a,pls,mau=(24.,4.,-17.),rong=5):
    q=cv2.cvtColor(a.astype(np.float32)/255,cv2.COLOR_BGR2LAB); L,A,B=cv2.split(q); H=np.degrees(np.arctan2(B,A)); m=np.zeros(L.shape,np.uint8)
    for p in pls: cv2.fillPoly(m,[np.int32(p)],1)
    da=((m==1)&(H>5)&(H<78)&(np.hypot(A,B)>6)&(L>26)).astype(np.uint8)
    n,nh,tk,_=cv2.connectedComponentsWithStats(cv2.morphologyEx(da,cv2.MORPH_OPEN,np.ones((3,3),np.uint8))); da=np.isin(nh,[i for i in range(1,n) if tk[i,4]>1500]).astype(np.uint8)
    da=cv2.morphologyEx(da,cv2.MORPH_CLOSE,np.ones((9,9),np.uint8)); to=cv2.dilate(da,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*rong+1,)*2))&m
    Lm=cv2.GaussianBlur(np.where(da==1,L,0).astype(np.float32),(0,0),7)/np.maximum(cv2.GaussianBlur(da.astype(np.float32),(0,0),7),1e-3); ng=np.median(Lm[da==1]); s=np.clip((Lm-ng+2)/5,0,1)
    n=np.dstack([mau[0]-5+9*s,np.full_like(L,mau[1]),np.full_like(L,mau[2])]).astype(np.float32); n=cv2.cvtColor(n,cv2.COLOR_LAB2BGR)*255
    vien=to-cv2.erode(to,np.ones((3,3),np.uint8)); n[vien==1]=(26,18,16); w=cv2.GaussianBlur(to.astype(np.float32),(0,0),.7)[...,None]
    return (a*(1-w)+n*w).clip(0,255).round().astype(np.uint8)
