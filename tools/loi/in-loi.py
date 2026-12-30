# In toàn bộ lời của một truyện ra file chữ để biên tập: mỗi khung một dòng tả tranh ngắn, rồi từng bóng thoại có số thứ tự.
# TRUYEN=<slug> python3 tools/loi/in-loi.py [chương…]  → tools/ve-anh/out/loi/<slug>/goc.txt   (bỏ trống = mọi chương)
# Sửa lời: viết file chNN.txt cùng thư mục, mỗi dòng "ch01-p05#0 | lời mới", rồi chạy tools/loi/ap-loi.py. Cách ghi đầy đủ ở đầu file đó.
import json,re,sys,os,glob
B=os.path.abspath(__file__).split('/tools/loi/')[0]+'/'; SL=os.environ.get('TRUYEN','gio-nguoc'); D=B if SL=='gio-nguoc' else B+f'truyen/{SL}/'
def doc(f): return json.load(open(f)) if os.path.exists(f) else {}
T={**doc(D+'ta-anh.json'),**doc(D+'ghep.json')}; W=doc(D+'world.json').get('anime',{}).get('vat',{})
SO=doc(D+'so-tay.json')   # tranh sổ tay viết bằng chữ (tools/ve-anh/so-tay.mjs)
ten={i:doc(D+f'characters/{i}/bible.json').get('name',i) for i in os.listdir(D+'characters')}; ten.update(doc(D+'truyen.json').get('ten_phu',{}))
def canh(k,p):
    if k in T:
        t=re.sub(r'\{@([a-z0-9-]+)\}',lambda m:str(W.get(m[1],m[1])).split(',')[0],T[k]); t=re.sub(r'\{([a-z]+)(-[a-z]+)?(\.[a-z0-9]+)?\}',lambda m:ten.get(m[1],m[1]),t)
    else: t=', '.join(ten.get(i['id'],i['id'])+(f" ({i['expression']})" if i.get('expression') else '') for i in p.get('cast') or [])+'. '+p.get('action_en','')
    return t if len(t)<420 else t[:420]+'…'
def in_chuong(n):
    s=doc(D+f'chapters/ch{n:02d}/script.json'); L=[f"\n===== CHƯƠNG {n}: {s['title']} =====",f"ch{n:02d}#title | {s['title']}",f"ch{n:02d}#hook | {s.get('hook') or ''}"]
    for p in s['panels']:
        k=f"{n}:{p.get('image') or p['id']}"; L.append(f"\n[{p['id']}] TRANH: {canh(k,p) if not p.get('reuse') else 'phóng lại khung '+p['reuse']['from']}")
        if p['id'] in SO: q=SO[p['id']]; L.append('  (chữ viết trong tranh) '+q.get('tieuDe','')+': '+' / '.join([d[1] for d in q.get('dong',[])]+re.findall(r'>([^<>]{2,})<',q.get('soDo',''))))
        for i,d in sorted(enumerate(p['dialogue']),key=lambda a:(a[1]['y'],a[0])):   # mắt đọc từ trên xuống: xếp theo y, số thứ tự # vẫn là số trong kịch bản
            w=d.get('who') or 'lời dẫn'; L.append(f"  #{i} {w if w in('lời dẫn','all') else w+'='+ten.get(w,w)}{'' if d['type']=='say' else ' ('+d['type']+')'}{' [ngoài khung]' if d.get('off') else ''} | {d['text']}")
        for x in p.get('sfx') or []: L.append(f"  (tiếng động) {x['text']}")
    return '\n'.join(L)
if __name__=='__main__':
    cs=[int(a) for a in sys.argv[1:]] or sorted(int(d[-2:]) for d in glob.glob(D+'chapters/ch[0-9][0-9]'))
    o=B+f'tools/ve-anh/out/loi/{SL}'; os.makedirs(o,exist_ok=True); t='\n'.join(in_chuong(n) for n in cs); open(o+'/goc.txt','w').write(t); print(o+'/goc.txt',len(t),'chữ cái')
