# Lấy MỘT VÙNG từ bản máy đã sửa ghép vào ảnh gốc, chỗ còn lại giữ nguyên ảnh gốc (dùng khi máy Mac sửa đúng một chi tiết nhưng làm mờ hay đổi mặt chỗ khác).
# .may-ve/venv/bin/python tools/ve-anh/ghep-sua.py <ảnh gốc> <bản máy sửa> <ảnh ra> "x,y x,y x,y…" ["đa giác thứ hai"…]     (x, y tính theo % ảnh gốc)
# Tự căn hai ảnh trùng nhau (hai ảnh khác cỡ cũng được), chỉnh màu theo viền rồi hòa mép. In "đúng" dưới khoảng 100 là hai ảnh lệch nhau quá, đừng dùng.
import sys, cv2, numpy as np
g = cv2.imread(sys.argv[1]); s = cv2.imread(sys.argv[2]); h, w = g.shape[:2]; s = cv2.resize(s, (w, h), interpolation=cv2.INTER_LANCZOS4)
o = cv2.ORB_create(6000); k1, d1 = o.detectAndCompute(cv2.cvtColor(g, cv2.COLOR_BGR2GRAY), None); k2, d2 = o.detectAndCompute(cv2.cvtColor(s, cv2.COLOR_BGR2GRAY), None)
m = sorted(cv2.BFMatcher(cv2.NORM_HAMMING, crossCheck=True).match(d2, d1), key=lambda x: x.distance)[:1500]
m = [x for x in m if np.hypot(k2[x.queryIdx].pt[0] - k1[x.trainIdx].pt[0], k2[x.queryIdx].pt[1] - k1[x.trainIdx].pt[1]) < .06 * h]
A = np.float32([k2[x.queryIdx].pt for x in m]); B = np.float32([k1[x.trainIdx].pt for x in m]); H, i = cv2.findHomography(A, B, cv2.RANSAC, 4)
print('khớp', len(m), 'đúng', int(i.sum())); s = cv2.warpPerspective(s, H, (w, h), flags=cv2.INTER_LANCZOS4, borderMode=cv2.BORDER_REPLICATE).astype('float32')
M = np.zeros((h, w), 'float32')
for t in sys.argv[4:]: cv2.fillPoly(M, [np.array([[float(a) / 100 * w, float(b) / 100 * h] for a, b in (q.split(',') for q in t.split())], 'int32')], 1)
v = (cv2.dilate(M, np.ones((41, 41))) > 0) & (M == 0); s += (g[v].astype('float32').mean(0) - s[v].mean(0)) if v.any() else 0
M = cv2.GaussianBlur(M, (0, 0), 4)[..., None]; cv2.imwrite(sys.argv[3], np.clip(g * (1 - M) + s * M, 0, 255).astype('uint8'))
