# rap.py sang N [khung:hạt …]  : nâng sáng ảnh mới của chương N → ve-lai/xong/chNN/XX.png (mặc định hạt 7)
# rap.py dua N                 : cất ảnh cũ, chép ảnh mới và kịch bản mới vào chương
import sys,json,os,re,shutil,subprocess
B=os.path.abspath(__file__).split('/tools/ve-anh/')[0]+'/'; TR=os.environ.get('TRUYEN','chay-truoc-bien'); M=B+'.may-ve/ve-lai/'; viec,n=sys.argv[1],int(sys.argv[2]); c=f'ch{n:02d}'
P=json.load(open(f'{M}kich-ban/{c}.json'))['panels']; C=B+f'truyen/{TR}/chapters/{c}/'; X=f'{M}xong/{c}/'
if viec=='sang':
    os.makedirs(X,exist_ok=True); H=dict(a.split(':') for a in sys.argv[3:])
    for i,p in enumerate(P,1):
        k=p.get('image') or f'{i:02d}'
        if p.get('reuse') or (H and k not in H and os.path.exists(X+k+'.png')): continue
        f=f'{M}an{n:02d}/{c}-{k}-h{H.get(k,"7")}.png'
        if not os.path.exists(f): print('thiếu',k); continue
        muc='0.7' if re.search(r'night|cold|dark|shadow',p['scene_tint']) else '1.0'
        subprocess.run([B+'.may-ve/venv/bin/python',B+'tools/ve-anh/sang.py',f,X+k+'.png',muc],check=True)
else:
    thieu=[p for p in P if not p.get('reuse') and not os.path.exists(f"{X}{p['image']}.png")]; assert not thieu,[p['image'] for p in thieu]
    cu=f'{M}cu/{c}/'; assert not os.path.exists(cu); os.makedirs(cu)
    for f in os.listdir(C+'out'): shutil.move(C+'out/'+f,cu)
    shutil.copy(C+'script.json',cu)
    for f in os.listdir(X): shutil.copy(X+f,C+'out/')
    shutil.copy(f'{M}kich-ban/{c}.json',C+'script.json'); print('xong',c,len(P))
