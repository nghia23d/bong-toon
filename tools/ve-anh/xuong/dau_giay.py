# Vẽ dấu giày lõm trên bùn bằng tính toán (máy vẽ hay vẽ thành chiếc giày thật): bản đồ độ sâu → đánh sáng từ góc trái trên → đậm nhạt từng nấc như tranh anime.
# ham(W,H, dau=[(cx,cy,dài,góc,trái?,độ rõ)], keo=[...]) trả ảnh BGR
import cv2,numpy as np
SS=2
def de(L,trai=False):
    """mặt nạ một đế: trả (đế, gai nổi, chữ X) trong khung L×L, mũi giày lên trên"""
    h=L; w=int(L*0.62); z=lambda: np.zeros((h,w),np.uint8)
    # nửa trước, eo, gót: ghép elip rồi làm tròn
    d=z(); cx=w/2
    cv2.ellipse(d,(int(cx+w*.02),int(h*.29)),(int(w*.355),int(h*.265)),0,0,360,255,-1)
    cv2.fillPoly(d,[np.array([[cx-w*.335,h*.30],[cx+w*.375,h*.30],[cx+w*.24,h*.66],[cx-w*.24,h*.66]],np.int32)],255)
    cv2.ellipse(d,(int(cx),int(h*.80)),(int(w*.265),int(h*.165)),0,0,360,255,-1)
    cv2.rectangle(d,(int(cx-w*.235),int(h*.60)),(int(cx+w*.235),int(h*.82)),255,-1)
    d=cv2.GaussianBlur(d,(0,0),h*.02); d=(d>127).astype(np.uint8)*255
    trong=cv2.erode(d,np.ones((3,3),np.uint8),iterations=int(h*.05))
    vien=cv2.subtract(cv2.erode(d,np.ones((3,3),np.uint8),iterations=int(h*.012)),trong)
    # khấc gai: tia cắt vành đế
    g=z(); n=46
    yy,xx=np.mgrid[0:h,0:w].astype(np.float32)
    dist=cv2.distanceTransform(255-trong,cv2.DIST_L2,5)
    a=np.arctan2(yy-h*.46,(xx-cx)*1.9)
    g[(np.cos(a*n)>0.05)&(vien>0)]=255
    # khe trước gót
    khe=z(); cv2.rectangle(khe,(0,int(h*.645)),(w,int(h*.672)),255,-1); khe=cv2.bitwise_and(khe,d)
    # chữ X to giữa đế
    x=z(); t=int(h*.042); y0,y1=h*.155,h*.555; x0,x1=cx-w*.19,cx+w*.21
    cv2.line(x,(int(x0),int(y0)),(int(x1),int(y1)),255,t,cv2.LINE_AA); cv2.line(x,(int(x1),int(y0)),(int(x0),int(y1)),255,t,cv2.LINE_AA)
    o=[d,g,khe,x]
    return [cv2.flip(i,1) for i in o] if trai else o
def dan(nen,m,cx,cy,goc,cao=1.0):
    h,w=m.shape; M=cv2.getRotationMatrix2D((w/2,h/2),-goc,1); M[0,2]+=cx-w/2; M[1,2]+=cy-h/2
    return np.maximum(nen,cv2.warpAffine(m,M,(nen.shape[1],nen.shape[0]),flags=cv2.INTER_LINEAR).astype(np.float32)/255*cao)
def nhieu(h,w,sc,seed):
    r=np.random.default_rng(seed); n=r.standard_normal((max(3,int(h/sc)),max(3,int(w/sc)))).astype(np.float32); return cv2.resize(n,(w,h),interpolation=cv2.INTER_CUBIC)
