# (chạy bằng .may-ve/venv/bin/python, gọi từ python) tròng trắng bị tô xám xanh → trắng sáng; con ngươi mất màu → vẽ lại.
# Chạy thẳng: mat_sang.py a.png b.png … [--ra=thư mục] [--soi=bang.jpg]   tự dò mặt rồi làm trắng; --soi ghi một bảng trước/sau để nhìn lại từng cặp mắt.
# trang(ảnh, [(x0,y0,x1,y1) quanh từng mắt …])   ve_mat: vẽ lại con ngươi cho mắt chỉ còn chấm đen
import sys,os; sys.path.insert(0,os.path.abspath(__file__).split('/tools/ve-anh/')[0]+'/.may-ve/mat/cv4')   # dò mặt cần opencv 4: nơi khác dùng file này thì import nó TRƯỚC cv2
import cv2,numpy as np
def trang(a,o,sang=92.):
    q=cv2.cvtColor(a.astype(np.float32)/255,cv2.COLOR_BGR2LAB); L,A,B=cv2.split(q); m=np.zeros(L.shape,np.uint8)
    for x0,y0,x1,y1 in o: m[y0:y1,x0:x1]=1
    v=((m==1)&(L>30)&(L<88)&(B<5)&(np.hypot(A,B)<19)).astype(np.uint8); n,nh,tk,_=cv2.connectedComponentsWithStats(v); v=np.isin(nh,[i for i in range(1,n) if tk[i,4]>25]).astype(np.uint8)
    w=cv2.GaussianBlur(cv2.morphologyEx(v,cv2.MORPH_CLOSE,np.ones((3,3),np.uint8)).astype(np.float32),(0,0),.6); g=np.median(L[v==1]) if v.any() else 60
    n=cv2.merge([np.clip(sang+(L-g)*.35,70,96),A*.3,B*.3]); q=q*(1-w[...,None])+n*w[...,None]; return (cv2.cvtColor(q.astype(np.float32),cv2.COLOR_LAB2BGR)*255).clip(0,255).round().astype(np.uint8)
def ve_mat(a,ds,mau=(50,135,222)):   # mắt máy vẽ quên con ngươi, chỉ còn chấm đen: [(hộp mắt x0,y0,x1,y1, tâm x,y, bán kính ngang, dọc) …]. Chỉ vẽ trong lòng mắt, mi mắt vẫn che như cũ
    Z=6; r=a.copy()
    for x0,y0,x1,y1,cx,cy,rx,ry in ds:
        x0,y0,x1,y1=x0-4,y0-4,x1+4,y1+4; c=cv2.resize(r[y0:y1,x0:x1],None,fx=Z,fy=Z,interpolation=cv2.INTER_CUBIC); q=cv2.cvtColor(c.astype(np.float32)/255,cv2.COLOR_BGR2LAB); L,A,B=cv2.split(q)
        v=((L>34)&(L<97)&(B<5)&(np.hypot(A,B)<17)).astype(np.uint8); v=cv2.morphologyEx(v,cv2.MORPH_OPEN,np.ones((9,9),np.uint8)); n,nh,tk,_=cv2.connectedComponentsWithStats(v)
        if n<2: print('không thấy lòng mắt',x0,y0); continue
        v=(nh==1+int(np.argmax(tk[1:,4]))).astype(np.uint8); con=cv2.findContours(v,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE)[0]; tr=np.zeros_like(v); cv2.drawContours(tr,con,-1,1,-1); tr=cv2.morphologyEx(tr,cv2.MORPH_CLOSE,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(61,61)))
        lo=cv2.GaussianBlur(tr.astype(np.float32),(0,0),2.)[...,None]; n_=np.empty_like(c,np.float32); n_[:]=(240,240,242); h=c.shape[0]; n_*=(.9+.1*np.clip(np.arange(h)/(h*.45),0,1))[:,None,None]
        e=lambda kx,ky,m,dx=0,dy=0: cv2.ellipse(n_,(int((cx-x0+dx)*Z),int((cy-y0+dy)*Z)),(int(rx*kx*Z),int(ry*ky*Z)),0,0,360,m,-1,cv2.LINE_AA)
        d=tuple(x*.38 for x in mau); e(1,1,d); e(.86,.88,tuple(x*.82 for x in mau)); e(.66,.6,tuple(min(255,x*1.12) for x in mau),0,ry*.25); e(.4,.44,(26,20,22)); e(.2,.2,(252,252,252),-rx*.3,-ry*.34)
        c=c*(1-lo)+n_*lo; r[y0:y1,x0:x1]=cv2.resize(c.clip(0,255).astype(np.uint8),(x1-x0,y1-y0),interpolation=cv2.INTER_AREA)
    return r
