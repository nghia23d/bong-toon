# soat-prompt.py [chương hoặc 12:05 …]: bắt lỗi lời tả TRƯỚC khi vẽ. Luật chung ở đây, luật riêng từng truyện ở world.json → anime.soat
# mỗi luật: co = có chữ này (regex) mà thieu = không có chữ kia thì báo nhac; bỏ thieu = hễ có là báo; dau = chỉ xét câu đầu
import json,re,sys,os
B=os.path.abspath(__file__).split('/tools/ve-anh/')[0]+'/'; TR=os.environ.get('TRUYEN','chay-truoc-bien'); D=B+f'truyen/{TR}/'
CHUNG=[
 dict(co=r'\bOn the (left|right),? (is |stands |sits )?(a |an |the |one )?(\w+ )?(girl|boy|man|woman|captain|lady)\b',nhac='"On the left/right" cho người: tranh bị cắt hai ô. Tả "The girl: … The boy: …" rồi nối bằng một câu'),
 dict(co=r'side by side',thieu=r'one continuous background',nhac='"side by side": dễ ra ảnh chia đôi, thêm "one continuous background"'),
 dict(co=r'\b(duck|ducks|crown|crane|bat|seal|mole|swallow)\b',nhac='từ hai nghĩa, máy vẽ ra con vật hoặc vương miện: đổi chữ khác'),
 dict(co=r'\b(as (big|tall|large|wide) as a|looks? like an?)\b',nhac='ví von: máy vẽ luôn vật đem ra ví'),
 dict(co=r'\brows? of\b',thieu=r'\b(two|three|four|five|six)\b',nhac='"row of" mà không có số đếm: ra cả cánh đồng'),
 dict(co=r"\b(without|does not|doesn't|is not|isn't|are not|don't|never)\b",nhac='câu phủ định: tả thứ nhìn thấy, đừng tả thứ không có'),
 dict(co=r'(columns?|pillars?) of (sea )?water',nhac='ra cột đá: ghi "geyser of foaming sea water with spray"'),
 dict(co=r'^(?!.*(sky|background|indoors|interior|inside|cave|cavern|seabed|room|night|day\b|dawn|morning|dusk|sepia|scenery|dark))',nhac='câu đầu thiếu nơi chốn, giờ, nền: ra nền trắng trơn',dau=1),
 dict(co=r'\bcolu?mns? of light|glowing blue light.*close-up|close-up.*glowing blue light',nhac='cận mặt + "glowing blue light" ra lửa xanh',dau=1),
 dict(co=r'cupped (around|at the sides of|over) (his|her|their) mouth',nhac='"hands cupped around mouth": ra hai tay ngửa xin ăn. Đổi thành "both arms raised high above his head, arms up"'),
 dict(co=r'(villagers|people|grown-ups|crowd)[^.]{0,40} with (orange |red )?lanterns',thieu=r'plain of dark|holding|carrying',nhac='đám đông "with lanterns": ra dây đèn lồng phố hội. Ghi "holding round black hurricane lanterns" và tả rõ mặt đất phía sau'),
 dict(co=r'realistic|photo|3d render',nhac='nét nửa giống thật: đã bị chê'),
]
def soat(t,luat,ten=()):
    dau=re.match(r'[^.]*',t)[0]; o=[]
    for l in luat:
        s=dau if l.get('dau') else t
        if re.search(l['co'],s,re.I) and not ('thieu' in l and re.search(l['thieu'],t,re.I)): o.append(l['nhac'])
    # đếm người: thẻ đầu câu phải khớp số người được tả
    n=sum(int(x) for x in re.findall(r'\b(\d)(?:girl|boy)s?\b',dau)); nv=len(set(re.findall(r'\{([a-z]+)',t)))
    if n and nv>n: o.append(f'thẻ đầu câu đếm {n} người mà tả {nv} nhân vật')
    if re.search(r'solo(?! focus)',dau) and n>1: o.append(f'"solo" mà đếm {n} người')
    if n==0 and nv and not re.search(r'multiple|crowd|\d\+',dau): o.append('có nhân vật mà câu đầu thiếu thẻ đếm (1girl, 1boy…)')
    # thẻ đếm ghi 1girl trước thì phải tả người nữ trước, không là hai người đổi áo cho nhau (12:18)
    nu=re.search(r'The [^.:{]{0,60}\b(girl|woman|captain|lady|mother)\b[^.:{]{0,60}:',t); na=re.search(r'The [^.:{]{0,60}\b(boy|man)\b[^.:{]{0,60}:',t)
    if nu and na and re.search(r'girl.*boy',dau) and na.start()<nu.start(): o.append('tả người nam trước mà thẻ đếm ghi "1girl, 1boy": hai người đổi áo cho nhau. Tả người nữ trước')
    if n>3: o.append(f'{n} người có mặt rõ: dễ lẫn áo quần, nên chia khung hoặc cho quay lưng')
    if len(t)>1500: o.append(f'dài {len(t)} chữ cái: bớt còn một hành động chính, hai ba món đồ')
    o+=[f'có tên nhân vật "{x}": máy viết tên lên tranh' for x in ten if re.search(rf'(?<!\{{)\b{x}\b',t)]
    return o
