# đổi ủng, dây, túi bị ánh đèn nhuộm nâu cam về đen: den(a, [đa giác bao quanh món đồ, …]) → ảnh mới (grabCut tự bám viền)
import cv2,numpy as np
def den(a,ps,he=(.62,.52,.54),cong=(18,12,12)):
    m=np.zeros(a.shape[:2],np.uint8); [cv2.fillPoly(m,[np.array(p,np.int32)],255) for p in ps]
    f=a.astype(np.float32); K=np.ones((3,3),np.uint8); g=np.full(m.shape,cv2.GC_BGD,np.uint8); g[cv2.dilate(m,K,iterations=5)>0]=cv2.GC_PR_BGD; g[m>0]=cv2.GC_PR_FGD; g[cv2.erode(m,K,iterations=7)>0]=cv2.GC_FGD
    cv2.grabCut(a,g,None,np.zeros((1,65)),np.zeros((1,65)),4,cv2.GC_INIT_WITH_MASK); t=((g==1)|(g==3)).astype(np.uint8); t=cv2.morphologyEx(t,cv2.MORPH_OPEN,K,iterations=2); t=cv2.GaussianBlur(t.astype(np.float32),(0,0),1.)[...,None]
    L=f.mean(2,keepdims=True); n=L*np.array(he)+np.array(cong)+np.clip(L-95,0,None)*np.array([.25,.35,.55]); return (f*(1-t)+n*t).clip(0,255).astype(np.uint8)
