#!/usr/bin/env python3
"""Đọc hạn mức Codex còn lại từ nhật ký phiên mới nhất trên máy (không gọi mạng, không tốn credit).
python3 tools/ve-anh/han-muc.py        in: <% cửa sổ 5 giờ đã dùng> <giây tới lúc cửa sổ mở lại> <% tuần đã dùng>
Cửa sổ đã qua giờ mở lại thì in 0 0."""
import glob, json, os, time
moi = None
for f in sorted(glob.glob(os.path.expanduser('~/.codex/sessions/*/*/*/*.jsonl')), key=os.path.getmtime)[-12:]:
    for l in open(f, errors='ignore'):
        if '"rate_limits"' not in l: continue
        try: d = json.loads(l)
        except ValueError: continue
        r = (d.get('payload') or {}).get('rate_limits') or {}
        if r.get('primary') and (moi is None or d['timestamp'] > moi[0]): moi = (d['timestamp'], r)
if not moi: print('0 0 0'); raise SystemExit
p, s = moi[1]['primary'], moi[1].get('secondary') or {}
con = int(p.get('resets_at', 0) - time.time())
print(*((round(p['used_percent']), con) if con > 0 else (0, 0)), round(s.get('used_percent', 0)))
