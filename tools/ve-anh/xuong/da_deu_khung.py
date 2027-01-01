# (chạy bằng .may-ve/venv/bin/python) da_deu_khung.py <vào.png> <ra.png> [độ sáng da muốn có, mặc định 82] [x0,y0,x1,y1 chỉ làm trong ô này]
# Máy hay tô cả khuôn mặt thành mảng bóng nâu. Hàm này dò màu da trong khung rồi kéo mảng bóng về da sáng, chỗ đã sáng để yên, nên không lộ viền vá.
# Chỉ hợp khi nền KHÁC màu da (sương xanh xám, đêm xanh, trời xanh nhạt). Nền cam, nền gỗ thì khoanh ô hoặc vẽ lại với nền nhạt.
import cv2,numpy as np
def da_deu_khung(a,dich=82.,o=None):
    g=cv2.bilateralFilter(a,9,24,7); L,A,B=cv2.split(cv2.cvtColor(g.astype(np.float32)/255,cv2.COLOR_BGR2LAB)); C=np.hypot(A,B); H=np.degrees(np.arctan2(B,A))
    v=(C>9)&(C<46)&(H>2)&(H<78)&(L>34)&(L<dich+2)
    if o is not None: k=np.zeros(v.shape,bool); k[o[1]:o[3],o[0]:o[2]]=True; v&=k
    if v.sum()<600: return a
    h=np.histogram(L[v],60,(30,90))[0]; h=np.convolve(h,np.ones(5)/5,'same'); l0=float(np.linspace(30.5,89.5,60)[h.argmax()])   # mảng bóng lớn nhất trên da
    if l0>dich-3: return a
    t=(abs(L-l0)<22)&v; a0,b0=float(np.median(A[t])),float(np.median(B[t]))
    d=np.sqrt(((L-l0)/20)**2+((A-a0)/9)**2+((B-b0)/10)**2); w=np.clip(1.9-d,0,1)*v                       # càng giống màu bóng da càng kéo mạnh
    w=cv2.morphologyEx(w.astype(np.float32),cv2.MORPH_CLOSE,np.ones((3,3),np.uint8)); w=cv2.GaussianBlur(w,(0,0),.8)
    Q=cv2.cvtColor(a.astype(np.float32)/255,cv2.COLOR_BGR2LAB); q=Q.copy(); k=dich/l0
    q[...,0]=np.minimum(Q[...,0]*k,94); q[...,1]=8.5+(Q[...,1]-a0)*.7; q[...,2]=9.5+(Q[...,2]-b0)*.7
    r=Q*(1-w[...,None])+q*w[...,None]; return np.clip(cv2.cvtColor(r,cv2.COLOR_LAB2BGR)*255,0,255).round().astype(np.uint8)
if __name__=='__main__':
    import sys; x=sys.argv; cv2.imwrite(x[2],da_deu_khung(cv2.imread(x[1]),float(x[3]) if len(x)>3 else 82.,[int(i) for i in x[4].split(',')] if len(x)>4 else None))
