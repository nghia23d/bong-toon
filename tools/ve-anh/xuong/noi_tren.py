# (chạy bằng .may-ve/venv/bin/python) noi_tren.py <vào.png> <ra.png> [cao thêm bao nhiêu px, mặc định 140]
# Nối thêm trời hay thân cây ở phía trên cho có chỗ đặt khung dẫn, khỏi che đầu nhân vật. Hợp khi mép trên là trời phẳng hoặc thân cây thẳng đứng.
import sys,cv2,numpy as np
a=cv2.imread(sys.argv[1]); k=int(sys.argv[3]) if len(sys.argv)>3 else 140
d=a[2:5].astype(np.float32).mean(0,keepdims=True).repeat(k,0); cv2.imwrite(sys.argv[2],np.vstack([d.round().astype(np.uint8),a[2:]]))
