"""Lấy cả bức klein sửa nhưng kéo màu về đúng tranh gốc (klein hay làm nhạt hoặc ngả vàng cả bức).
    khop_mau.py goc.png klein.png ra.png "x0,y0,x1,y1" ["x0,y0,x1,y1" …]   # ô vừa sửa, không dùng để đo màu"""
import sys, cv2, numpy as np
g = cv2.imread(sys.argv[1]).astype(np.float32); k = cv2.imread(sys.argv[2]).astype(np.float32); h, w = g.shape[:2]
assert k.shape == g.shape, (g.shape, k.shape)
bo = np.zeros((h, w), bool)
for o in sys.argv[4:]:
    x0, y0, x1, y1 = map(int, o.split(',')); bo[y0:y1, x0:x1] = True
mo = lambda a: cv2.GaussianBlur(a, (0, 0), 8)                       # làm mờ trước, klein hay xê dịch vài điểm ảnh
L = lambda a: cv2.cvtColor((np.clip(a, 0, 255) / 255).astype(np.float32), cv2.COLOR_BGR2LAB)
G, K, b = L(mo(g)), L(mo(k)), L(k)
for c in range(3):                                                  # từng kênh sáng, đỏ lục, vàng lam: một hệ số, một độ dời
    x, y = K[..., c][~bo][::7], G[..., c][~bo][::7]
    for _ in range(3):
        he, doi = np.polyfit(x, y, 1); d = np.abs(y - he * x - doi); q = d <= np.percentile(d, 90); x, y = x[q], y[q]
    b[..., c] = b[..., c] * he + doi; print('sáng đỏ-lục vàng-lam'.split()[c], f'{he:.2f} {doi:+.1f}')
b = (cv2.cvtColor(b, cv2.COLOR_LAB2BGR) * 255).clip(0, 255).astype(np.uint8)
cv2.imwrite(sys.argv[3], b)
