"""Cắt chân dung nhân vật từ khung truyện đã duyệt, khỏi phải vẽ riêng. Chạy từ gốc repo:
  TRUYEN=<slug> .may-ve/venv/bin/python tools/ve-anh/cat-chan-dung.py [xem.jpg]
Đọc truyen/<slug>/characters/chan-dung.json: {"<id>": ["ch02/06", x, y, rộng]} (điểm ảnh trên tranh gốc; cao = rộng × 4/3).
Ghi characters/<id>/portrait.png, rồi chạy nen-anh.mjs để ra nv/<id>.webp. Có tên tệp thì ghép thêm tờ xem: cột trái là thẻ hồ sơ, góc phải là ảnh tròn.
Chọn khung một người, thấy rõ mặt, trang phục thường ngày, không lộ bí mật của truyện; mắt nằm khoảng 1/3 từ trên xuống."""
import json, os, sys
from PIL import Image, ImageDraw
R = f"truyen/{os.environ['TRUYEN']}"
bang = json.load(open(f'{R}/characters/chan-dung.json'))
xem = Image.new('RGB', (len(bang) * 340, 380), '#12121c')
for k, (id, (khung, x, y, w)) in enumerate(bang.items()):
    ch, so = khung.split('/')
    goc = Image.open(f'{R}/chapters/{ch}/out/{so}.png').convert('RGB')
    h = round(w * 4 / 3)
    assert x >= 0 and y >= 0 and x + w <= goc.width and y + h <= goc.height, f'{id}: ô cắt ra ngoài tranh {goc.size}'
    a = goc.crop((x, y, x + w, y + h)).resize((600, 800), Image.LANCZOS)
    a.save(f'{R}/characters/{id}/portrait.png')
    # Giống web: ảnh phủ kín ô, lấy từ 12% phía trên (.prof-art 528×456, .prof-av tròn)
    t = a.resize((330, 440)); d = round((440 - 285) * .12); xem.paste(t.crop((0, d, 330, d + 285)), (k * 340 + 5, 5))
    t = a.resize((78, 104)).crop((0, 3, 78, 81)); m = Image.new('L', (78, 78)); ImageDraw.Draw(m).ellipse((0, 0, 77, 77), fill=255); xem.paste(t, (k * 340 + 130, 295), m)
if len(sys.argv) > 1: xem.save(sys.argv[1], quality=90)
print(f'cat-chan-dung: {len(bang)} chân dung')
