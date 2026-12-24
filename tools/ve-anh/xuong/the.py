# the.py N [khung:hạt …] : thẻ soát từng khung (tranh có lưới %, dưới là lời tả + thoại) → ve-lai/the/chNN/XX-h7.jpg
import sys,json,os,glob,textwrap
from PIL import Image,ImageDraw,ImageFont
B=os.path.abspath(__file__).split('/tools/ve-anh/')[0]+'/'; TR=os.environ.get('TRUYEN','chay-truoc-bien')
n=int(sys.argv[1]); c=f'ch{n:02d}'; M=B+'.may-ve/ve-lai/'; S=M
P=json.load(open(f'{M}kich-ban/{c}.json'))['panels']; T=json.load(open(B+f'truyen/{TR}/ta-anh.json')); O=f'{S}the/{c}/'; os.makedirs(O,exist_ok=True)
f=ImageFont.truetype('/System/Library/Fonts/Supplemental/Arial.ttf',19); g=ImageFont.truetype('/System/Library/Fonts/Supplemental/Arial Bold.ttf',17)
H={}
for a in sys.argv[2:]: k,h=a.split(':'); H.setdefault(k,[]).append(h)
ra=[]
for i,p in enumerate(P,1):
    k=p.get('image') or f'{i:02d}'
    if p.get('reuse') or (H and k not in H): continue
    for h in H.get(k,['7']):
        v=f'{M}an{n:02d}/{c}-{k}-h{h}.png'
        if not os.path.exists(v): print('thiếu',k,h); continue
        im=Image.open(v).convert('RGB').resize((800,1200),Image.LANCZOS)
        L=[f'KHUNG {k} · hạt {h} · {p.get("scene_tint","")} · nhân vật: '+(', '.join(x['id']+('/'+x['version'] if x.get('version','default')!='default' else '') for x in p['cast']) or 'không')]
        L+=textwrap.wrap('CẢNH: '+p['action_en']+' | NỀN: '+p['background_en'],92)
        for j,b in enumerate(p['dialogue'],1): L+=textwrap.wrap(f"{j}. [{b['who'] or '-'}/{b['type']}{' NGOÀI KHUNG' if b.get('off') else ''}] «{b['text']}»  đang ở x{b['x']} y{b['y']}",88)
        for s in (p.get('sfx') or [])[:1]: L.append(f"TIẾNG: {s['text']} x{s['x']} y{s['y']}")
        o=Image.new('RGB',(800,1200+14+24*len(L)),'white'); o.paste(im,(0,0)); d=ImageDraw.Draw(o,'RGBA')
        for q in range(10,100,10):
            for (a,b) in (((q*8,0),(q*8,1200)),((0,q*12),(800,q*12))): d.line([a,b],fill=(255,255,255,70))
            d.text((q*8+2,2),str(q),font=g,fill=(255,255,0,255),stroke_width=2,stroke_fill='black'); d.text((2,q*12+2),str(q),font=g,fill=(255,255,0,255),stroke_width=2,stroke_fill='black')
        for j,l in enumerate(L): d.text((8,1208+24*j),l,font=f,fill='black')
        o.save(f'{O}{k}-h{h}.jpg',quality=82); ra.append(k)
print(O,len(ra))
