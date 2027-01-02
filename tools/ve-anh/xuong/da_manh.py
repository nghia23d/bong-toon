# da_manh.py <vào> <ra> [đích L=84]: mặt ngược sáng ra nâu sẫm thì kéo thành da sáng, giữ nét và nước mắt (.may-ve/venv/bin/python).
# Khác da_lut (kéo cả truyện theo một mức): cái này cho từng khung cận mặt, da trong bóng tối tới L 30 vẫn nhận ra. Nền và áo ngả nâu thì xem lại bằng mắt: có khi bị kéo theo.
import sys,cv2,numpy as np
def manh(a,dich=84.):
    """Mặt nạ da theo sắc độ trong Lab, rồi dời cụm đó lên L đích, nén phần sáng lại cho khỏi cháy."""
    L,A,B=cv2.split(cv2.cvtColor(a.astype(np.float32)/255,cv2.COLOR_BGR2LAB)); C=np.hypot(A,B); H=np.degrees(np.arctan2(B,A))
    d=lambda v,lo,k:np.clip((v-lo)/k,0,1)
    w=d(C,5,4)*d(-C,-50,8)*d(H,0,10)*d(-H,-85,10)*d(L,26,8)
    w=cv2.morphologyEx(w,cv2.MORPH_OPEN,np.ones((5,5),np.uint8)); w=cv2.GaussianBlur(w,(0,0),1.2)
    m=w>.6; l0=np.percentile(L[m],35); N=np.where(L<l0,L+(dich-l0)*np.clip((L-16)/(l0-16),0,1),dich+(L-l0)*(95-dich)/max(97-l0,1))
    q=cv2.merge([L*(1-w)+np.minimum(N,96)*w, A*(1-w)+(8+(A-np.median(A[m]))*.5)*w, B*(1-w)+(9.5+(B-np.median(B[m]))*.5)*w])
    return np.clip(cv2.cvtColor(q.astype(np.float32),cv2.COLOR_LAB2BGR)*255,0,255).astype(np.uint8)
if __name__=="__main__": cv2.imwrite(sys.argv[2],manh(cv2.imread(sys.argv[1]),float(sys.argv[3]) if len(sys.argv)>3 else 84.))
