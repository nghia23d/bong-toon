# (chạy bằng .may-ve/venv/bin/python) dan_sua.py <gốc.png> <bản klein sửa.png> <ra.png> "x,y x,y …" ["đa giác 2" …]
# klein sửa đúng một chỗ nhưng làm cả tranh lệch màu, lệch vài điểm ảnh: canh lại cho khớp, chỉnh màu theo gốc, rồi chỉ lấy phần trong đa giác
import sys,cv2,numpy as np
g,k,ra,*P=sys.argv[1:]; a=cv2.imread(g).astype(np.float32); b=cv2.imread(k).astype(np.float32); h,w=a.shape[:2]
if b.shape!=a.shape: b=cv2.resize(b,(w,h),interpolation=cv2.INTER_LANCZOS4)
m=np.zeros((h,w),np.uint8)
for p in P: cv2.fillPoly(m,[np.int32([[float(v) for v in q.split(',')] for q in p.split()])],255)
ngoai=cv2.dilate(m,np.ones((25,25)))==0; G=lambda x:cv2.cvtColor(x.clip(0,255).astype(np.uint8),cv2.COLOR_BGR2GRAY).astype(np.float32)/255
M=np.eye(2,3,dtype=np.float32)
try: _,M=cv2.findTransformECC(G(a),G(b),M,cv2.MOTION_AFFINE,(3,120,1e-6),ngoai.astype(np.uint8)*255,5); b=cv2.warpAffine(b,M,(w,h),flags=cv2.INTER_LANCZOS4|cv2.WARP_INVERSE_MAP,borderMode=cv2.BORDER_REFLECT_101)
except cv2.error: print('không canh được, để nguyên')
A=cv2.cvtColor(a/255,cv2.COLOR_BGR2LAB); L=cv2.cvtColor(b.clip(0,255)/255,cv2.COLOR_BGR2LAB)
X=np.c_[L[ngoai],np.ones(ngoai.sum())]; C=np.linalg.lstsq(X,A[ngoai],rcond=None)[0]                    # khớp màu ngoài đa giác
L=(np.c_[L.reshape(-1,3),np.ones(h*w)]@C).reshape(h,w,3).astype(np.float32); b=cv2.cvtColor(L,cv2.COLOR_LAB2BGR)*255
f=cv2.GaussianBlur(m.astype(np.float32)/255,(0,0),4)[...,None]; print('lệch',np.round(M[:,2],1),'| sai màu còn',round(float(np.abs(b-a)[ngoai].mean()),2))
cv2.imwrite(ra,(a*(1-f)+b*f).clip(0,255).round().astype(np.uint8))
