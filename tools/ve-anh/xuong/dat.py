# dat.py N [xong] <<< "ảnh.bóng x y [than|-]" ; "ảnh.fx x y": đặt bong bóng vào kịch bản v3 (và vào chương nếu đã đưa sang)
import json,sys,re,os
B=os.path.abspath(__file__).split('/tools/ve-anh/')[0]+'/'; TR=os.environ.get('TRUYEN','chay-truoc-bien'); R=B
n=int(sys.argv[1]); c=f'ch{n:02d}'; f=f'{R}.may-ve/ve-lai/kich-ban/{c}.json'; t=open(f).read(); d=json.loads(t)
th=len(re.search(r'\n( +)"',t)[1]); P={(p.get('image') or f'{i+1:02d}'):p for i,p in enumerate(d['panels'])}
for l in sys.stdin:
    q=l.split('#')[0].split()
    if not q: continue
    a,b=q[0].split('.'); p=P[a]; o=(p['sfx'] if b=='fx' else p['dialogue'])[0 if b=='fx' else int(b)-1]
    o['x'],o['y']=int(q[1]),int(q[2])
    if len(q)>3 and q[3]!='-': o['than']=int(q[3])
    else: o.pop('than',None)
    if 'than' in o and abs(o['than']-o['x'])>22: print('than xa quá',l)
s=json.dumps(d,ensure_ascii=False,indent=th)+('\n' if t.endswith('\n') else ''); open(f,'w').write(s)
if os.path.exists(f'{R}.may-ve/ve-lai/cu/{c}/script.json'): open(f'{R}truyen/{TR}/chapters/{c}/script.json','w').write(s); print('đã chép vào chương')
print('ok',n)
