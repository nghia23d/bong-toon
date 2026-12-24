# Vẽ mọi khung của một chương trong một lần nạp model. ve-may.sh gọi; đọc từng dòng JSON {out, refs, prompt} từ stdin.
# Tuỳ chọn mỗi dòng: rong, cao (cỡ ảnh ra, bội số 16), mau (cỡ ảnh mẫu, mặc định 640; sửa ảnh cần giữ mặt thì để bằng cỡ ảnh ra), hat (hạt giống, để vẽ lại đúng bản đó).
# Mã hoá hết chữ trước rồi bỏ bộ đọc chữ khỏi RAM, model vẽ nạp một lần dùng cho cả chương.
import gc, json, os, sys, time
from pathlib import Path
import mlx.core as mx
from PIL import Image
from mflux.models.common.config.model_config import ModelConfig
from mflux.models.common.vae.tiling_config import TilingConfig
from mflux.models.flux2.variants import Flux2KleinEdit
from mflux.models.flux2.variants.edit.flux2_klein_edit_helpers import _Flux2KleinEditHelpers as H
from may_ranh import doi_may_ranh, nguoi_dung

M = Path(".may-ve")


def nho(f, co=640):  # tờ mẫu thu còn 640px: vẫn giữ đúng mặt, áo mà nhanh gần gấp đôi (thời gian vẽ tăng theo cỡ ảnh mẫu)
    g = M / "ref" / (os.path.relpath(f).replace("/", "-") if co == 640 else f"{co}-" + os.path.relpath(f).replace("/", "-"))
    if not g.exists() or g.stat().st_mtime < os.path.getmtime(f):
        g.parent.mkdir(exist_ok=True)
        im = Image.open(f).convert("RGB")
        im.thumbnail((co, co), Image.LANCZOS)
        im.save(g)
    return str(g)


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
