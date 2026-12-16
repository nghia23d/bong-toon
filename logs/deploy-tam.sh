#!/usr/bin/env bash
# Deploy khi Hương Cuối còn khung chưa vẽ lại: khung nào chưa có ảnh mới thì tạm dùng ảnh cũ gần nhất (cùng số khung) lúc build, xong trả kịch bản về như cũ.
cd ~/bong-toon
python3 - <<'PY'
import json,glob,os,re
for p in glob.glob('truyen/huong-cuoi/chapters/ch*/script.json'):
    d=json.load(open(p)); out=os.path.dirname(p)+'/out/'; doi=False
    for q in d['panels']:
        if q.get('reuse') or os.path.exists(out+q['image']+'.png'): continue
        cu=sorted(f[:-4] for f in os.listdir(out) if re.fullmatch(q['image'][:2]+r'[a-z]?\.png',f))
        if cu: q['image']=cu[-1]; doi=True
    if doi: json.dump(d,open(p,'w'),ensure_ascii=False,indent=2); open(p,'a').write('\n')
PY
git diff --stat truyen/huong-cuoi | tail -1
npm run deploy 2>&1 | tail -1
git checkout truyen/huong-cuoi/chapters/*/script.json
