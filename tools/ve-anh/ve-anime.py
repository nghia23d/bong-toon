# Vẽ bằng Anima, model chuyên truyện tranh 2B, trên máy Mac. Không nhận ảnh mẫu nhân vật: tả bằng chữ, hoặc đưa "anh" để tô lại một tranh có sẵn.
# Đọc từng dòng JSON từ stdin: out, prompt; tuỳ chọn am (điều không muốn, chỉ có tác dụng khi cfg > 1), rong, cao, hat, buoc, cfg, may (er_sde: màu phẳng, viền sắc | euler | euler_a: viền mảnh, tô mềm), anh (tranh nền), manh (0..1, mạnh thì đổi nhiều).
# KIEU=turbo (mặc định, nhanh) | aesthetic (chậm gấp sáu; đã xoá khỏi máy 24/12/2026 cho nhẹ ổ, cần thì tải lại vào .may-ve/anima-aesthetic). RA=<thư mục> để vẽ ra chỗ khác.
import gc, glob, json, os, sys, time
from pathlib import Path
import mlx.core as mx
import numpy as np
from PIL import Image
from mflux.models.anima import Anima
from mflux.models.anima.latent_creator.anima_latent_creator import AnimaLatentCreator
from mflux.models.anima.model.anima_scheduler import AnimaSampler, AnimaScheduler
from mflux.models.common.config.model_config import ModelConfig
from mflux.models.common.vae.tiling_config import TilingConfig
from mflux.models.common.vae.vae_util import VAEUtil
from may_ranh import cang, doi_may_ranh, nguoi_dung

KIEU = os.environ.get("KIEU", "turbo")
BUOC, CFG = {"turbo": (10, 1.0), "aesthetic": (30, 4.0)}[KIEU]
AM = "worst quality, low quality, artist name, signature, watermark, text, blurry, jpeg artifacts, chromatic aberration, bad hands, extra fingers"

ra = lambda v: Path(os.environ.get("RA") or os.path.dirname(v["out"])) / os.path.basename(v["out"])
viec = [json.loads(d) for d in sys.stdin if d.strip()]
viec = [v for v in viec if not (os.environ.get("NHUONG") and ra(v).exists())]
if not viec:
    sys.exit()
mx.set_cache_limit(5 * 10**8)
doi_may_ranh()
nap, mx.eval = mx.eval, lambda *_: None  # mflux nạp cả ba phần (3,7 GB) vào RAM một lượt; để lười thì bộ đọc chữ (1,1 GB) dùng xong bỏ rồi mới nạp phần vẽ, máy 16 GB đỡ căng lúc khởi động
m = Anima(model_path=f".may-ve/anima-{KIEU}", model_config=getattr(ModelConfig, f"anima_{KIEU}")())
mx.eval = nap
O = TilingConfig(vae_decode_tile_size=192, vae_encode_tile_size=320)  # ghép ảnh từ ô nhỏ: đỡ đỉnh bộ nhớ, máy 16 GB còn chỗ cho việc khác
for v in viec:  # mã hoá hết chữ trước rồi bỏ bộ đọc chữ khỏi RAM
    m._encode_prompt(v["prompt"])
    if v.get("cfg", CFG) != 1:
        m._encode_prompt(v.get("am", AM))
mx.eval(list(m.prompt_cache.values()))
m.text_encoder = None
gc.collect()
mx.clear_cache()
for _ in range(9):  # vừa nhả bộ đọc chữ 1,1 GB, phần vẽ chưa nạp: đợi máy hết căng tối đa 45 giây. Mức căng giữ nguyên như cũ, còn căng thì vòng dưới vẫn nghỉ
    if not cang():
        break
    time.sleep(5)


class EulerA:  # euler ancestral cho rectified flow (như ComfyUI sample_euler_ancestral_RF): tác giả Anima ghi là viền mềm, mảnh hơn er_sde
    def __init__(self, sig, hat, eta=1.0):
        self.s, self.k, self.eta = [float(a) for a in np.array(sig)], mx.random.key(hat ^ 0xA41A), eta

    def sigma(self, i):
        return mx.array(self.s[i], mx.float32)

    def step(self, i, x, u, x0):
        a, b = self.s[i], self.s[i + 1]
        if b == 0:
            return x0
        xuong = b * (1 + (b / a - 1) * self.eta)
        x = xuong / a * x + (1 - xuong / a) * x0
        self.k, k = mx.random.split(self.k)
        ti = (1 - b) / (1 - xuong)
        return ti * x + mx.random.normal(x.shape, key=k) * max(b * b - (xuong * ti) ** 2, 0) ** 0.5


