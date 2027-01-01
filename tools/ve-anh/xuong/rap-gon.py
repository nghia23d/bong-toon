# (chạy bằng .may-ve/venv/bin/python) TRUYEN=<slug> rap-gon.py N : ráp cả chương vẽ bằng máy Mac từ một bảng chữ, gọn hơn dung.py vì không cần kich-ban, cu, xong.
# Bảng: .may-ve/ve-lai/dat/<slug>-chNN.txt, mỗi dòng một khung:
#   XX hạt [mức nâng sáng, mặc định 1] | x y [than] | x y | fx x y      bong bóng theo đúng thứ tự trong kịch bản, x y là phần trăm khung
#   hạt ghi "va" thì lấy ảnh đã sửa tay ở .may-ve/ve-lai/va/chNN-XX.png
# world.json anime.mat_trang=1: tròng trắng bị tô xám thì kéo về trắng (mat_sang.py), khung nào sai kê ở mat_trang_bo {"7":["25"]}
# Ra: truyen/<slug>/chapters/chNN/out/XX.png (đã qua sang.py) và chỗ đặt bong bóng trong script.json (đánh dấu "dat": 1).
import sys,os,json
sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from mat_sang import tu_dong   # phải trước cv2
import cv2
from sang import sang
from da_lut import da_lut
B=os.path.abspath(__file__).split('/tools/ve-anh/')[0]+'/'; T=os.environ['TRUYEN']; n=int(sys.argv[1]); c=f'ch{n:02d}'; M=B+'.may-ve/ve-lai/'
_a=json.load(open(B+f'truyen/{T}/world.json'))['anime']; THU=_a.get('thu',''); DA=_a.get('da_sang',0); MT=_a.get('mat_trang',0)   # da_sang: kéo da ngăm thành da sáng cho cả truyện
D=B+f'truyen/{T}/chapters/{c}/'; O=D+'out/'; os.makedirs(O,exist_ok=True); S=json.load(open(D+'script.json')); P={p['image']:p for p in S['panels']}
fs=f'{M}dat/{T}-{c}.json'; cu=json.load(open(fs)) if os.path.exists(fs) else {}; moi=[]; thieu=[]; con=set(P)
MT_BO=(_a.get('mat_trang_bo') or {}).get(str(n),[])   # khung nào làm trắng tròng mắt bị sai thì kê ở đây
for l in open(f'{M}dat/{T}-{c}.txt'):
    l=l.split('#')[0].strip()
    if not l: continue
    dau,*bb=[x.strip() for x in l.split('|')]; k,h,*o=dau.split(); p=P[k]; con.discard(k)
    f=f'{M}{THU}va/{c}-{k}.png' if h=='va' else f'{M}{THU}an{n:02d}/{c}-{k}-h{h}.png'
    if not os.path.exists(f): thieu.append(f'{k}:{h}'); continue
    khoa=f'{dau} {os.path.getmtime(f):.0f}'+(' mt' if MT else '')
    if cu.get(k)!=khoa or not os.path.exists(O+k+'.png'): a=cv2.imread(f); a=da_lut(a,DA) if DA else a; a=tu_dong(a)[0] if MT and k not in MT_BO else a; cv2.imwrite(O+k+'.png',sang(a,float(o[0]) if o else 1.)); cu[k]=khoa; moi.append(k)
    j=0
    for b in bb:
        v=b.split()
        if v[0]=='fx': p['sfx'][0].update(x=float(v[1]),y=float(v[2])); continue
        q=p['dialogue'][j]; j+=1; q.update(x=float(v[0]),y=float(v[1])); q.pop('than',None)
        if len(v)>2: q['than']=float(v[2])
    if j!=len(p['dialogue']): print('!! số bong bóng lệch',k,j,len(p['dialogue']))
    p['dat']=1
json.dump(cu,open(fs,'w')); json.dump(S,open(D+'script.json','w'),ensure_ascii=False,indent=1)
print('ráp',' '.join(moi) or 'không có gì mới','| thiếu ảnh',' '.join(thieu) or 'không','| chưa có dòng',' '.join(sorted(con)) or 'không')
