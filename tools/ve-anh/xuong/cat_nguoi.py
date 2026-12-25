"""Cắt nhân vật khỏi nền trơn rồi dán vào cảnh khác, và vẽ vệt máu / vệt nước chảy.
Dùng khi máy vẽ không giữ nổi một vật to giống nhau giữa các khung (vỏ tù và), xem luật 89, 90 trong docs/quy-trinh/3b-anime-may-mac.md.

    from cat_nguoi import tach, dat, vet
    m = tach(anh, [(100, 40), (60, 300)])           # các điểm chắc chắn là nền
    khung = dat(khung, anh, m, .4, (143, 263), (548, 706))
"""
import cv2, numpy as np

def tach(a, hat, nguong=15):
    """mặt nạ người 0..1. Loang nền từ từng điểm hạt, mỗi điểm so với màu của chính nó; giữ mảng to nhất"""
    h, w = a.shape[:2]; b = cv2.GaussianBlur(a, (0, 0), .6); N = np.zeros((h, w), np.uint8)
    for p in hat:
        z = np.zeros((h + 2, w + 2), np.uint8)
        cv2.floodFill(b.copy(), z, tuple(p), 0, (nguong,) * 3, (nguong,) * 3, 4 | cv2.FLOODFILL_FIXED_RANGE | cv2.FLOODFILL_MASK_ONLY | (1 << 8)); N |= z[1:-1, 1:-1]
    n, lb, st, _ = cv2.connectedComponentsWithStats(1 - N, connectivity=4); m = (lb == 1 + np.argmax(st[1:, 4])).astype(np.uint8)
    return cv2.erode(m, np.ones((3, 3), np.uint8)).astype(np.float32)

def dat(o, nguoi, m, k, tu, den, sang=(.85, .79, .78)):
    """dán người (thu nhỏ k lần) sao cho điểm `tu` của tranh người trùng điểm `den` của khung; `sang` nhân màu BGR cho hợp cảnh đêm"""
    h, w = o.shape[:2]; M = np.float32([[k, 0, den[0] - k * tu[0]], [0, k, den[1] - k * tu[1]]]); s = .45 / k
    N = cv2.warpAffine(cv2.GaussianBlur(nguoi.astype(np.float32) * m[..., None], (0, 0), s), M, (w, h)); q = cv2.warpAffine(cv2.GaussianBlur(m, (0, 0), s), M, (w, h))[..., None]
    return o * (1 - q) + N * np.array(sang, np.float32)

def cong(P, n=300):
    """đường cong mượt đi qua các điểm P"""
    P = np.array(P, float); Q = np.r_[P[:1] * 2 - P[1:2], P, P[-1:] * 2 - P[-2:-1]]; O = []
    for i in range(1, len(Q) - 2):
        t = np.linspace(0, 1, n // (len(P) - 1), endpoint=False)[:, None]; a, b, c, d = Q[i - 1:i + 3]
        O.append(.5 * ((2 * b) + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t ** 3))
    return np.r_[np.concatenate(O), P[-1:]]

def vet(o, P, r, mau=(38, 26, 168), toi=(24, 14, 96), sang=(150, 140, 235), K=4):
    """một vệt chảy: P các điểm giữa, r nửa bề rộng ở từng điểm (đầu nhỏ, cuối phình thành giọt)"""
    h, w = o.shape[:2]; Q = cong(P); rr = cong([(x, 0) for x in r])[:, 0]
    def m(dr, dx=0, dy=0, tu=0, den=1):
        z = np.zeros((h * K, w * K), np.uint8); n = len(Q)
        for (x, y), s in list(zip(Q, rr))[int(tu * n):max(1, int(den * n))]:
            if s + dr > .15: cv2.circle(z, (int((x + dx) * K), int((y + dy) * K)), max(1, int((s + dr) * K)), 255, -1)
        return cv2.resize(z, (w, h), interpolation=cv2.INTER_AREA).astype(np.float32)[..., None] / 255
    o = o.astype(np.float32); f = np.clip(.55 + .5 * cv2.GaussianBlur(o, (0, 0), 6).max(2, keepdims=True) / 255, 0, 1)
    a, b = m(0), m(-1.5, -.8, -.4); o = o * (1 - a) + np.array(toi, np.float32) * f * a; o = o * (1 - b) + np.array(mau, np.float32) * f * b
    c = m(-np.max(r) * .62, -np.max(r) * .28, -.5, .82, .97) * .75; return o * (1 - c) + np.array(sang, np.float32) * c