def nen(f, w, h):  # tranh nền → latent
    im = Image.open(f).convert("RGB")
    k = max(w / im.width, h / im.height)
    im = im.resize((round(im.width * k), round(im.height * k)), Image.LANCZOS)
    x, y = (im.width - w) // 2, (im.height - h) // 2
    a = np.asarray(im.crop((x, y, x + w, y + h)), np.float32) / 127.5 - 1
    return AnimaLatentCreator.pack_latents(VAEUtil.encode(m.vae, mx.array(a.transpose(2, 0, 1)[None]), O), h, w).astype(mx.float32)


for v in viec:
    if nguoi_dung() or cang():  # đang ôm model mà máy căng thì nhả bộ nhớ, thoát 75 để hàng vẽ thử lại sau; ngồi chờ là giữ luôn 3 GB của máy
        print(time.strftime("%H:%M"), "máy đang bận, nghỉ", flush=True)
        sys.exit(75)
    t0, w, h, hat, cfg = time.time(), v.get("rong", 832) // 16 * 16, v.get("cao", 1216) // 16 * 16, int(v.get("hat", 7)), v.get("cfg", CFG)  # cỡ lẻ thì cắt xuống bội của 16, không thì cả gói chết
    sig = AnimaScheduler.compute_sigmas(v.get("buoc", BUOC))
    may = EulerA(sig, hat, v.get("eta", 1.0)) if v.get("may") == "euler_a" else AnimaSampler.make(v.get("may"), sig, hat)
    x = AnimaLatentCreator.create_noise(seed=hat, height=h, width=w)
    dau = 0
    if v.get("anh"):
        s = [float(a) for a in np.array(sig)]
        dau = next(i for i, a in enumerate(s) if a <= v.get("manh", 0.5))
        x = (1 - s[dau]) * nen(v["anh"], w, h) + s[dau] * x
    ve = m._predict(m.transformer, m.prompt_cache[v["prompt"]], m.prompt_cache[v.get("am", AM)] if cfg != 1 else None, cfg)
    for i in range(dau, len(sig) - 1):
        g = may.sigma(i)
        u = ve(x, mx.reshape(g, (1,)))
        x = may.step(i, x, u, x - g * u)
        mx.eval(x)
    dinh = mx.get_peak_memory(); mx.clear_cache(); mx.reset_peak_memory()
    # Nhả phần vẽ (2,4 GB) trước khi giải mã: load_weights gắn lại mảng lười, tấm sau đọc lại từ đĩa mất khoảng 1 giây. Đỉnh bộ nhớ 4,9 → 3,4 GB, máy 16 GB khỏi căng sau mỗi tấm
    m.transformer.load_weights([w for f in glob.glob(f".may-ve/anima-{KIEU}/transformer/*.safetensors") for w in mx.load(f).items()])
    ve = None
    gc.collect()
    mx.clear_cache()
    a = VAEUtil.decode(m.vae, x.astype(ModelConfig.precision), O)
    a = np.array(mx.clip(a[0].astype(mx.float32) * 0.5 + 0.5, 0, 1))
    a = a[:, 0] if a.ndim == 4 else a
    out = ra(v)
    out.parent.mkdir(parents=True, exist_ok=True)
    tam = out.with_suffix(".tam.png")
    Image.fromarray((a.transpose(1, 2, 0) * 255).round().astype(np.uint8)).save(tam)
    os.replace(tam, out)
    mx.clear_cache()
    print(time.strftime("%H:%M"), out, round(time.time() - t0), "giây, đỉnh vẽ", round(dinh / 1e9, 1), "giải mã", round(mx.get_peak_memory() / 1e9, 1), "GB", flush=True)
    mx.reset_peak_memory()
