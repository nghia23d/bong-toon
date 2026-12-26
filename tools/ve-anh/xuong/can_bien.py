# can_bien.py <tranh.png> <ra.png> <y chân trời> [vùng được đổi …] [-vùng chừa ra …]   vùng = ô x0,y0,x1,y1 hoặc đa giác x,y/x,y/x,y…
# Áo xanh, tóc đen cũng là 'xanh': luôn khoanh vùng nền, đừng để cả bức.
# Đổi dải nước biển ban đêm ở nền (xanh, dưới chân trời) thành đáy biển khô nâu tối; mép trên mờ dần vào chân trời. Người, đèn, thuyền giữ nguyên.
import sys,cv2,numpy as np
def can(a,y0,hop=(),chua=(),nguong=-2.):
    H,W=a.shape[:2]; l=cv2.cvtColor(a.astype(np.float32)/255,cv2.COLOR_BGR2LAB); m=np.zeros((H,W),np.uint8)
    def to(h,v):
        P=h if not isinstance(h[0],int) else [(h[0],h[1]),(h[2],h[1]),(h[2],h[3]),(h[0],h[3])]; cv2.fillPoly(m,[np.array(P,np.int32)],v)
    for h in (hop or [(0,y0,W,H)]): to(h,1)
    for h in chua: to(h,0)
    m[:y0]=0
    x=((l[...,2]<nguong)&(l[...,1]<7)&(l[...,0]<62)&(m>0)).astype(np.uint8)
    x=cv2.morphologyEx(x,cv2.MORPH_OPEN,np.ones((3,3),np.uint8)); n,lab,st,_=cv2.connectedComponentsWithStats(x)
    lon=np.isin(lab,[i for i in range(1,n) if st[i,4]>400]).astype(np.uint8)
    # nét sáng, vệt đèn nằm lọt trong mặt nước cũng thành đất
    kin=cv2.morphologyEx(lon,cv2.MORPH_CLOSE,np.ones((9,9),np.uint8))&m
    q=cv2.GaussianBlur(kin.astype(np.float32),(0,0),.9); y=np.arange(H)[:,None]; u=np.clip((y-y0)/70.,0,1)**.7
    L=np.minimum(l[...,0],46); L=11+.42*L; g=np.median(l[max(y0-26,0):max(y0-6,1)][(l[max(y0-26,0):max(y0-6,1),:,2]<0)],0) if y0>30 else np.array([12,0,-8.]); g=np.array([min(g[0],20),0,-3.])
    for k,(d,v) in enumerate(((L,None),(np.full((H,W),4.5,np.float32),None),(np.full((H,W),7.,np.float32),None))): l[...,k]=l[...,k]*(1-q)+(g[k]*(1-u)+d*u)*q
    return (cv2.cvtColor(l.astype(np.float32),cv2.COLOR_LAB2BGR)*255).clip(0,255).round().astype(np.uint8)
if __name__=='__main__':
    v,r,y,*o=sys.argv[1:]; t=lambda s:tuple(int(x) for x in s.split(',')); p=lambda s:[t(x) for x in s.split('/')] if '/' in s else t(s)
    cv2.imwrite(r,can(cv2.imread(v),int(y),[p(s) for s in o if s[0]!='-'],[p(s[1:]) for s in o if s[0]=='-'])); print('cạn',r)
