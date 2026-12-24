# Vẽ mọi khung của một chương trong một lần nạp model. ve-may.sh gọi; đọc từng dòng JSON {out, refs, prompt} từ stdin.
# Tuỳ chọn mỗi dòng: rong, cao (cỡ ảnh ra, bội số 16), mau (cỡ ảnh mẫu, mặc định 640; sửa ảnh cần giữ mặt thì để bằng cỡ ảnh ra), hat (hạt giống, để vẽ lại đúng bản đó).
# Mã hoá hết chữ trước rồi bỏ bộ đọc chữ khỏi RAM, model vẽ nạp một lần dùng cho cả chương.
import gc, json, os, re, shutil, subprocess, sys, time
from pathlib import Path
import mlx.core as mx
from PIL import Image
from mflux.models.common.config.model_config import ModelConfig
from mflux.models.common.vae.tiling_config import TilingConfig
from mflux.models.flux2.variants import Flux2KleinEdit
from mflux.models.flux2.variants.edit.flux2_klein_edit_helpers import _Flux2KleinEditHelpers as H

M = Path(".may-ve")


def nho(f, co=640):  # tờ mẫu thu còn 640px: vẫn giữ đúng mặt, áo mà nhanh gần gấp đôi (thời gian vẽ tăng theo cỡ ảnh mẫu)
    g = M / "ref" / (os.path.relpath(f).replace("/", "-") if co == 640 else f"{co}-" + os.path.relpath(f).replace("/", "-"))
    if not g.exists() or g.stat().st_mtime < os.path.getmtime(f):
        g.parent.mkdir(exist_ok=True)
        im = Image.open(f).convert("RGB")
        im.thumbnail((co, co), Image.LANCZOS)
        im.save(g)
    return str(g)


def so(ten):
    return subprocess.check_output(["sysctl", "-n", ten], text=True)


def doi_may_ranh():  # 22/12/2026 máy 16 GB treo cứng rồi tự khởi động lại hai lần: swap lên 12 GB, và ổ đĩa đầy không ghi được swap. Mức căng 1 là bình thường
    while int(so("kern.memorystatus_vm_pressure_level")) > 1 or float(re.search(r"used = ([\d.]+)M", so("vm.swapusage"))[1]) > 10000 or shutil.disk_usage("/System/Volumes/Data").free < 12e9:
        print(time.strftime("%H:%M"), "máy căng bộ nhớ hoặc ổ đĩa sắp đầy, chờ 60 giây", flush=True)
        time.sleep(60)


def nguoi_dung():  # NHUONG=<giây>: vừa có người chạm phím, chuột trong chừng đó giây thì thôi, trả máy (mã thoát 75; hàng vẽ đợi máy rảnh rồi chạy lại, tấm nào có rồi thì bỏ qua)
    n = float(os.environ.get("NHUONG", 0))
    ra = subprocess.run(["ioreg", "-c", "IOHIDSystem", "-d", "4", "-r"], capture_output=True, text=True).stdout if n else ""
    k = re.search(r'"HIDIdleTime" = (\d+)', ra)
    return bool(k) and int(k[1]) / 1e9 < n


viec = [json.loads(d) for d in sys.stdin if d.strip()]
if os.environ.get("NHUONG"):
    viec = [v for v in viec if not (Path(os.environ.get("RA") or os.path.dirname(v["out"])) / os.path.basename(v["out"])).exists()]
if not viec:
    sys.exit()
mx.set_cache_limit(5 * 10**8)
doi_may_ranh()
m = Flux2KleinEdit(model_path=str(M / "model"), model_config=ModelConfig.flux2_klein_4b())
m.tiling_config = TilingConfig()
chu = {}
for v in viec:
    e = m._encode_prompt_pair(prompt=v["prompt"], negative_prompt=None, guidance=1.0)
    mx.eval(e[0], e[1])
    chu[v["prompt"]] = e
m.text_encoder = None
gc.collect()
mx.clear_cache()
m._encode_prompt_pair = lambda *, prompt, **_: chu[prompt]

# khung không có nhân vật nào thì không có ảnh mẫu: thư viện nối mảng rỗng là lỗi, nên đưa mảng dài 0
mau = H.prepare_reference_image_conditioning
H.prepare_reference_image_conditioning = lambda *, image_paths=None, **k: mau(image_paths=image_paths, **k) if image_paths else (mx.zeros((1, 0, 128)), mx.zeros((1, 0, 4)))

for v in viec:
    if nguoi_dung():
        print(time.strftime("%H:%M"), "có người dùng máy, nghỉ", flush=True)
        sys.exit(75)
    doi_may_ranh()
    t = time.time()
    out = Path(os.environ.get("RA") or os.path.dirname(v["out"])) / os.path.basename(v["out"])
    out.parent.mkdir(parents=True, exist_ok=True)
    anh = m.generate_image(seed=int(v.get("hat", os.environ.get("HAT", 7))), prompt=v["prompt"], width=v.get("rong", 832), height=v.get("cao", 1248), num_inference_steps=4, image_paths=[nho(f, v.get("mau", 640)) for f in v["refs"]] or None)
    tam = out.with_suffix(".tam.png")  # ghi tạm rồi đổi tên: tắt ngang không để lại ảnh cụt
    anh.image.save(tam)
    os.replace(tam, out)
    print(time.strftime("%H:%M"), out, round(time.time() - t), "giây", flush=True)
