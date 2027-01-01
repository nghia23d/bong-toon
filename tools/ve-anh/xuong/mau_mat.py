# (chạy bằng .may-ve/venv/bin/python) mắt Hến về đúng xanh lá: mau_mat.py ch:khung[:thứ tự mặt hoặc @trái,trên,rộng,cao] …  (ghi thẳng out/, bản cũ ở .may-ve/ve-lai/truoc-mat)
import sys,os,shutil,hashlib; B=os.path.abspath(__file__).split('/tools/ve-anh/')[0]+'/'; sys.path.insert(0,B+'.may-ve/mat/cv4'); import cv2,numpy as np
# cv4 = opencv 4 (bản 5 bỏ CascadeClassifier) cài bằng uv pip install --target; anime.xml = lbpcascade_animeface
C=cv2.CascadeClassifier(B+'.may-ve/mat/anime.xml'); Z=[]
def mat(a):  # các hộp mặt [x,y,w,h]
    g=cv2.cvtColor(a,cv2.COLOR_BGR2GRAY); r=[]
    for h in (cv2.equalizeHist(g),cv2.createCLAHE(3,(8,8)).apply(g)): r+=[tuple(map(int,q)) for q in C.detectMultiScale(h,1.05,4,minSize=(60,60))]
    k=[]
    for q in sorted(r,key=lambda q:-q[2]):
        if all(max(0,min(q[0]+q[2],p[0]+p[2])-max(q[0],p[0]))*max(0,min(q[1]+q[3],p[1]+p[3])-max(q[1],p[1]))<.3*q[2]*q[3] for p in k): k.append(q)
    return k

def lab(o): return cv2.cvtColor(np.clip(o,0,255).astype(np.float32)/255,cv2.COLOR_BGR2Lab)
def bgr(L): return cv2.cvtColor(L.astype(np.float32),cv2.COLOR_Lab2BGR)*255
for t in sys.argv[1:] if __name__=='__main__' else []:
    c,k,*i=t.split(':'); c=int(c); f=f'{B}truyen/chay-truoc-bien/chapters/ch{c:02d}/out/{k}.png'; d=f'{B}.may-ve/ve-lai/truoc-mat/ch{c:02d}'; os.makedirs(d,exist_ok=True); g0=f'{d}/{k}.png'
    dau=g0+'.md5'; md=lambda p: hashlib.md5(open(p,'rb').read()).hexdigest()
    if not os.path.exists(g0) or not os.path.exists(dau) or open(dau).read()!=md(f): shutil.copy(f,g0) # khung vừa dựng lại thì lấy bản mới làm gốc
    a=cv2.imread(g0); H,W=a.shape[:2]
    if i and i[0][0]=='@': x,y,w,h=map(float,i[0][1:].split(',')); y,h=y-.25*h/.43,h/.43 # mặt nghiêng, máy không nhận ra: @trái,trên,rộng,cao của vùng hai mắt
    else: x,y,w,h=[m for m in mat(a) if m[2]>=60][int(i[0]) if i else 0]
    x0,x1,y0,y1=max(0,int(x)),min(W,int(x+w)),max(0,int(y+.25*h)),min(H,int(y+.68*h)); o=a[y0:y1,x0:x1].astype(np.float32); L=lab(o); l,A,b=L[...,0],L[...,1],L[...,2]
    m=((b-A>3.2)&(A<7)&(l>13)&(l<80)&(np.hypot(A,b)>3.5)).astype(np.uint8); r=max(1,int(w*.012)); m=cv2.morphologyEx(m,cv2.MORPH_OPEN,cv2.getStructuringElement(2,(r+1,r+1))); m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,cv2.getStructuringElement(2,(4*r+1,4*r+1)))
    n,lb,st,_=cv2.connectedComponentsWithStats(m); K=np.zeros_like(m); S=w*w
    for j in sorted(range(1,n),key=lambda j:-st[j,4])[:2]:
        if st[j,4]>S*.0015 and st[j,2]<w*.3: K[lb==j]=1
    e=cv2.GaussianBlur(cv2.dilate(K,np.ones((3,3),np.uint8)).astype(np.float32),(0,0),max(.6,r*.6)); q=e*np.clip((l-10)/10,0,1)*np.clip((82-l)/8,0,1)*np.clip((9-A)/3,0,1)
    L[...,1]+=(np.interp(l,[10,30,60,78],[-7,-15,-21,-14])-A)*q; L[...,2]+=(np.interp(l,[10,30,60,78],[4,9,16,14])-b)*q; z=a.astype(np.float32); z[y0:y1,x0:x1]=bgr(L); z=z.clip(0,255).round().astype(np.uint8); cv2.imwrite(f,z); open(dau,'w').write(md(f))
    u=np.hstack([cv2.resize(v[y0:y1,x0:x1],(420,int(420*(y1-y0)/(x1-x0)))) for v in (a,z)]); u=cv2.copyMakeBorder(u,0,max(0,190-u.shape[0]),0,8,cv2.BORDER_CONSTANT)[:190]; cv2.putText(u,t+f' {int(K.sum())}',(4,184),0,.55,(0,255,255),1,cv2.LINE_AA); Z.append(u)
if len(Z)%2: Z.append(np.zeros_like(Z[0]))
if Z: cv2.imwrite(B+'.may-ve/xuong-mat.jpg',np.vstack([np.hstack(Z[i:i+2]) for i in range(0,len(Z),2)]))
