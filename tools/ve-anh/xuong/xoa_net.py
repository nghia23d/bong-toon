# xoa_net.py <vào.png> <ra.png> "x,y x,y …" ["đa giác 2" …] [to=15] [lan=3]
# Xoá nét mảnh (dây giày, đường may, hoa văn, vết trầy) trên mảng màu phẳng, giữ khối sáng tối: lọc trung vị trong đa giác, không cần vẽ lại.
# to = bề rộng lọc (lẻ), phải hơn 2 lần bề rộng nét cần xoá. Đa giác đừng chạm viền ngoài của vật, viền sẽ mất theo.
import sys,cv2,numpy as np
def xoa(o,P,to=15,lan=3,mem=2):
    q=o.copy()
    for _ in range(lan): q=cv2.medianBlur(q,to)
    m=np.zeros(o.shape[:2],np.uint8)
    for d in P: cv2.fillPoly(m,[np.int32(d)],255)
    f=cv2.GaussianBlur(m.astype(np.float32)/255,(0,0),mem)[...,None]
    return (o*(1-f)+q*f).round().astype(np.uint8)
if __name__=='__main__':
    v,r,*A=sys.argv[1:]; t=dict(a.split('=') for a in A if '=' in a)
    cv2.imwrite(r,xoa(cv2.imread(v),[[tuple(map(float,c.split(','))) for c in a.split()] for a in A if '=' not in a],int(t.get('to',15)),int(t.get('lan',3))))
