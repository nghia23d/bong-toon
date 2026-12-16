// Chế độ vẽ đôi (DOI=1): Codex vẽ 2 khung cạnh nhau trong một ảnh ngang out/_doi-<A>-<B>.png (tốn credit bằng nửa).
// Script này tìm rãnh trắng giữa ảnh, cắt hai nửa (giữ nguyên cả nửa, khổ ~3:4, thấp hơn khung thường ~11% nhưng đủ chi tiết), lưu out/<A>.png và out/<B>.png rồi xóa ảnh đôi.
// Chạy: node tools/ve-anh/tach-doi.mjs <thư mục out>
import { readdirSync, unlinkSync } from 'node:fs';
import sharp from 'sharp';
const dir = process.argv[2];
export async function tach(file) {
  const { data, info } = await sharp(file).greyscale().raw().toBuffer({ resolveWithObject: true }), { width: w, height: h } = info;
  const trang = (x) => { let n = 0; for (let y = 0; y < h; y += 4) n += data[y * w + x] > 235; return n / Math.ceil(h / 4) > 0.97; };
  const cot = []; for (let x = Math.round(w * 0.35); x < w * 0.65; x++) if (trang(x)) cot.push(x);
  const g0 = cot.length ? cot[0] : w >> 1, g1 = cot.length ? cot[cot.length - 1] + 1 : w >> 1;
  const nua = (l, r) => sharp(file).extract({ left: l, top: 0, width: r - l, height: h }).resize({ width: 1024, kernel: "lanczos3" }); // phóng về rộng 1024 như khung thường
  return [nua(0, g0), nua(g1, w), cot.length];
}
// tên có dấu '-' (ảnh mẫu bối cảnh) thì nối hai tên bằng '~': _doi-<a>~<b>.png
if (dir) for (const f of readdirSync(dir).filter((x) => /^_doi-.+-.+\.png$/.test(x))) {
  const [a, b] = f.includes('~') ? f.slice(5, -4).split('~') : f.slice(5, -4).split('-'), [L, R, ok] = await tach(`${dir}/${f}`);
  if (!ok) { console.log(`${f}: không thấy rãnh giữa, bỏ (vẽ lại từng khung)`); unlinkSync(`${dir}/${f}`); continue; }
  await L.toFile(`${dir}/${a}.png`); await R.toFile(`${dir}/${b}.png`); unlinkSync(`${dir}/${f}`); console.log(`${f} → ${a}.png, ${b}.png`);
}
