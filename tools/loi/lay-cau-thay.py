# Rút câu thay người đọc lạ đã viết sẵn trong bản chấm ra chNN.txt để áp bằng ap-loi.py. Đọc bảng in ra, bỏ câu không hợp bằng --bo rồi mới áp.
# TRUYEN=<slug> python3 tools/loi/lay-cau-thay.py cham-v3-a.md [--bo ch01-p05#0,ch02-p03#1]
import re,sys,os,collections
B=os.path.abspath(__file__).split('/tools/loi/')[0]+'/'; O=B+f"tools/ve-anh/out/loi/{os.environ['TRUYEN']}/"; bo=set(sys.argv[sys.argv.index('--bo')+1].split(',')) if '--bo' in sys.argv else set()
cu={}; k=None
for l in open(O+'goc.txt'):
    m=re.match(r'\[(ch\d\d-p\w+)\]',l); k=m[1] if m else k
    m=re.match(r'  #(\d+) (.*?) \| (.*)$',l)
    if m: cu[f'{k}#{m[1]}']=(m[2],m[3].strip())
ra=collections.OrderedDict(); q='["“”]'
for l in open(O+sys.argv[1]):
    m=re.search(r'\[(ch\d\d-p\w+#\d+)\]',l); f=[x.strip().strip('*`') for x in l.strip().split(' | ')]
    if not m or len(f)<4: continue
    t=f[-1]; g=re.match(r'^["“](.+)["”]\.?$',t)
    if not g or m[1] in ra or m[1] not in cu: print('  bỏ qua:',m[1],'|',t[:110]); continue
    t=g[1].strip()
    if len(t.split())>20: print('  dài quá:',m[1],t); continue
    if m[1] in bo: continue
    ra[m[1]]=t; print(f'{m[1]} {cu[m[1]][0].split("=")[-1]}: {cu[m[1]][1]}\n      → {t}')
for c in sorted({x[:4] for x in ra}): open(O+c+'.txt','w').write(''.join(f'{i} | {t}\n' for i,t in ra.items() if i[:4]==c))
