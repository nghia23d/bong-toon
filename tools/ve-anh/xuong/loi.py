# TRUYEN=<slug> python3 loi.py N [khung…]: in lời thoại gọn của một chương, mỗi khung một dòng (số bong bóng đếm từ 1, dùng cho sua_loi.py)
import json,sys,os
B=os.path.abspath(__file__).split('/tools/ve-anh/')[0]+'/'; TR=os.environ.get('TRUYEN','chay-truoc-bien')
n=int(sys.argv[1]); k=set(sys.argv[2:]); P=json.load(open(f'{B}truyen/{TR}/chapters/ch{n:02d}/script.json'))['panels']
for p in P:
    if k and p['image'] not in k: continue
    print(f"{n}:{p['image']}",' ‖ '.join(f"{i+1}[{d.get('who') or 'dẫn'}] {d['text']}" for i,d in enumerate(p['dialogue'])),p.get('sfx') and 'SFX '+str([s.get('text') if isinstance(s,dict) else s for s in p['sfx']]) or '')
