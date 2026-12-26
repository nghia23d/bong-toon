"""Sửa một chỗ trong tranh bằng klein: cắt ô, giao việc, rồi dán lại đúng chỗ, đúng màu.
    sua_khung.py giao <thư mục> <tên> <tranh.png> x0,y0,x1,y1 "Change only …" [ảnh mẫu.png[:x0,y0,x1,y1]] [hạt=1,2]
        → <thư mục>/<tên>-goc.png + một dòng việc mỗi hạt vào <thư mục>/viec.jsonl (chép tệp này vào hàng vẽ)
    sua_khung.py dan <thư mục> <tên> <hạt> <ra.png> x0,y0,x1,y1 [ô nữa …]
        → ô ghi theo toạ độ TRANH = chỗ vừa sửa. Bốn góc là cả ô cắt thì lấy trọn bản klein, chỗ khác giữ tranh gốc.
Ô cắt nên rộng hơn chỗ cần sửa ít nhất 60 điểm ảnh, và nên to: mặt nhỏ thì cắt sát để máy vẽ lớn hơn."""
import sys, json, os, subprocess, cv2, numpy as np
GIU = " Keep everything else exactly the same as in the first picture: same faces, hair, hands, clothes, colours, lighting, camera angle, thin dark outlines, flat cel shading."
o4 = lambda s: list(map(int, s.split(',')))
def giao(tm, ten, tranh, o, lenh, *them):
    os.makedirs(tm, exist_ok=True); tm = os.path.abspath(tm); a = cv2.imread(tranh); H, W = a.shape[:2]
    x0, y0, x1, y1 = o4(o); x0, y0, x1, y1 = max(0, x0), max(0, y0), min(W, x1), min(H, y1); w, h = x1 - x0, y1 - y0
    z = (832 * 1248 / (w * h)) ** .5; w2, h2 = round(w * z / 16) * 16, round(h * z / 16) * 16
    cv2.imwrite(f'{tm}/{ten}-goc.png', cv2.resize(a[y0:y1, x0:x1], (w2, h2), interpolation=cv2.INTER_CUBIC if z > 1 else cv2.INTER_AREA))
    json.dump({'tranh': os.path.abspath(tranh), 'o': [x0, y0, x1, y1]}, open(f'{tm}/{ten}.json', 'w'))
    refs, hat = [f'{tm}/{ten}-goc.png'], [1, 2]
    for t in them:
        if t.startswith('hạt='): hat = o4(t[4:]); continue
        p, _, c = t.partition(':'); m = cv2.imread(p)
        if c: a0, b0, a1, b1 = o4(c); m = m[b0:b1, a0:a1]
        z = (832 * 832 / (m.shape[0] * m.shape[1])) ** .5; q = f'{tm}/{ten}-mau{len(refs)}.png'
        cv2.imwrite(q, cv2.resize(m, (round(m.shape[1] * z / 16) * 16, round(m.shape[0] * z / 16) * 16), interpolation=cv2.INTER_CUBIC)); refs.append(q)
    with open(f'{tm}/viec.jsonl', 'a') as f:
        for n in hat:
            ra = f'{tm}/{ten}-h{n}.png'; assert not os.path.exists(ra), 'tên đã có, đổi tên: ' + ra
            f.write(json.dumps({'out': ra, 'refs': refs, 'prompt': lenh.strip() + GIU, 'rong': w2, 'cao': h2, 'mau': 1024, 'hat': n}, ensure_ascii=False) + '\n')
    print(ten, (w, h), '→', (w2, h2), 'hạt', hat)
def dan(tm, ten, hat, ra, *os_):
    d = json.load(open(f'{tm}/{ten}.json')); x0, y0, x1, y1 = d['o']; w, h = x1 - x0, y1 - y0; g = f'{tm}/{ten}-goc.png'; k = f'{tm}/{ten}-h{hat}.png'; H2, W2 = cv2.imread(g).shape[:2]
    O = [[max(0, a - x0), max(0, b - y0), min(w, c - x0), min(h, e - y0)] for a, b, c, e in map(o4, os_)]
    tron = any(o == [0, 0, w, h] for o in O); f = (W2 / w, H2 / h)
    do = [] if tron else [','.join(str(round(v * f[i % 2])) for i, v in enumerate(o)) for o in O]
    subprocess.run([sys.executable, os.path.join(os.path.dirname(__file__), 'khop_mau.py'), g, k, f'{tm}/{ten}-km.png', *do], check=True)
    b = cv2.resize(cv2.imread(f'{tm}/{ten}-km.png'), (w, h), interpolation=cv2.INTER_AREA).astype(np.float32)
    goc = cv2.imread(ra if os.path.exists(ra) else d['tranh']); H, W = goc.shape[:2]; m = np.zeros((h, w), np.float32)
    for a0, b0, a1, b1 in O: m[b0:b1, a0:a1] = 1
    r = max(3, min(14, min(min(o[2] - o[0], o[3] - o[1]) for o in O) // 8))     # ô nhỏ (đồng hồ, cúc áo) thì mép tan hẹp, không là mất luôn chi tiết
    q = cv2.copyMakeBorder(m, r * 3, r * 3, r * 3, r * 3, cv2.BORDER_REPLICATE)          # mép tranh thì không làm mờ, mép trong thì tan dần
    for s, c in ((np.s_[:r * 3], y0), (np.s_[-r * 3:], H - y1)):
        if c: q[s] = 0
    for s, c in ((np.s_[:, :r * 3], x0), (np.s_[:, -r * 3:], W - x1)):
        if c: q[s] = 0
    q = np.clip(cv2.GaussianBlur(cv2.erode(q, np.ones((r * 2 + 1,) * 2)), (0, 0), r / 2), 0, 1)[r * 3:-r * 3, r * 3:-r * 3, None]
    v = goc[y0:y1, x0:x1].astype(np.float32); goc[y0:y1, x0:x1] = (v * (1 - q) + b * q).clip(0, 255).astype(np.uint8); cv2.imwrite(ra, goc); print('dán', ten, 'hạt', hat, '→', ra)
if __name__ == '__main__': {'giao': giao, 'dan': dan}[sys.argv[1]](*sys.argv[2:])
