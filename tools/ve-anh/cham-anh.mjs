// Chuẩn bị đồ chấm ảnh CỐ ĐỊNH cho agent chấm (docs/quy-trinh/5-cham-diem.md): lưới ảnh, tờ bản mẫu, đề bài từng khung, lệnh chấm.
// Chạy: [TRUYEN=<slug>] node tools/ve-anh/cham-anh.mjs <số chương> [tên khung ...]   (không ghi tên khung = mọi khung đã vẽ)
// Ra: tools/ve-anh/out/cham/<slug>-chXX/{luoi-1.jpg..., ban-mau.jpg, lenh.txt}. Giao agent: "Đọc <lenh.txt> và làm đúng từng bước."
import { existsSync, mkdirSync, readFileSync, rmSync, writeFileSync } from 'node:fs';
import sharp from 'sharp';
import { BIBLE, R, propsOf, placeOf, placeImg } from './khoi.mjs';
const n = +process.argv[2], chi = process.argv.slice(3), pad = (x) => String(x).padStart(2, '0');
const RR = R === '.' ? '' : R + '/', dir = `${RR}chapters/ch${pad(n)}`, slug = R === '.' ? 'gio-nguoc' : R.split('/').pop();
const S = JSON.parse(readFileSync(`${dir}/script.json`, 'utf8'));
const ten = (p) => p.image || pad(S.panels.indexOf(p) + 1);
// Truyện vẽ bằng máy Mac: lời tả thật nằm ở ta-anh.json ("<chương>:<khung>"); ảnh mẫu đồ vật và bối cảnh còn nét cũ nên không đưa vào tờ mẫu.
// ghep.json: khung được ghép, sửa tay sau khi vẽ → đề bài đúng với tranh cuối cùng, thắng ta-anh.json.
const doc = (f) => (existsSync(`${RR}${f}`) ? JSON.parse(readFileSync(`${RR}${f}`, 'utf8')) : null);
const TA = doc('ta-anh.json') && { ...doc('ta-anh.json'), ...doc('ghep.json') };
const taCua = (p) => TA?.[`${n}:${ten(p)}`]?.replace(/\{@?([a-z]+)(?:[-.]([a-z-]+))?\}/g, (_, a, v) => a.toUpperCase() + (v ? ` (${v})` : ''));
const ps = S.panels.filter((p) => !p.reuse && existsSync(`${dir}/out/${ten(p)}.png`) && (!chi.length || chi.includes(ten(p))));
if (!ps.length) { console.error('Không có khung nào để chấm'); process.exit(1); }
const OUT = `tools/ve-anh/out/cham/${slug}-ch${pad(n)}`; rmSync(OUT, { recursive: true, force: true }); mkdirSync(OUT, { recursive: true }); // xóa lưới cũ để agent không chấm nhầm

