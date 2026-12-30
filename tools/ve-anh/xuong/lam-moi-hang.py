#!/usr/bin/env python3
# Sửa bible, world.json hay lời tả rồi mà hàng vẽ đã xếp từ trước: chạy file này để mọi dòng đang chờ lấy lời tả mới nhất.
# GOC=ke-muon-bong .may-ve/venv/bin/python tools/ve-anh/xuong/lam-moi-hang.py   (giữ nguyên thứ tự, hạt, đường dẫn; khung đã bỏ khỏi chương thì gỡ khỏi hàng)
import glob,importlib.util,json,os,re,sys
B=os.path.abspath(__file__).split('/tools/ve-anh/')[0]+'/'; M={}
for w in glob.glob(B+'truyen/*/world.json'):
    a=json.load(open(w)).get('anime')
    if a and os.path.exists(os.path.dirname(w)+'/ta-anh.json'): M.setdefault(a.get('thu',''),[]).append(w.split('/')[-2])
G=os.environ.get('GOC')   # hai truyện cùng không có thư mục nháp riêng: GOC=<slug> chọn truyện đang vẽ
for k,v in M.items():
    if len(v)>1 and G in v: M[k]=[G]
def nap(s):
    os.environ['TRUYEN']=s; q=importlib.util.spec_from_file_location('ra_'+s,B+'tools/ve-anh/xuong/ra-hang.py'); m=importlib.util.module_from_spec(q); q.loader.exec_module(m); return m
R={}; doi=bo=0
for f in sorted(glob.glob(B+'.may-ve/viec/*.anime-turbo.jsonl')):
    if os.path.basename(f).startswith('00-'): continue   # 00-…: lời tả viết tay cho một khung khó, để nguyên
    o=[]; cu=open(f).read()
    for l in cu.splitlines():
        d=json.loads(l); x=re.search(r'/ve-lai/(.*?)an(\d\d)/ch(\d\d)-(\w+)-h\d+\.png$',d['out'])
        if not x or len(M.get(x[1],[]))!=1: o.append(l); continue
        s=M[x[1]][0]; m=R.setdefault(s,None) or R.__setitem__(s,nap(s)) or R[s]; k=f'{int(x[3])}:{x[4]}'
        if k not in m.T: bo+=1; continue
        p=m.loi(int(x[3]),x[4],m.T[k]); doi+=p!=d['prompt']; d['prompt']=p; o.append(json.dumps(d,ensure_ascii=False))
    n=''.join(i+'\n' for i in o)
    if not o: os.remove(f)
    elif n!=cu: open(f+'.tam','w').write(n); os.replace(f+'.tam',f)   # thay hẳn tệp: máy đang vẽ gói này vẫn đọc bản cũ, không đọc trúng tệp dở
print(f'lời tả mới: {doi} dòng, bỏ {bo} dòng của khung không còn')
if any(len(v)>1 for v in M.values()): print('chưa phân biệt được (cùng thư mục nháp):',[v for v in M.values() if len(v)>1])
