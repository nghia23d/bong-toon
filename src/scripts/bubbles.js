// Tách bong bóng thoại bị đè nhau trong cùng khung: tọa độ % của kịch bản không biết bề rộng màn hình.
const GAP = 6;
const box = (el) => { const r = el.getBoundingClientRect(); const cy = r.top + r.height / 2; const h = el.offsetHeight; return { l: r.left + r.width / 2 - el.offsetWidth / 2, r: r.left + r.width / 2 + el.offsetWidth / 2, t: cy - h / 2, b: cy + h / 2 }; };
const hit = (a, b) => a.l < b.r && b.l < a.r && a.t < b.b + GAP && b.t < a.b + GAP;

function fix(cap) {
  const bs = [...cap.querySelectorAll('.bb')];
  if (!bs.length) return;
  cap.classList.add('bb-do'); // đo ở cỡ thật: hiệu ứng scale lúc chưa hiện làm lệch tâm
  bs.forEach((el) => { el.style.marginTop = el.style.marginLeft = el.style.width = ''; el.style.removeProperty('--tx'); el.style.removeProperty('--ty'); });
  // chữ xuống dòng thì hộp giữ nguyên bề rộng tối đa, hai bên trống hoác: thu hộp vừa dòng dài nhất
  for (const el of bs) {
    const r = document.createRange(); const ls = [...el.childNodes].flatMap((n) => { r.selectNodeContents(n); return [...r.getClientRects()]; }).filter((x) => x.width > 1); // đo từng mẩu chữ: tên người nói là khối rộng bằng cả hộp, đo gộp thì hộp không bao giờ thu lại
    if (new Set(ls.map((x) => Math.round(x.top))).size < 2) continue;
    const cs = getComputedStyle(el), tx = el.querySelector('b:not(.bb-ten),span') ? 0 : Math.max(...ls.map((x) => x.right)) - Math.min(...ls.map((x) => x.left));
    if (tx) el.style.width = Math.ceil(tx + parseFloat(cs.paddingLeft) + parseFloat(cs.paddingRight) + parseFloat(cs.borderLeftWidth) + parseFloat(cs.borderRightWidth)) + 1 + 'px';
  }
  const H = cap.getBoundingClientRect(), placed = [], E = 6;
  // tràn mép trái/phải: dịch thân bong bóng vào trong, đuôi dịch ngược lại để vẫn chỉ vào người nói
  for (const el of bs) {
    if (el.classList.contains('bb-narr')) continue;
    const b = box(el), le = el.dataset.than ? ((+el.dataset.than - parseFloat(el.style.getPropertyValue('--x'))) / 100) * H.width : 0; // than: thân bong bóng đặt ở chỗ khác người nói (né mặt), đuôi vẫn ở x
    b.l += le; b.r += le; const dx = le + (b.l < H.left + E ? H.left + E - b.l : b.r > H.right - E ? H.right - E - b.r : 0);
    if (!dx) continue;
    const lim = el.offsetWidth / 2 - 18;
    const tx = Math.max(-lim, Math.min(lim, -dx)), bo = (parseFloat(getComputedStyle(el).borderTopLeftRadius) || 50) / 100, rx = bo * el.offsetWidth, u = Math.max(0, Math.abs(tx) - (el.offsetWidth / 2 - rx)) / rx;
    el.style.marginLeft = dx + 'px'; el.style.setProperty('--tx', tx + 'px');
    if (el.matches('.bb-say:not(.bb-card)')) el.style.setProperty('--ty', bo * el.offsetHeight * (1 - Math.sqrt(1 - u ** 2)) + 'px'); // viền cong: đuôi rơi vào đoạn bo góc thì phải nhích vào mới dính mép; đoạn thẳng ở giữa thì không (câu dài bo 34–42%, câu ngắn 50% là bầu dục)
  }
  // lời dẫn, thẻ tên xếp trước ở mép khung (hai lời dẫn cùng chỗ thì xếp chồng); bong bóng thoại né quanh chúng
  const order = [...bs.filter((e) => e.classList.contains('bb-narr')), ...bs.filter((e) => !e.classList.contains('bb-narr'))];
  for (const el of order) {
    const b = box(el); let dy = Math.max(0, H.top + E - b.t); b.t += dy; b.b += dy; // tràn đỉnh khung thì hạ xuống
    for (let guard = 0; guard < 6; guard++) {
      const o = placed.find((p) => hit(p, b));
      if (!o) break;
      const d = o.narr && o.t > H.top + H.height / 2 ? o.t - GAP - b.b : o.b + GAP - b.t; // vướng lời dẫn ở đáy thì né lên, vướng câu nói trước thì xuống dưới để không đảo thứ tự đọc
      dy += d; b.t += d; b.b += d;
    }
    el.style.marginTop = dy ? dy + 'px' : '';
    b.narr = el.classList.contains('bb-narr'); placed.push(b);
  }
  // tràn đáy khung thì đẩy cả nhóm nửa dưới lên
  const over = Math.max(...placed.map((p) => p.b)) - (H.bottom - GAP);
  const mid = H.top + H.height / 2;
  if (over > 0) order.forEach((el, i) => { if (placed[i].b > mid && !el.classList.contains('bb-narr')) el.style.marginTop = (parseFloat(el.style.marginTop) || 0) - over + 'px'; });
  cap.classList.remove('bb-do');
}

const caps = () => document.querySelectorAll('.panel figcaption');
if (caps().length) {
  // bong bóng đổi cỡ (font tải xong, xoay màn hình, đổi bề rộng) thì căn lại đúng khung đó
  const due = new Set(); let raf = 0;
  const ro = new ResizeObserver((es) => { es.forEach((e) => due.add(e.target.closest('figcaption'))); if (!raf) raf = requestAnimationFrame(() => { raf = 0; due.forEach(fix); due.clear(); }); });
  document.querySelectorAll('.panel figcaption .bb').forEach((b) => ro.observe(b));
}
