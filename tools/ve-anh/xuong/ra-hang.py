# ra-hang.py <chương…|het> [khung=hạt,hạt …]: ta-anh.json + bible + thẻ nét → .may-ve/viec/<bậc>-chNN.anime-turbo.jsonl
# BAC=00-a40 đổi bậc trong hàng; HAT="7" hạt mặc định
import json,re,sys,os
B=os.path.abspath(__file__).split('/tools/ve-anh/')[0]+'/'; TR=os.environ.get('TRUYEN','chay-truoc-bien')
W=json.load(open(B+f'truyen/{TR}/world.json'))['anime']; T=json.load(open(B+f'truyen/{TR}/ta-anh.json'))
THU=W.get('thu','')   # thư mục ảnh nháp riêng của truyện (world.json → anime.thu, vd "soi/"), để không đè ảnh truyện khác
sys.path.insert(0,B+'tools/ve-anh/xuong'); from mo_the import do_vat,mo,nap; BI=nap(TR)[1]
MAT={'beautiful eyes','long eyelashes','small nose','light blush','soft light on face','glossy hair','smooth hair','large expressive anime eyes','beautiful detailed eyes','big sparkling eyes','big round sparkling eyes','bright evenly lit face','pale fair skin'}   # khung không người mà còn thẻ mặt, mắt thì đồ vật mọc mặt
def loi(c,k,t):
    t=do_vat(t,W,BI)
    dau=re.match(r'[^.]*',t)[0]
    bo=set(b for i in re.findall(r'\{([a-z]+)',t) for b in BI[i].get('bo',[]))
    if re.search(r'no humans|still life|(hands?|feet|boots?) focus|scenery',dau): bo|=MAT|({'fair glowing skin'} if 'no humans' in dau else set())
    if re.search(r'indoors|cave|cavern|interior|inside|flat light green|shed\b|kitchen|lamp room|stone tower',dau): net=W['trong']
    elif re.search(r'\bnight\b|\bdark\b|starry',dau) and not re.search(r'sepia|memory|\bday\b|morning|noon|sunset|sunlight|(golden|orange|blue|bright) sky',dau): net=W['dem']   # "mái ngói dark" giữa ban ngày không phải cảnh đêm
    else: net=W['dau']
    if re.search(r'no humans|very wide shot|tiny figures|silhouettes?\b',dau): bo|={x for x in net.split(', ') if re.search(r'\b(eyes|face|skin|blush|eyelashes)\b',x)}   # còn sót một thẻ mắt là hồ nước, con cá mọc mặt người (Sói 3:01, 3:08, 3:22)
    r=mo(t,W,BI); mot=not re.search(r'2boys|2girls|1girl, 1boy|1boy, 1girl|multiple|crowd',dau)
    if mot and re.search(r'\b(asleep|sleeping|unconscious|eyes closed|closed eyes|eyes shut)\b',t):   # người ngủ: gỡ mọi câu "beautiful eyes", "green eyes", không thì máy vẽ mắt mở (Kẻ Mượn Bóng 6:01, 6:05)
        bo|={x for x in net.split(', ') if x.endswith('eyes')}; r='closed eyes, eyes shut, long eyelashes, '+', '.join(x for x in r.split(', ') if not re.fullmatch(r'(?!closed)[a-z -]*eyes',x.strip()))
    return ', '.join(x for x in net.split(', ') if x not in bo)+', '+r
if __name__=='__main__':
    cs=[int(a) for a in sys.argv[1:] if a.isdigit()] or (sorted({int(k.split(':')[0]) for k in T}) if 'het' in sys.argv else sys.exit('thiếu số chương (hoặc "het")')); chon=dict(a.split('=') for a in sys.argv[1:] if '=' in a)
    H=os.environ.get('HAT','7').split()
    for c in cs:
        L=[]; os.makedirs(f'{B}.may-ve/ve-lai/{THU}an{c:02d}',exist_ok=True)
        for kk,t in T.items():
            cc,k=kk.split(':')
            if int(cc)!=c or (chon and k not in chon): continue
            for i,h in enumerate(chon[k].split(',') if chon else H):
                L.append((i,{'out':f'{B}.may-ve/ve-lai/{THU}an{c:02d}/ch{c:02d}-{k}-h{h}.png','prompt':loi(c,k,t),'rong':832,'cao':1248,'hat':int(h),'may':W['may']}))
        L=[v for _,v in sorted(L,key=lambda a:a[0])]   # hạt đầu của mọi khung đi trước: sớm có đủ một bộ để xem
        # chia gói 8 tranh (GOI=… để đổi): hàng vẽ chỉ chọn việc mới giữa hai gói, nên gói nhỏ thì việc gấp chen vào được ngay
        g=int(os.environ.get('GOI','8')); f=f"{B}.may-ve/viec/{os.environ.get('BAC','04')}-ch{c:02d}{'-lai' if chon else ''}"
        for i in range(0,len(L),g): open(f"{f}-{chr(97+i//g)}.anime-turbo.jsonl",'w').write(''.join(json.dumps(v,ensure_ascii=False)+'\n' for v in L[i:i+g]))
        print(os.path.basename(f),len(L),'tranh,',-(-len(L)//g),'gói')
