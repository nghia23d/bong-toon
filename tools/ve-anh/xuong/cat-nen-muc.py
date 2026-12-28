"""Cắt nhân vật nét mực đen khỏi nền trơn sáng (banner trang chủ): viền là mực đen nên suy độ trong thẳng từ độ sáng, không còn quầng sáng quanh tóc.
  .may-ve/venv/bin/python tools/ve-anh/xuong/cat-nen-muc.py <vào.png> <ra.png> [xem.jpg] [x,y,rộng,cao …]
Nền vẽ bằng lời "plain flat light green background, simple background"; màu nền đọc ở hai góc trên.
Ô x,y,rộng,cao: giữ nguyên trong ô đó (răng, lòng trắng mắt hay trùng màu nền)."""
import cv2, numpy as np, sys
a = cv2.imread(sys.argv[1]).astype(np.float32); h, w = a.shape[:2]
nen = np.median(np.r_[a[:60, :w // 5].reshape(-1, 3), a[:60, -w // 5:].reshape(-1, 3)], 0)
b = a / nen; t = b.mean(2).clip(0, 1); lech = np.abs(a - t[..., None] * nen).max(2)   # điểm nằm trên đường nối đen–nền
goc = ((np.abs(a - nen).max(2) < 14) | (b.min(2) > .9)).astype(np.uint8)   # viền sáng hơn nền là quầng của máy vẽ
n, lb, st, _ = cv2.connectedComponentsWithStats(goc, connectivity=4)
goc = np.isin(lb, [i for i in range(1, n) if st[i, 4] > 3])   # mảng nền, kể cả lỗ hở giữa tóc
for q in sys.argv[4:]: x, y, r, c = map(int, q.split(',')); goc[y:y + c, x:x + r] = False
gan = cv2.dilate(goc.astype(np.uint8), np.ones((3, 3), np.uint8), iterations=3) > 0
muc = gan & (lech < 20); al = np.ones((h, w), np.float32); al[muc] = 1 - t[muc]; al[goc] = 0
o = a.copy(); o[muc] = a[~gan].min(0)
cv2.imwrite(sys.argv[2], np.dstack([o, al * 255]).clip(0, 255).astype(np.uint8))
if len(sys.argv) > 3: q = al[..., None]; cv2.imwrite(sys.argv[3], (o * q + np.array((40, 28, 120), np.float32) * (1 - q)).clip(0, 255).astype(np.uint8))
