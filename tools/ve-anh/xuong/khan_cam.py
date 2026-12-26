# (chạy bằng .may-ve/venv/bin/python) khăn Hến ngả vàng mù tạt → cam đất như phần lớn các khung (góc màu 49): khan_cam.py <ch:khung> "x0,y0,x1,y1" …
# ô chữ nhật khoanh quanh khăn; chỉ đổi chỗ cam đậm, da và áo kem không bị. Ghi thẳng out/, bản cũ ở .may-ve/ve-lai/truoc-khan; --lai để làm lại từ bản cũ
import sys,os,shutil,cv2,numpy as np
B=os.path.abspath(__file__).split('/tools/ve-anh/')[0]+'/'; t,*P=sys.argv[1:]; c,k=t.split(':'); f=f'{B}truyen/chay-truoc-bien/chapters/ch{int(c):02d}/out/{k}.png'; g=f'{B}.may-ve/ve-lai/truoc-khan/ch{int(c):02d}-{k}.png'; os.makedirs(os.path.dirname(g),exist_ok=True)
if '--lai' in P: P.remove('--lai'); shutil.copy(g,f)
else: shutil.copy(f,g)
l=cv2.cvtColor(cv2.imread(f).astype(np.float32)/255,cv2.COLOR_BGR2LAB); L,A,C=[l[...,i].copy() for i in range(3)]; z=np.zeros(L.shape,np.float32)
for p in P: x0,y0,x1,y1=[int(v) for v in p.split(',')]; z[y0:y1,x0:x1]=1
c=np.hypot(A,C); h=np.degrees(np.arctan2(C,A)); s=np.clip((c-22)/6,0,1)*np.clip((h-30)/8,0,1)*np.clip((74-h)/6,0,1)*z; s=cv2.GaussianBlur(cv2.medianBlur(s,5),(0,0),.8)
m=s>.8; d=49-np.median(h[m]); print(f, 'góc', round(float(np.median(h[m]))), '→ 49')
r=np.radians(h+d*s); l[...,1]=c*np.cos(r); l[...,2]=c*np.sin(r); l[...,0]=L-np.clip(L-30,0,None)*.05*s*(d<-3)
cv2.imwrite(f,(cv2.cvtColor(l,cv2.COLOR_LAB2BGR)*255).clip(0,255).round().astype(np.uint8))