def ve(W,H,dau,keo=(),hat=7,anh_sang=(-.62,-.62),mau=None,tam=(.30,.22),toi=.55):
    w,h=W*SS,H*SS; z=np.zeros((h,w),np.float32)
    D,G,K,X=z.copy(),z.copy(),z.copy(),z.copy(); R=z.copy()
    for cx,cy,L,goc,trai,ro in dau:
        a,b,c,d=de(int(L*SS),trai)
        D=dan(D,a,cx*SS,cy*SS,goc,ro); G=dan(G,b,cx*SS,cy*SS,goc,ro); K=dan(K,c,cx*SS,cy*SS,goc,ro); X=dan(X,d,cx*SS,cy*SS,goc,ro)
    kk=z.copy()
    for pts,be in keo:
        p=np.array(pts,np.float32)*SS; cv2.polylines(kk,[p.astype(np.int32)],False,1.0,int(be*SS),cv2.LINE_AA)
    u=lambda m,s: cv2.GaussianBlur(m,(0,0),s*SS)
    sau=np.maximum(D,kk*.85)
    # mép bùn dồn lên quanh dấu
    mep=np.clip(u(sau,9)*2.1,0,1)*(1-u(sau,1.5)); mep*=1+.35*nhieu(h,w,46*SS,hat)
    cao=-40*u(sau,2.6)+13*u(G,1.3)*(1-u(X,2))+10*u(K,1.6)+24*u(X,2.4)+13*u(mep,3.2)
    cao+=u(nhieu(h,w,120*SS,hat+1)*3.2+nhieu(h,w,40*SS,hat+2)*.45,4)*(1-.6*u(D,3))
    soc=cv2.resize(np.random.default_rng(hat+9).standard_normal((5,max(4,w//(9*SS)))).astype(np.float32),(w,h),interpolation=cv2.INTER_CUBIC); cao+=u(kk*(1-D),5)*soc*3.2  # sọc dọc trong rãnh kéo lê
    cao*=SS
    gx=cv2.Sobel(cao,cv2.CV_32F,1,0,ksize=3)/8; gy=cv2.Sobel(cao,cv2.CV_32F,0,1,ksize=3)/8
    n=np.sqrt(gx*gx+gy*gy+1); lx,ly=anh_sang; lz=np.sqrt(max(0,1-lx*lx-ly*ly))
    # hướng tới đèn (trái trên): pháp tuyến = (-gx,-gy,1)
    s=(-gx*lx-gy*ly+lz)/n
    # bóng đổ của mép xuống lòng dấu
    bong=z.copy(); hm=u(cao,.6)
    for i in range(1,22): 
        dx,dy=int(round(-lx*i*2.2*SS)),int(round(-ly*i*2.2*SS)); M=np.float32([[1,0,dx],[0,1,dy]])
        bong=np.maximum(bong,(cv2.warpAffine(hm,M,(w,h),borderMode=cv2.BORDER_REPLICATE)-hm-i*1.7*SS)>0)
    bong=u(bong.astype(np.float32),.8)
    yy,xx=np.mgrid[0:h,0:w].astype(np.float32); r=np.hypot((xx/w-tam[0])/.95,(yy/h-tam[1])/.95)
    den=np.clip(1.12-r*toi*1.5,0,1)
    v=np.clip((s-.18)/.82,0,1)*(1-.62*bong)*(1-(.20*u(D,2)+.26*u(kk*(1-D),4))*(1-u(X,1)))+.20*u(X,1)*(1-bong*.5)
    # nấc màu kiểu tranh anime
    moc=np.array([0,.30,.36,.62,.68,.90,.95,1.01],np.float32); gt=np.array([.10,.13,.36,.42,.60,.66,.92,1.0],np.float32)
    q=np.interp(v,moc,gt)
    mau=mau if mau is not None else np.array([[58,40,52],[62,58,92],[78,88,138],[118,142,196],[170,208,248]],np.float32) # BGR tối→sáng
    k=np.clip(q*(.40+1.08*den),0,1)*(len(mau)-1); i0=np.clip(np.floor(k).astype(int),0,len(mau)-2); t=(k-i0)[...,None]
    o=mau[i0]*(1-t)+mau[i0+1]*t
    # nét viền tím nâu quanh dấu và chữ X
    def net(m,be): e=(m>.5).astype(np.uint8); return u((cv2.dilate(e,np.ones((3,3),np.uint8),iterations=be)-e).astype(np.float32),.5)
    l=np.clip(net(sau,SS)*.85+net(X,SS)*.8+net(G,1)*.35,0,1)[...,None]
    o=o*(1-l)+np.array([48,32,44],np.float32)*l
    # đốm ướt lấp lánh
    n2=u(nhieu(h,w,9*SS,hat+5),1); am=((n2>2.35)&(sau<.1)&(mep<.2)&(den>.55)).astype(np.float32); am=u(am,.7)[...,None]*.55
    o=o*(1-am)+np.array([205,228,250],np.float32)*am
    return cv2.resize(np.clip(o,0,255).astype(np.uint8),(W,H),interpolation=cv2.INTER_AREA)
def ti_le(L,trai=False,hat=7,anh_sang=(-.62,-.62)):
    """một dấu giày nhìn thẳng từ trên, dài L: trả (tỉ lệ sáng tối so với bùn phẳng, nét viền, mặt nạ) để in lên bùn của tranh có sẵn"""
    le=int(L*.10); D,G,K,X=[cv2.copyMakeBorder(i,le,le,le,le,cv2.BORDER_CONSTANT,value=0).astype(np.float32)/255 for i in de(L,trai)]
    k=L/820.; u=lambda m,s: cv2.GaussianBlur(m,(0,0),max(.5,s*k))
    mep=np.clip(u(D,9)*2.1,0,1)*(1-u(D,1.5))
    cao=(-40*u(D,2.6)+13*u(G,1.3)*(1-u(X,2))+10*u(K,1.6)+24*u(X,2.4)+13*u(mep,3.2))*k
    gx=cv2.Sobel(cao,cv2.CV_32F,1,0,ksize=3)/8; gy=cv2.Sobel(cao,cv2.CV_32F,0,1,ksize=3)/8
    lx,ly=anh_sang; lz=np.sqrt(max(0,1-lx*lx-ly*ly)); s=(-gx*lx-gy*ly+lz)/np.sqrt(gx*gx+gy*gy+1)
    h,w=D.shape; bong=np.zeros_like(D)
    for i in range(1,22):
        M=np.float32([[1,0,-lx*i*2.2*k],[0,1,-ly*i*2.2*k]]); bong=np.maximum(bong,((cv2.warpAffine(cao,M,(w,h),borderMode=cv2.BORDER_REPLICATE)-cao-i*1.7*k)>0).astype(np.float32))
    bong=u(bong,.8); r=np.interp(s/lz,[0,.55,.8,1,1.25,1.6],[.38,.55,.8,1,1.45,1.75])*(1-.5*bong)*(1-.30*u(D,2)*(1-u(X,1)))*(1+.55*u(X,1)*(1-bong*.6))
    e=lambda m: u((cv2.dilate((m>.5).astype(np.uint8),np.ones((3,3),np.uint8),iterations=max(1,int(1.6*k)))-(m>.5)).astype(np.float32),.6)
    return r.astype(np.float32),np.clip(e(D)*.7+e(X)*.6,0,1),np.clip(u(np.maximum(D,mep),4)*3,0,1)
def in_len(a,cac,hat=7,anh_sang=(-.62,-.62),nen=None):
    """a: tranh BGR; cac: [(4 góc trên tranh: mũi-trái, mũi-phải, gót-phải, gót-trái), trái?, độ rõ 0..1]. In dấu giày theo phối cảnh 4 góc đó"""
    a=a.astype(np.float32); H,W=a.shape[:2]
    for g,trai,ro in cac:
        r,l,m=ti_le(700,trai,hat,anh_sang); h,w=r.shape
        M=cv2.getPerspectiveTransform(np.float32([[0,0],[w,0],[w,h],[0,h]]),np.float32(g)); f=lambda x,b: cv2.warpPerspective(x,M,(W,H),flags=cv2.INTER_AREA,borderValue=b)
        r,l,m=f(r,1.),f(l,0.),f(m,0.); m=(m*ro)[...,None]; r=r[...,None]; b=a if nen is None else a*(1-m)+np.array(nen,np.float32)*m
        c=np.where(r<=1,b*r,b+(np.array([165,205,245],np.float32)-b)*np.clip((r-1)*.9,0,1)); c=c*(1-.8*l[...,None])+np.array([44,30,42],np.float32)*.8*l[...,None]
        a=a*(1-m)+c*m
    return a.clip(0,255).astype(np.uint8)
