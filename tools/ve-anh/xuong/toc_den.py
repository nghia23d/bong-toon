# (chạy bằng .may-ve/venv/bin/python) tóc Hến nâu quá → đen hơi ấm như phần lớn các khung: toc_den.py <ch:khung hoặc file.png> "x,y x,y …" ["đa giác 2" …]
# đa giác khoanh rộng quanh tóc, tự bỏ da (sáng, hồng), khăn cam, áo kem, nền xanh; thêm dấu - đầu đa giác để chừa ra (vành tai, mắt). Ghi thẳng out/, bản cũ ở .may-ve/ve-lai/truoc-toc
import sys,os,shutil,cv2,numpy as np
def toc(a,P,L0=66):   # L0: chỗ sáng hơn mức này coi là da/áo
    l=cv2.cvtColor(a.astype(np.float32)/255,cv2.COLOR_BGR2LAB); L,A,C=[l[...,i].copy() for i in range(3)]; z=np.zeros(L.shape,np.uint8)
    for p,v in P: cv2.fillPoly(z,[np.int32(p)],v)
    z=cv2.GaussianBlur(z.astype(np.float32),(0,0),2); s=np.clip((L0-L)/8,0,1)*np.clip((25-A)/5,0,1)*np.clip((34-C)/6,0,1)*np.clip((A+C+4)/5,0,1)*z
    l[...,0]=L-np.clip(L-14,0,None)*.42*s; l[...,1]=A+(3-A)*s*.9; l[...,2]=C+(1-C)*s*.9
    return (cv2.cvtColor(l,cv2.COLOR_LAB2BGR)*255).clip(0,255).round().astype(np.uint8)
if __name__=='__main__':
    B=os.path.abspath(__file__).split('/tools/ve-anh/')[0]+'/'; t,*P=sys.argv[1:]
    if os.path.exists(t): f=t; g=t[:-4]+'-truoc-toc.png'
    else: c,k=t.split(':'); f=f'{B}truyen/chay-truoc-bien/chapters/ch{int(c):02d}/out/{k}.png'; g=f'{B}.may-ve/ve-lai/truoc-toc/ch{int(c):02d}-{k}.png'; os.makedirs(os.path.dirname(g),exist_ok=True)
    if '--lai' in P: P.remove('--lai'); shutil.copy(g,f) # làm lại từ bản cũ
    else: shutil.copy(f,g)
    cv2.imwrite(f,toc(cv2.imread(f),[([tuple(float(v) for v in q.split(',')) for q in p.lstrip('-').split()],int(p[0]!='-')) for p in P])); print(f)
