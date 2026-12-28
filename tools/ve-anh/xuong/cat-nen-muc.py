"""Cắt nhân vật nét mực đen khỏi nền trơn sáng (banner trang chủ): viền là mực đen nên suy độ trong thẳng từ độ sáng, không còn quầng sáng quanh tóc.
  .may-ve/venv/bin/python tools/ve-anh/xuong/cat-nen-muc.py <vào.png> <ra.png> [xem.jpg] [x,y,rộng,cao …]
Nền vẽ bằng lời "plain flat light green background, simple background"; màu nền đọc ở hai góc trên rồi khớp theo cả tranh (nền hay sậm dần ra mép).
Ô x,y,rộng,cao: mảng giống nền nằm TRỌN trong ô thì giữ (răng, lòng trắng mắt, vệt da sáng hay trùng màu nền)."""
import cv2, numpy as np, sys
a = cv2.imread(sys.argv[1]).astype(np.float32); h, w = a.shape[:2]
y, x = np.mgrid[0:h, 0:w].astype(np.float32); x = x / w - .5; y = y / h - .5
T = np.stack([np.ones_like(x), x, y, x * x, y * y, x * y], -1)
nen = np.median(np.r_[a[:60, :w // 5].reshape(-1, 3), a[:60, -w // 5:].reshape(-1, 3)], 0)
for nguong in (26, 14):   # khớp mặt cong màu nền hai lượt
    m = np.abs(a - nen).max(2) < nguong
    n, lb, st, _ = cv2.connectedComponentsWithStats(m.astype(np.uint8), connectivity=4); m = np.isin(lb, [i for i in range(1, n) if st[i, 4] > 2000])
    nen = T @ np.linalg.lstsq(T[m][::7], a[m][::7], rcond=None)[0]
b = a / nen; t = b.mean(2).clip(0, 1); lech = np.abs(a - t[..., None] * nen).max(2)   # điểm nằm trên đường nối đen–nền
goc = ((np.abs(a - nen).max(2) < 12) | (b.min(2) > .93)).astype(np.uint8)   # viền sáng hơn nền là quầng của máy vẽ
n, lb, st, _ = cv2.connectedComponentsWithStats(goc, connectivity=4)
O = [tuple(map(int, q.split(','))) for q in sys.argv[4:]]
trong = lambda s: any(s[0] >= X and s[1] >= Y and s[0] + s[2] <= X + R and s[1] + s[3] <= Y + C for X, Y, R, C in O)
goc = np.isin(lb, [i for i in range(1, n) if st[i, 4] > 3 and not trong(st[i])])
gan = cv2.dilate(goc.astype(np.uint8), np.ones((3, 3), np.uint8), iterations=3) > 0
da = b[..., 2] - b[..., 1] > .1   # da, áo đỏ: không phải quầng
muc = gan & ~goc & ((lech < 34) | ((b.min(2) > .35) & ~da)); al = np.ones((h, w), np.float32); al[muc] = 1 - t[muc]; al[goc] = 0
o = a.copy(); o[muc] = 4   # viền là mực: tô đen, để độ trong lo phần còn lại
cv2.imwrite(sys.argv[2], np.dstack([o, al * 255]).clip(0, 255).astype(np.uint8))
if len(sys.argv) > 3: q = al[..., None]; cv2.imwrite(sys.argv[3], (o * q + np.array((40, 28, 120), np.float32) * (1 - q)).clip(0, 255).astype(np.uint8))
