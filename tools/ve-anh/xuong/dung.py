# (chạy bằng .may-ve/venv/bin/python) dung.py N : dựng cả chương từ một bảng chữ .may-ve/ve-lai/dung/chNN.txt, mỗi dòng một khung:
#   XX hạt [tren=N] [duoi=N] [cat=Y] [catdau=Y] [sang=0.5] | 1 x y [than] | 2 x y | fx x y
# Nâng sáng ảnh hạt đó, nối nền tối, đặt bong bóng, chép sang chương nếu chương đã đưa sang. Dòng nào không đổi thì bỏ qua.
import sys,os,re,json,subprocess,shutil,filecmp
import cv2
from noi import noi
B=os.path.abspath(__file__).split('/tools/ve-anh/')[0]+'/'; TR=os.environ.get('TRUYEN','chay-truoc-bien'); M=B+'.may-ve/ve-lai/'; n=int(sys.argv[1]); c=f'ch{n:02d}'
X=f'{M}xong/{c}/'; O=B+f'truyen/{TR}/chapters/{c}/out/'; os.makedirs(X,exist_ok=True); fs=f'{X}.dung.json'; cu=json.load(open(fs)) if os.path.exists(fs) else {}
da=os.path.exists(f'{M}cu/{c}/script.json'); P={p['image']:p for p in json.load(open(f'{M}kich-ban/{c}.json'))['panels']}; dat=[]; moi=[]; thieu=[]
for l in open(f'{M}dung/{c}.txt'):
    l=l.split('#')[0].strip()
    if not l: continue
    dau,*bb=[x.strip() for x in l.split('|')]; k,h,*o=dau.split(); assert k in P,k
    dat+=[f'{k}.{b}' for b in bb if b]
    if len([b for b in bb if b and not b.startswith('fx')])!=len(P[k]['dialogue']): print('!! số bong bóng lệch',k,len(P[k]['dialogue']))
    f=f'{M}an{n:02d}/{c}-{k}-h{h}.png'
    if not os.path.exists(f): thieu.append(f'{k}:{h}'); continue
    khoa=dau+f' {os.path.getmtime(f):.0f} s2' # s2: đời của sang.py, đổi cách chỉnh sáng thì đổi số để dựng lại hết
    if cu.get(k)==khoa and os.path.exists(X+k+'.png'): continue
    if da and os.path.exists(O+k+'.png') and not (os.path.exists(X+k+'.png') and filecmp.cmp(O+k+'.png',X+k+'.png',False)): # tranh trong chương đã vá tay sau lần dựng trước: cất lại rồi mới đè
        os.makedirs(f'{M}truoc-dung/{c}',exist_ok=True); shutil.copy(O+k+'.png',f'{M}truoc-dung/{c}/{k}.png'); print('!! đè tranh đã vá, bản cũ ở truoc-dung:',k)
    o=dict(x.split('=') for x in o); muc=o.pop('sang',None) or ('0.7' if re.search(r'night|cold|dark|shadow',P[k]['scene_tint']) else '1.0')
    subprocess.run([B+'.may-ve/venv/bin/python',B+'tools/ve-anh/sang.py',f,X+k+'.png',muc],check=True)
    if o: cv2.imwrite(X+k+'.png',noi(cv2.imread(X+k+'.png'),**{a:int(b) for a,b in o.items()}))
    cu[k]=khoa; moi.append(k)
    if da: shutil.copy(X+k+'.png',O)
json.dump(cu,open(fs,'w')); subprocess.run([sys.executable,B+'tools/ve-anh/xuong/dat.py',str(n)],input='\n'.join(dat),text=True,check=True)
print('dựng',' '.join(moi) or 'không có gì mới','| thiếu ảnh',' '.join(thieu) or 'không')
