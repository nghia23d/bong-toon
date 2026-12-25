# (chạy bằng .may-ve/venv/bin/python) ca_buc.py <mẫu màu.png> <bản klein.png> <ra.png> ["x0,y0,x1,y1" …]
# Lấy CẢ bức klein (nét liền, không lộ đường ghép) rồi kéo sáng tối và sắc về như bức mẫu. Dùng khi klein sửa chỗ lớn (vật nền to, cả bộ áo);
# sửa chỗ nhỏ thì dùng dan_sua.py. Ô x0,y0,x1,y1: chỉ so màu ở vùng hai bức vẽ giống nhau; bỏ trống thì so cả tranh.
# Thêm chữ net ở cuối thay cho ô: hai bức cùng hình, chỉ lấy nét sắc của bản klein, màu từng chỗ vẫn của bức mẫu (phóng to một góc tranh cũ).
import sys,cv2,numpy as np
def ca_buc(a,b,o=()):
    if a.shape!=b.shape: b=cv2.resize(b,(a.shape[1],a.shape[0]),interpolation=cv2.INTER_LANCZOS4)
    f=lambda x:cv2.cvtColor(x.astype(np.float32)/255,cv2.COLOR_BGR2LAB); a,b=f(a),f(b); m=np.zeros(a.shape[:2],bool)
    for x0,y0,x1,y1 in o or [(0,0,a.shape[1],a.shape[0])]: m[y0:y1,x0:x1]=1
    A,C=a[m],b[m]; q=np.linspace(1,99,33); pa,pb=np.percentile(A[:,0],q),np.percentile(C[:,0],q)+np.arange(33)*1e-4; L=b[...,0]; r=b.copy()
    r[...,0]=np.where(L>pb[-1],pa[-1]+(L-pb[-1])*np.clip((100-pa[-1])/max(100-pb[-1],1),0,1),np.interp(L,pb,pa))
    nac=[np.percentile(X[:,0],np.arange(0,101,10)) for X in(A,C)]; giua=np.percentile(C[:,0],np.arange(5,100,10))+np.arange(10)*1e-4
    for t in(1,2):   # sắc: so trung bình từng bậc sáng, vùng rất sáng ít kéo hơn
        d=[A[(A[:,0]>=nac[0][i])&(A[:,0]<=nac[0][i+1]),t].mean()-C[(C[:,0]>=nac[1][i])&(C[:,0]<=nac[1][i+1]),t].mean() for i in range(10)]
        r[...,t]+=np.interp(L,giua,np.convolve(np.pad(d,1,'edge'),np.ones(3)/3,'valid'))*np.clip((100-L)/25,.3,1)
    r=(cv2.cvtColor(r.astype(np.float32),cv2.COLOR_LAB2BGR)*255).clip(0,255).round().astype(np.uint8); return cv2.addWeighted(r,1.2,cv2.GaussianBlur(r,(0,0),1.),-.2,0)
def theo_net(a,b,r=10,eps=4e-4):   # hai bức cùng hình: lấy nét của b (klein vẽ lại cho sắc), lấy màu của a tại từng chỗ (lọc theo dẫn màu)
    b=cv2.resize(b,(a.shape[1],a.shape[0]),interpolation=cv2.INTER_LANCZOS4) if a.shape!=b.shape else b
    f=lambda x:cv2.cvtColor(x.astype(np.float32)/255,cv2.COLOR_BGR2LAB)/100; I,p=f(b).astype(np.float64),f(a).astype(np.float64); B=lambda x:cv2.blur(x,(2*r+1,2*r+1),borderType=cv2.BORDER_REFLECT_101)
    mI,mp=B(I),B(p); S=np.stack([B(I[...,i]*I[...,j])-mI[...,i]*mI[...,j] for i in range(3) for j in range(3)],-1).reshape(*a.shape[:2],3,3)+np.eye(3)*eps
    c=np.stack([B(I[...,i]*p[...,k])-mI[...,i]*mp[...,k] for i in range(3) for k in range(3)],-1).reshape(*a.shape[:2],3,3); A=np.linalg.solve(S,c); d=mp-np.einsum('...i,...ik->...k',mI,A)
    A=np.stack([B(A[...,i,k]) for i in range(3) for k in range(3)],-1).reshape(*a.shape[:2],3,3); o=np.einsum('...i,...ik->...k',I,A)+B(d); return (cv2.cvtColor((o*100).astype(np.float32),cv2.COLOR_LAB2BGR)*255).clip(0,255).round().astype(np.uint8)
if __name__=='__main__':
    g,k,ra,*o=sys.argv[1:]
    if o==['net']: cv2.imwrite(ra,theo_net(cv2.imread(g),cv2.imread(k)))
    else: cv2.imwrite(ra,ca_buc(cv2.imread(g),cv2.imread(k),[tuple(int(v) for v in x.split(',')) for x in o]))
