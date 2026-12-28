#!/usr/bin/env python3
"""Ghép bìa đứng 960x1440 từ hai lớp banner (khỏi vẽ thêm): <R>/ref/banner-nen.png + banner-nv.png → <R>/ref/bia.png, xong chạy nen-anh.mjs.
Chạy: .may-ve/venv/bin/python tools/ve-anh/ghep-bia.py <slug> <phóng nhân vật> <tâm nhân vật trên bìa, px> <tâm nhân vật trên tranh, 0..1> <dời nền ngang, px>
Đã dùng: ho-phai-thua 1.0 490 .52 -1000 · muoi-ngay-huu-thu 1.28 450 .53 -1190 · chay-truoc-bien 1.2 500 .68 -1190"""
import sys
from PIL import Image
slug, k, cx, fx, dx = sys.argv[1], *map(float, sys.argv[2:6])
W, H, R = 960, 1440, 'tools/ve-anh/ref' if slug == 'gio-nguoc' else f'truyen/{slug}/ref'
mo = lambda ten: Image.open(f'{R}/banner-{ten}.png').convert('RGBA')
nen, nv = mo('nen'), mo('nv')
nen = nen.resize((round(nen.width * H / nen.height), H), Image.LANCZOS)
nv = nv.resize((round(nv.width * k), round(nv.height * k)), Image.LANCZOS)
bia, lop = Image.new('RGBA', (W, H), (10, 6, 12, 255)), Image.new('RGBA', (W, H))
assert dx <= 0 and dx + nen.width >= W, 'nền không phủ kín bìa: dời ít lại'
bia.paste(nen, (round(dx), 0)); lop.paste(nv, (round(cx - fx * nv.width), H - nv.height)); bia.alpha_composite(lop)
bia.convert('RGB').save(f'{R}/bia.png'); print('đã ghép', f'{R}/bia.png')
