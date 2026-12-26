# (chạy bằng .may-ve/venv/bin/python) TRUYEN=<slug> gom.py <id nhân vật> [chương từ-đến] → tools/ve-anh/out/gom/<slug>/<id>.jpg
# Mọi khung có một nhân vật nằm cạnh nhau, ô đầu là tờ mẫu: nhìn một lần là thấy khung nào lệch tóc, áo, đồ đeo.
import sys, os, json, glob
from PIL import Image, ImageDraw, ImageFont
B = os.path.abspath(__file__).split('/tools/ve-anh/')[0] + '/'; S = os.environ.get('TRUYEN', 'chay-truoc-bien'); R = f'{B}truyen/{S}/'
i = sys.argv[1]; t, d = ([int(x) for x in sys.argv[2].split('-')] * 2)[:2] if len(sys.argv) > 2 else (1, 99); W, H, C = 300, 430, 13
O = [('mẫu', f'{R}characters/{i}/default.png')]
for f in sorted(glob.glob(R + 'chapters/ch*/script.json')):
    c = int(f.split('/ch')[-1][:2])
    if t <= c <= d: O += [(f"{c}:{p['image']}", f"{f[:-11]}out/{p['image']}.png") for p in json.load(open(f))['panels'] if any(x['id'] == i for x in p.get('cast', []))]
O = [o for o in O if os.path.exists(o[1])]; T = Image.new('RGB', (C * (W + 4), -(-len(O) // C) * (H + 4))); F = ImageFont.truetype('/System/Library/Fonts/Supplemental/Arial Bold.ttf', 20)
for k, (n, p) in enumerate(O):
    a = Image.open(p).convert('RGB'); a.thumbnail((W, H)); g = ImageDraw.Draw(a); g.rectangle((0, 0, 14 + 11 * len(n), 26), fill='black'); g.text((5, 2), n, font=F, fill='yellow'); T.paste(a, (k % C * (W + 4), k // C * (H + 4)))
os.makedirs(f'{B}tools/ve-anh/out/gom/{S}', exist_ok=True); r = f'{B}tools/ve-anh/out/gom/{S}/{i}.jpg'; T.save(r, quality=88); print(r, len(O) - 1, 'khung')