// lưới 4 cột × 2 hàng, ô 320×480, nhãn tên khung phía trên (không đè lên ảnh)
const W = 320, H = 480, T = 24, C = 4, MOI = 8, luoi = [];
for (let k = 0; k < ps.length; k += MOI) {
  const nhom = ps.slice(k, k + MOI), rows = Math.ceil(nhom.length / C), c = [];
  for (const [i, p] of nhom.entries()) {
    const x = (i % C) * (W + 8), y = Math.floor(i / C) * (H + T + 8);
    c.push({ input: Buffer.from(`<svg width="${W}" height="${T}"><text x="4" y="18" font-size="18" font-family="Arial" font-weight="bold">${ten(p)}</text></svg>`), left: x, top: y });
    c.push({ input: await sharp(`${dir}/out/${ten(p)}.png`).resize(W, H, { fit: 'contain', background: '#fff' }).toBuffer(), left: x, top: y + T });
  }
  const f = `${OUT}/luoi-${luoi.length + 1}.jpg`;
  await sharp({ create: { width: C * (W + 8), height: rows * (H + T + 8), channels: 3, background: '#fff' } }).composite(c).jpeg({ quality: 80 }).toFile(f);
  luoi.push(f);
}
// tờ bản mẫu: mọi nhân vật có mặt, mỗi tấm cao 420
// chưa có tờ mẫu toàn thân (truyện vẽ máy Mac) thì lấy chân dung
const mauNv = (id) => ['default', 'portrait'].map((t) => `${RR}characters/${id}/${t}.png`).find((f) => existsSync(f));
const cast = [...new Set(ps.flatMap((p) => p.cast.map((c) => c.id)))].filter((id) => mauNv(id));
const vat = [...new Map(ps.flatMap(propsOf).map((v) => [v.id, v])).values()]; // đồ vật xuyên suốt có trong các khung
const anhMau = [...cast.map((id) => [id, mauNv(id)]), ...vat.filter((v) => !TA && existsSync(`${RR}props/${v.id}.png`)).map((v) => [v.id, `${RR}props/${v.id}.png`]), ...[...new Set(ps.map((p) => !TA && placeOf(p) && placeImg(placeOf(p), p)).filter(Boolean))].map((f) => [f.split('/').pop().replace('.png', ''), `${RR}${f}`])];
if (anhMau.length) {
  const tam = await Promise.all(anhMau.map(([, f]) => sharp(f).resize({ height: 420 }).toBuffer({ resolveWithObject: true })));
  let x = 0; const c = tam.map((t) => { const o = { input: t.data, left: x, top: T }; x += t.info.width + 8; return o; });
  x = 0; tam.forEach((t, i) => { c.push({ input: Buffer.from(`<svg width="${t.info.width}" height="${T}"><text x="4" y="18" font-size="18" font-family="Arial" font-weight="bold">${anhMau[i][0]}</text></svg>`), left: x, top: 0 }); x += t.info.width + 8; });
  await sharp({ create: { width: x, height: 420 + T, channels: 3, background: '#fff' } }).composite(c).jpeg({ quality: 80 }).toFile(`${OUT}/ban-mau.jpg`);
}
// khung có tay/đồ vật quan trọng: bắt buộc soi ảnh gốc
const TAY = /\b(hand|hands|finger|fingers|palm|holds?|holding|grip|grips|clasp|wrist|arm|arms|hug|hugs|touch|touches)\b/i;
const soi = ps.filter((p) => TAY.test(taCua(p) || p.action_en)).map(ten);
const ver = (c) => { const v = BIBLE[c.id]?.versions?.[c.version]; return v ? ` [${c.version}: ${v.replace(/^[^:]*:\s*/, '')}]` : ''; };
const CWD = process.cwd(); // agent chấm có thể đứng ở thư mục khác: mọi đường dẫn tuyệt đối
const lenh = `Bạn là giám khảo ảnh webtoon KHẮT KHE, chưa từng tham gia vẽ. Chỉ chấm, không sửa file nào. Làm ĐỦ và ĐÚNG THỨ TỰ các bước; bỏ bước nào thì bài chấm không được tính.

BƯỚC 1. Đọc hồ sơ nhân vật dưới đây và XEM tờ bản mẫu ${CWD}/${OUT}/ban-mau.jpg. Ghi nhớ mặt, tóc, dáng, trang phục, identity_keys của từng người.
BƯỚC 2. Xem lần lượt các lưới: ${luoi.map((f) => `${CWD}/${f}`).join(', ')} (nhãn trên mỗi ô = tên khung). Đối chiếu từng khung với ĐỀ BÀI của nó bên dưới.
BƯỚC 3. BẮT BUỘC mở ảnh gốc của các khung có tay/đồ vật để đếm tay và soi chi tiết: ${soi.map((t) => `${CWD}/${dir}/out/${t}.png`).join(', ') || '(không có)'}. Khung khác thấy nghi thì cũng mở ảnh gốc.
BƯỚC 4. Mỗi khung chấm HAI điểm thang 10: NQ = điểm NHẤT QUÁN (chỉ tiêu chí A), mục tiêu 9, đạt ≥ 8.5 (lệch nhỏ người đọc lướt không thấy); ĐIỂM CHUNG (cả A–E), đạt ≥ 8. NQ < 8.5 thì phải vẽ lại dù điểm chung cao. Lỗi nào cũng phải ghi:
  (A) NHẤT QUÁN MỌI THỨ (quan trọng nhất): đồ vật xuyên suốt đúng hình, màu, chi tiết như bản mẫu đồ vật; bối cảnh lặp lại đúng bố cục, đồ đạc, cửa, màu như ảnh mẫu bối cảnh (góc máy, giờ trong ngày được đổi); mặt, tóc, dáng, màu, trang phục đúng phiên bản ghi trong đề bài, đủ identity_keys; cùng một người phải trông như nhau ở MỌI khung và giống bản mẫu. Lệch là trừ nặng.
  (B) ĐÚNG ĐỀ BÀI: đúng người có mặt, đúng hành động, đúng đồ vật, đúng bối cảnh.
  (C) GIẢI PHẪU: mỗi người đúng 2 tay nối đúng vai, 5 ngón; không tay thừa, lơ lửng, dính nhau; không vết lạ trên mặt.
  (D) KHÔNG CHỮ ĐỌC ĐƯỢC (nét nguệch ngoạc, bong bóng mờ thì được).
  (E) NÉT VẼ ĐỒNG ĐỀU với các khung còn lại.

HỒ SƠ NHÂN VẬT
${cast.map((id) => `- ${id}: ${BIBLE[id]?.appearance_en || '(không có hồ sơ)'}\n  identity_keys: ${(BIBLE[id]?.identity_keys || []).join('; ')}`).join('\n')}

${vat.length ? `ĐỒ VẬT XUYÊN SUỐT (${TA ? 'giống mô tả' : 'phải giống bản mẫu đồ vật'} và giống nhau ở mọi khung)\n${vat.map((v) => `- ${v.id}: ${v.appearance_en}\n  keys: ${v.keys.join('; ')}`).join('\n')}\n\n` : ''}ĐỀ BÀI TỪNG KHUNG (truyện ${slug}, chương ${n})
${ps.map((p) => `[${ten(p)}] Nhân vật: ${p.cast.map((c) => c.id + ver(c)).join(', ') || 'không'}${taCua(p) ? `\n  Đề bài: ${taCua(p)}` : `\n  Hành động: ${p.action_en}\n  Bối cảnh: ${p.background_en}`}${!TA && placeOf(p) && placeImg(placeOf(p), p) ? ` (ảnh mẫu: ${placeImg(placeOf(p), p).split('/').pop().replace('.png', '')})` : ''}${propsOf(p).length ? `\n  Đồ vật: ${propsOf(p).map((v) => v.id).join(', ')}` : ''}`).join('\n')}

TRẢ LỜI ĐÚNG MẪU, NGẮN (≤ 300 chữ):
ĐÃ LÀM: bản mẫu ✓ | lưới ${luoi.length}/${luoi.length} ✓ | ảnh gốc đã mở: <liệt kê>
<khung>: NQ <x> | chung <y> — <tiêu chí A–E bị lỗi + lỗi cụ thể>   (chỉ ghi khung có NQ < 10 hoặc chung < 9; còn lại gộp 1 dòng "đạt hết: ...")
NHẤT QUÁN: <nhân vật nào lệch ở khung nào, hoặc "không lệch">
TRUNG BÌNH: NQ x.x, chung y.y | VẼ LẠI (NQ < 8.5 hoặc chung < 8): <danh sách + cách sửa 1 dòng mỗi khung, viết được thẳng vào prompt vẽ>
`;
writeFileSync(`${OUT}/lenh.txt`, lenh);
console.log(`${OUT}/lenh.txt · ${ps.length} khung · ${luoi.length} lưới · soi gốc ${soi.length} khung`);