def _la_trong(L,A,B,o):   # mảng xám trong vùng mắt: lớn vừa, đặc, không dài ngoằng như vệt sáng trên tóc
    x0,y0,w,h=o; X0,X1,Y0,Y1=int(x0+.08*w),int(x0+.92*w),int(y0+.30*h),int(y0+.74*h); X0=max(X0,0); Y0=max(Y0,0); l,a,b=L[Y0:Y1,X0:X1],A[Y0:Y1,X0:X1],B[Y0:Y1,X0:X1]
    v=((l>46)&(l<87)&(b<4)&(np.hypot(a,b)<11)).astype(np.uint8); v=cv2.morphologyEx(v,cv2.MORPH_OPEN,np.ones((2,2),np.uint8)); n,nh,tk,tam=cv2.connectedComponentsWithStats(v,connectivity=4); S=w*h; giu=np.zeros_like(v)
    nguoi_=((np.hypot(a,b)>15)&(l>12)&(l<80)&(((b>18)&(a<26))|(b<-8)|(a<-8))).astype(np.uint8); gan=cv2.dilate(nguoi_,np.ones((max(3,int(w*.03))|1,)*2,np.uint8))   # kề con ngươi có màu
    for i in range(1,n):
        x,y,ww,hh,dt=tk[i]
        if not (.0006*S<dt<.022*S) or dt/(ww*hh)<.3 or ww>.3*w or hh>.2*h or x<=1 or y<=1 or x+ww>=v.shape[1]-1 or y+hh>=v.shape[0]-1: continue
        if (gan[nh==i]>0).mean()<.06: continue
        giu[nh==i]=1
    r=np.zeros(L.shape,np.uint8); r[Y0:Y1,X0:X1]=giu; return r
def tu_dong(a,sang=92.):   # (ảnh mới, [hộp mặt có sửa])
    from mau_mat import mat
    q=cv2.cvtColor(a.astype(np.float32)/255,cv2.COLOR_BGR2LAB); L,A,B=cv2.split(q); m=np.zeros(L.shape,np.uint8); hop=[]
    for o in mat(a):
        k=_la_trong(L,A,B,o)
        if k.any(): m|=k; hop.append(o)
    if not hop: return a,[]
    w=cv2.GaussianBlur(cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((3,3),np.uint8)).astype(np.float32),(0,0),.6); g=np.median(L[m==1]); n=cv2.merge([np.clip(sang+(L-g)*.35,72,96),A*.3,B*.3])
    q=q*(1-w[...,None])+n*w[...,None]; return (cv2.cvtColor(q.astype(np.float32),cv2.COLOR_LAB2BGR)*255).clip(0,255).round().astype(np.uint8),hop
if __name__=='__main__':
    f=[x for x in sys.argv[1:] if x[:2]!='--']; o=dict(x[2:].split('=',1) for x in sys.argv[1:] if x[:2]=='--'); sys.argv=sys.argv[:1]; bang=[]
    for x in f:
        a=cv2.imread(x); b,h=tu_dong(a)
        if h: cv2.imwrite(os.path.join(o['ra'],os.path.basename(x)) if 'ra' in o else x,b)
        for x0,y0,w,hh in h:
            c=[cv2.resize(i[int(y0+.25*hh):int(y0+.8*hh),max(x0,0):x0+w],(300,165)) for i in (a,b)]; c=np.vstack(c); cv2.putText(c,os.path.basename(x)[:-4],(4,20),0,.6,(0,0,255),2); bang.append(c)
        print(os.path.basename(x),len(h),'mặt')
    if bang and 'soi' in o:
        while len(bang)%6: bang.append(np.zeros_like(bang[0]))
        cv2.imwrite(o['soi'],np.vstack([np.hstack(bang[i:i+6]) for i in range(0,len(bang),6)]))
