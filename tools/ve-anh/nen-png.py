# Nén lại PNG bản mẫu, KHÔNG mất điểm ảnh nào (Codex xuất PNG rất lỏng, nhẹ được khoảng một phần ba). Chạy trước khi commit ảnh mới.
# .may-ve/venv/bin/python tools/ve-anh/nen-png.py <file hoặc thư mục>…
import io, os, sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
from PIL import Image, ImageChops
def nen(f):
    cu = os.path.getsize(f); im = Image.open(f); im.load(); b = io.BytesIO(); im.save(b, 'PNG', optimize=True)
    moi = Image.open(io.BytesIO(b.getvalue()))
    if len(b.getvalue()) < cu * .97 and moi.mode == im.mode and ImageChops.difference(moi, im).getbbox() is None:
        t = f'{f}.tam'; Path(t).write_bytes(b.getvalue()); os.replace(t, f); return cu, len(b.getvalue())
    return cu, cu
if __name__ == '__main__':
    F = [str(x) for a in sys.argv[1:] for x in (sorted(Path(a).rglob('*.png')) if Path(a).is_dir() else [Path(a)])]
    with ProcessPoolExecutor(3) as p: K = list(p.map(nen, F))
    print(f'{len(F)} ảnh: {sum(a for a, _ in K)/1e6:.1f} MB còn {sum(b for _, b in K)/1e6:.1f} MB')
