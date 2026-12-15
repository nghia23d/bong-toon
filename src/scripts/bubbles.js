// Tách bong bóng thoại bị đè nhau trong cùng khung: tọa độ % của kịch bản không biết bề rộng màn hình.
const GAP = 6;
const box = (el) => { const r = el.getBoundingClientRect(); const cy = r.top + r.height / 2; const h = el.offsetHeight; return { l: r.left + r.width / 2 - el.offsetWidth / 2, r: r.left + r.width / 2 + el.offsetWidth / 2, t: cy - h / 2, b: cy + h / 2 }; };
const hit = (a, b) => a.l < b.r && b.l < a.r && a.t < b.b + GAP && b.t < a.b + GAP;

function fix(cap) {
  const bs = [...cap.querySelectorAll('.bb')];
  if (bs.length < 2) return;
  bs.forEach((el) => (el.style.marginTop = ''));
  const H = cap.getBoundingClientRect(), placed = [];
  for (const el of bs) {
    let b = box(el), dy = 0;
    for (let guard = 0; guard < 6; guard++) {
      const o = placed.find((p) => hit(p, b));
      if (!o) break;
      const d = o.b + GAP - b.t; dy += d; b.t += d; b.b += d;
    }
    el.style.marginTop = dy ? dy + 'px' : '';
    placed.push(b);
  }
  // tràn đáy khung thì đẩy cả nhóm nửa dưới lên
  const over = Math.max(...placed.map((p) => p.b)) - (H.bottom - GAP);
  const mid = H.top + H.height / 2;
  if (over > 0) bs.forEach((el, i) => { if (placed[i].b > mid) el.style.marginTop = (parseFloat(el.style.marginTop) || 0) - over + 'px'; });
}

const caps = () => document.querySelectorAll('.panel figcaption');
const run = () => caps().forEach(fix);
if (caps().length) {
  document.fonts?.ready.then(run);
  addEventListener('load', run);
  let t; addEventListener('resize', () => { clearTimeout(t); t = setTimeout(run, 150); });
}