# góc máy: người đọc chấm tranh dưới 8 nhiều lần vì "khung nào cũng một người đứng nhìn thẳng" (Kẻ Mượn Bóng chương 5, bảy vòng)
DONG=r'wide shot|from (above|below|behind|side)|over-the-shoulder|dynamic|dutch angle|foreshortening|high angle|low angle|profile|pov|peeking|running|jumping|falling|flying|midair|lying|throwing|fighting|extreme close-up|bowing|kneeling'
def chan_dung(t):   # một người, cỡ ngực hoặc mặt, nhìn thẳng, không góc không động tác
    dau=re.match(r'[^.]*',t)[0]; return bool(re.search(r'\b1(boy|girl)\b',dau) and not re.search(r'\b1girl, 1boy|no humans|focus',dau) and re.search(r'upper body|close-up|portrait|cowboy shot',dau) and not re.search(DONG,dau))
def goc_may(ks,T):
    o=[]; run=[]
    for k in ks+[None]:
        if k and chan_dung(T[k]): run.append(k); continue
        if len(run)>3: o.append(f'{run[0]} → {run[-1]}: {len(run)} khung liền đều một người nhìn thẳng. Đổi bớt: cảnh rộng thấy chỗ đứng, nhìn qua vai, góc thấp, cận tay, cận mắt')
        run=[]
    n=sum(chan_dung(T[k]) for k in ks); r=sum(bool(re.search('wide shot|scenery',re.match(r'[^.]*',T[k])[0])) for k in ks)
    if n>.45*len(ks): o.append(f'chương {ks[0].split(":")[0]}: {n}/{len(ks)} khung là chân dung nhìn thẳng, nên dưới 45%')
    if r<4: o.append(f'chương {ks[0].split(":")[0]}: chỉ {r} cảnh rộng, nên có ít nhất 4')
    return o
if __name__=='__main__':
    T=json.load(open(D+'ta-anh.json')); luat=CHUNG+json.load(open(D+'world.json')).get('anime',{}).get('soat',[]); n=0
    ten=[json.load(open(f'{D}characters/{i}/bible.json')).get('name','') for i in os.listdir(D+'characters') if os.path.exists(f'{D}characters/{i}/bible.json')]; ten=[x.split()[-1] for x in ten if x]
    sys.path.insert(0,B+'tools/ve-anh/xuong'); from mo_the import do_vat,nap; the=nap(TR)
    for k,t in T.items():
        t=do_vat(t,*the)
        if sys.argv[1:] and not (k in sys.argv[1:] or k.split(':')[0] in sys.argv[1:]): continue
        for m in soat(t,luat,ten): n+=1; print(f'{k}  {m}')
    C={}
    for k in T:
        if not sys.argv[1:] or k.split(':')[0] in sys.argv[1:]: C.setdefault(k.split(':')[0],[]).append(k)
    for ks in C.values():
        for m in goc_may(ks,T): n+=1; print('góc máy  '+m)
    print('✓ lời tả sạch' if not n else f'{n} chỗ cần xem'); sys.exit(1 if n else 0)
