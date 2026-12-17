# Đo credit một đợt vẽ: cộng token các phiên Codex (cwd bong-toon) mới hơn file mốc, ghi 1 dòng vào logs/token.csv.
# Chạy: python3 tools/ve-anh/do-token.py <file mốc>   (gọi trước khi xóa log phiên)
import json, os, sys, glob, time
moc = os.path.getmtime(sys.argv[1]); pct = []; t = dict(phien=0, inp=0, cache=0, out=0, ve=0, xem=0)
for f in glob.glob(os.path.expanduser('~/.codex/sessions/**/*.jsonl'), recursive=True):
    if os.path.getmtime(f) <= moc: continue
    last, ve, xem, ok = None, 0, 0, False
    for l in open(f, errors='ignore'):
        if not ok and '"cwd":"' in l and 'bong-toon' in l: ok = True
        if '"custom_tool_call"' in l: ve += l.count('image_gen__imagegen('); xem += l.count('view_image(')
        if '"token_count"' in l:
            try:
                pl = json.loads(l)['payload']; i = pl.get('info'); last = i['total_token_usage'] if i else last
                u = ((pl.get('rate_limits') or {}).get('primary') or {}).get('used_percent')
                if u is not None and ok: pct.append(u)  # % hạn mức 5h: cách duy nhất thấy được credit ẢNH
            except Exception: pass
    if not ok or not last or not last['input_tokens']: continue
    t['phien'] += 1; t['inp'] += last['input_tokens']; t['cache'] += last['cached_input_tokens']; t['out'] += last['output_tokens']; t['ve'] += ve; t['xem'] += xem
# credit chữ theo bảng giá workspace (125 / 31.25 / 250 credit mỗi 1M token); credit ảnh không có trong log
chu = (t['inp'] - t['cache']) * 125e-6 + t['cache'] * 31.25e-6 + t['out'] * 250e-6
dong = f"{time.strftime('%Y-%m-%d %H:%M')},{t['phien']} phiên,{t['ve']} lệnh vẽ,{t['xem']} lần xem,{t['inp']//1000}K vào ({t['cache']//1000}K cache),{t['out']//1000}K ra,~{chu:.0f} credit chữ,~{chu/max(t['ve'],1):.1f}/lệnh vẽ,hạn mức {min(pct, default=0):.0f}%→{max(pct, default=0):.0f}% (~{(max(pct, default=0)-min(pct, default=0))/max(t['ve'],1):.2f}%/lệnh vẽ)"
os.makedirs('logs', exist_ok=True); open('logs/token.csv', 'a').write(dong + '\n'); print(dong)
