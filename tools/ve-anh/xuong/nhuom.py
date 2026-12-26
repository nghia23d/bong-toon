"""Đổi màu áo, cánh buồm, đồ vật bằng mã, giữ nguyên nét và bóng. Nhanh hơn vẽ lại, không sợ máy vẽ đổi luôn thứ khác.

Dùng trong một đoạn python ngắn:
    from nhuom import *            # sys.path[:0]=['tools/ve-anh/xuong']
    a = doc('…/out/13.png')
    nhuom(a, [(150,430),(176,430),(272,768),(58,806)], VANG)      # một vật: đa giác ôm sát + tỉ lệ màu B,G,R
    dam_dong(a, (325,850,535,1005), [(348,972,'be'),(415,985,'gach')], xanh)   # đám đông: tâm áo từng người
    ghi('…/moi.png', a)

Hai người cùng khuôn mặt, cùng áo trong một khung là bị chê "nhân bản". Đổi màu áo là đủ để hết chê.
Màu phải dịu: xem lại ở cỡ điện thoại, rực quá thì kéo tỉ lệ về gần 1.
"""
import cv2, numpy as np

VANG, XANH, DO = (.44, .76, .99), (1.02, .90, .66), (.50, .54, .86)
AO = {'be': (.72, .92, 1.22), 'gach': (.55, .64, 1.12), 'reu': (.62, .82, .90), 'cham': (.80, .70, .70),
      'xam': (.86, .84, 1.02), 'nau': (.46, .56, .84), '': (1, 1, 1)}


def doc(p): return cv2.imread(p).astype(np.float32)
def ghi(p, a): cv2.imwrite(p, np.clip(a, 0, 255).astype(np.uint8))
def _L(s): return s @ np.float32([.114, .587, .299])


def nhuom(a, P, ti, toi=88, am=-14, do=60):
    """Vải sáng màu kem trong đa giác P nhân với tỉ lệ ti. toi: sáng hơn mức này mới nhuộm (chừa nét, dây, cột);
    am: đỏ trừ xanh tối thiểu (chừa trời, sóng); do: đỏ trừ lục tối đa (chừa gạch, gỗ)."""
    m = np.zeros(a.shape[:2], np.uint8); cv2.fillPoly(m, [np.int32(P)], 255)
    m = cv2.GaussianBlur(m.astype(np.float32) / 255, (0, 0), 1.2)
    b, g, r = a[..., 0], a[..., 1], a[..., 2]
    al = np.clip((_L(a) - toi) / 25, 0, 1) * np.clip((r - b - am + 12) / 12, 0, 1) * np.clip((do - (r - g)) / 14, 0, 1) * m
    al = cv2.GaussianBlur(al, (0, 0), .7)[..., None]
    a[:] = a * (1 - al) + a * np.float32(ti) * al


def xanh(s):
    """Mặt nạ vải xanh lam. Vải màu khác thì viết hàm khác cùng kiểu (vào ảnh, ra 0..1)."""
    return np.clip((s[..., 0] - s[..., 2] - 2) / 10, 0, 1) * np.clip((_L(s) - 55) / 20, 0, 1)


def kem(s):
    """Mặt nạ vải trắng, kem: ít màu, đủ sáng (chừa da, nón)."""
    return np.clip((74 - np.abs(s[..., 2] - s[..., 0])) / 12, 0, 1) * np.clip((_L(s) - 85) / 25, 0, 1)


def dam_dong(a, hop, nguoi, mat_na, xa=27):
    """Mỗi điểm vải trong hộp thuộc về người có tâm áo gần nhất. nguoi: (x, y, tên màu trong AO); xa: bán kính tối đa."""
    x0, y0, x1, y1 = hop; s = a[y0:y1, x0:x1]
    yy, xx = np.mgrid[y0:y1, x0:x1].astype(np.float32)
    d = np.stack([(xx - x) ** 2 + (yy - y) ** 2 for x, y, _ in nguoi])
    ti = cv2.GaussianBlur(np.float32([AO[t] for *_, t in nguoi])[d.argmin(0)], (0, 0), .8)
    al = (mat_na(s) * (d.min(0) < xa ** 2))[..., None]
    s[:] = s * (1 - al) + s * ti * al
