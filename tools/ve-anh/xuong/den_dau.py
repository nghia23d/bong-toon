# den_dau.py: cây đèn dầu nhà Hến (manh mối chương 6, 8), cắt từ khung 06:17 để chương nào cũng y một cây.
#   dat(nen, x, y, cao, sang=1., bong=True) → ảnh nền có đèn; x = tâm đáy, y = mép dưới đáy, cao = chiều cao đèn (px)
#   chạy thẳng `den_dau.py <ảnh 06:17 thô>` để cắt lại props/den-dau.png
import cv2,numpy as np,os,sys
B=os.path.abspath(__file__).split('/tools/ve-anh/')[0]+'/'; P=B+'truyen/chay-truoc-bien/props/den-dau.png'
_=lambda q:np.array([[380+(x-565)/1.267,380+y/1.267] for x,y in q])
THAN=_([(825,75),(868,75),(866,108),(893,112),(890,158),(975,190),(925,215),(920,262),(912,266),(911,470),(925,530),(958,565),(985,605),(997,660),(988,722),(962,768),(938,797),(915,832),(905,858),(965,872),(967,934),(1000,962),(996,990),(940,1007),(840,1012),(740,1005),(681,986),(680,965),(714,935),(713,876),(790,858),(768,830),(738,797),(700,748),(682,692),(685,640),(716,592),(752,548),(772,500),(778,440),(776,266),(762,262),(755,215),(720,185),(805,160),(798,112),(825,105)])
KINH=_([(776,266),(912,266),(911,470),(925,530),(958,565),(985,605),(997,660),(988,722),(962,768),(938,795),(880,800),(890,750),(908,738),(905,735),(862,732),(858,722),(822,722),(820,732),(775,738),(795,750),(800,800),(738,795),(700,748),(682,692),(685,640),(716,592),(752,548),(772,500),(778,440)])
def _cong(q,n=3):
    for _i in range(n): q=np.vstack([q[:1]]+[np.vstack([.75*a+.25*b,.25*a+.75*b]) for a,b in zip(q[:-1],q[1:])]+[q[-1:]])
    return q
PHAI,TRAI=_cong(KINH[1:10]),_cong(KINH[20:]); COC=KINH[9:21]; KINH=np.vstack([KINH[:1],PHAI,KINH[10:20],TRAI])
def _mat(q,s,h,w):
    m=np.zeros((h*4,w*4),np.uint8); cv2.fillPoly(m,[(q*4).astype(np.int32)],255); m=cv2.resize(m,(w,h),interpolation=cv2.INTER_AREA).astype(np.float32)/255; return cv2.GaussianBlur(m,(0,0),s) if s else m
def cat(f):
    a=cv2.imread(f).astype(np.float32); h,w=a.shape[:2]; L=cv2.cvtColor(a/255,cv2.COLOR_BGR2LAB); k=_mat(KINH,.5,h,w); t=_mat(THAN,.5,h,w); t[_([(0,264)])[0,1].astype(int):_([(0,797)])[0,1].astype(int)]=0; t=np.maximum(np.maximum(t,_mat(COC,.5,h,w)),k)
    fx,fy=_([(840,680)])[0]; Y,X=np.mgrid[:h,:w]; d=np.hypot((X-fx)/95,(Y-fy)/120)
    lua=_mat(_([(840,522),(858,590),(882,650),(882,690),(866,718),(818,718),(800,690),(800,650),(826,590)]),1.2,h,w)
    loe=np.clip((L[...,0]-84)/8,0,1)*(Y<fy+20)*np.clip((L[...,0]-60)/20,0,1); loe[(X>fx+45)&(Y>fy)]=0
    hao=np.exp(-d**2*1.1)
    giu=np.maximum(lua,loe); al=np.maximum(giu,.16+.5*hao); mau=np.array([70,130,205],np.float32)*(.45+.55*hao[...,None])+np.array([10,30,50],np.float32)*hao[...,None]
    c=a*(1-k[...,None])+k[...,None]*(a*giu[...,None]+mau*(1-giu[...,None])); A=t*(1-k)+k*al
    vien=np.zeros((h*4,w*4),np.uint8); cv2.polylines(vien,[(PHAI*4).astype(np.int32)],False,255,11,cv2.LINE_AA); cv2.polylines(vien,[(TRAI*4).astype(np.int32)],False,255,11,cv2.LINE_AA); vien=cv2.resize(vien,(w,h),interpolation=cv2.INTER_AREA).astype(np.float32)[...,None]/255
    c=c*(1-vien)+np.array([22,20,34])*vien; A=np.maximum(A,vien[...,0])
    x0,y0=THAN.min(0).astype(int)-3; x1,y1=THAN.max(0).astype(int)+4; r=np.dstack([c,A*255])[y0:y1,x0:x1].clip(0,255).astype(np.uint8); cv2.imwrite(P,r); return r
def dat(nen,x,y,cao,sang=1.,bong=True):
    d=cv2.imread(P,-1).astype(np.float32); s=cao/d.shape[0]; h,w=nen.shape[:2]; dw=d.shape[1]*s
    M=np.float32([[s,0,x-dw/2],[0,s,y-cao]]); p=d.copy(); p[...,:3]*=p[...,3:]/255
    v=cv2.warpAffine(p,M,(w,h),flags=cv2.INTER_AREA if s<1 else cv2.INTER_CUBIC); o=nen.astype(np.float32); Y,X=np.mgrid[:h,:w]
    if bong: e=np.hypot((X-x-dw*.12)/(dw*.62),(Y-y+cao*.028)/(cao*.06)); o*=1-.6*np.clip(1.25-e,0,1)[...,None]
    hq=np.exp(-(np.hypot(X-x,Y-(y-cao*.36))/(cao*.62))**2)[...,None]*sang; o=255-(255-o)*(1-hq*np.array([.10,.22,.36]))
    k=v[...,3:]/255; return (o*(1-k)+v[...,:3]).clip(0,255).astype(np.uint8)
if __name__=='__main__': r=cat(sys.argv[1]); print(P,r.shape)
