# (chạy bằng .may-ve/venv/bin/python) quần Hến về đúng nâu: quan_nau.py <ch:khung hoặc file.png> "x,y x,y …" ["đa giác 2" …]
# đa giác khoanh sát quần (tránh da, đất cùng màu); màu vải cũ còn ngả vàng/xám đều được. Ghi thẳng out/, bản cũ ở .may-ve/ve-lai/truoc-quan
import sys,os,shutil,cv2,numpy as np
B=os.path.abspath(__file__).split('/tools/ve-anh/')[0]+'/'; t,*P=sys.argv[1:]
if os.path.exists(t): f=t; g=t[:-4]+'-truoc-quan.png'
else: c,k=t.split(':'); f=f'{B}truyen/chay-truoc-bien/chapters/ch{int(c):02d}/out/{k}.png'; g=f'{B}.may-ve/ve-lai/truoc-quan/ch{int(c):02d}-{k}.png'; os.makedirs(os.path.dirname(g),exist_ok=True)
if '--lai' in P: P.remove('--lai'); shutil.copy(g,f) # làm lại từ bản cũ
else: shutil.copy(f,g)
a=cv2.imread(f); h,w=a.shape[:2]; m=np.zeros((h*3,w*3),np.uint8)
for p in P: cv2.fillPoly(m,[np.int32([[float(v)*3 for v in q.split(',')] for q in p.split()])],255)
m=cv2.GaussianBlur(cv2.resize(m,(w,h),interpolation=cv2.INTER_AREA).astype(np.float32)/255,(0,0),1); L=cv2.cvtColor(a.astype(np.float32)/255,cv2.COLOR_BGR2LAB); l=L[...,0].copy()
q=.9*m*np.clip((l-5)/7,0,1)*np.clip((70-l)/8,0,1)*np.clip((19-L[...,1])/4,0,1); # giữ vệt sáng ven
L[...,0]+=(np.interp(l,(0,20,40,60,75,92),(0,18,34,46,54,62))-l)*q; L[...,1]+=(np.interp(l,(0,30,60,90),(4,8.5,10,10.5))-L[...,1])*q; L[...,2]+=(np.interp(l,(0,30,60,90),(4,10.5,14.5,17))-L[...,2])*q
z=(cv2.cvtColor(L,cv2.COLOR_LAB2BGR)*255).clip(0,255).round().astype(np.uint8); cv2.imwrite(f,z); y,x=np.where(m>.5); s=(slice(max(0,y.min()-40),y.max()+40),slice(max(0,x.min()-40),x.max()+40))
cv2.imwrite(B+'.may-ve/xuong-quan.jpg',np.hstack([a[s],z[s]])); print('ok',f)
