# (chạy bằng .may-ve/venv/bin/python) da_lut.py <vào.png> <ra.png> [mức, mặc định 1]
# Kéo cả cụm màu da ngăm (và bóng của nó) thành da sáng hồng, không cần khoanh mặt như sang-da.py.
# Hợp với truyện nền nhạt (xanh bạc hà, kem): nền gần như không đổi. Truyện nền gỗ, hoàng hôn thì dùng sang-da.py, vì gỗ trùng màu da.
# Bật cho cả truyện: truyen/<slug>/world.json → "anime": {"da_sang": 1}; rap-gon.py tự gọi.
import cv2,numpy as np
def da_lut(anh,muc=1.):
    L,a,b=cv2.split(cv2.cvtColor(anh.astype(np.float32)/255,cv2.COLOR_BGR2LAB)); C=np.hypot(a,b); H=np.degrees(np.arctan2(b,a)); d=lambda v,lo,k:np.clip((v-lo)/k,0,1)
    w=cv2.GaussianBlur(d(C,10,8)*d(-C,-52,8)*d(H,28,8)*d(-H,-72,8)*d(L,42,12),(0,0),.6)*muc
    q=cv2.merge([L*(1-w)+np.minimum(97,L+(93-L)*.62)*w,a*(1-w*.42),b*(1-w*.30)]); return np.clip(cv2.cvtColor(q,cv2.COLOR_LAB2BGR)*255,0,255).astype(np.uint8)
if __name__=='__main__':
    import sys; cv2.imwrite(sys.argv[2],da_lut(cv2.imread(sys.argv[1]),float(sys.argv[3]) if len(sys.argv)>3 else 1.))
