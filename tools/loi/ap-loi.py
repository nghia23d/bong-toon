# Áp lời đã biên tập vào kịch bản. Chỉ đổi chữ, không đụng tranh, không đổi chỗ bóng thoại.
# TRUYEN=<slug> python3 tools/loi/ap-loi.py [--thu] [chương…]   (--thu: chỉ kiểm, không ghi)
# Đọc tools/ve-anh/out/loi/<slug>/chNN.txt. Mỗi dòng một việc, dấu # ở đầu dòng là ghi chú:
#   ch01-p05#0 | lời mới                      đổi lời bóng thoại số 0 của khung (số thứ tự theo goc.txt)
#   ch01-p05#0 | -                            bỏ bóng thoại đó
#   ch01-p05#+dau | lời dẫn mới               thêm lời dẫn ở đầu khung (đọc trước)
#   ch01-p05#+cuoi | lời dẫn mới              thêm lời dẫn ở cuối khung (đọc sau)
#   ch01-p05#+thoai | van,inner,50,86 | lời  thêm bóng thoại ở cuối khung: người nói, loại (say/shout/yell/inner/vong/sms), x = chỗ người nói đứng ngang theo %, y theo % (nhìn tranh rồi mới đặt)
#   ch01#title | …     ch01#hook | …          tên chương, câu móc cuối chương
#   ch01-p05#sfx | …                          đổi chữ tiếng động
# Lời cũ nằm trong kịch bản nguồn .may-ve/nguon/*/cNN.py thì đổi luôn ở đó, kẻo lần dựng sau mất lời mới.
import json,re,sys,os,glob
B=os.path.abspath(__file__).split('/tools/loi/')[0]+'/'; SL=os.environ.get('TRUYEN','gio-nguoc'); D=B if SL=='gio-nguoc' else B+f'truyen/{SL}/'
NGUON={'ke-muon-bong':'ke-muon-bong','soi-khong-that-hua':'soi','hai-tac-di-xin':'xin','lac-oi-tim-gium':'lac','phai-te':'te','trung-khong-chiu-no':'trung','hat-trung-thi-ve':'hat'}
thu='--thu' in sys.argv; cs=[int(a) for a in sys.argv[1:] if a.isdigit()]; O=B+f'tools/ve-anh/out/loi/{SL}/'; loi=[]; doi=sot=0
for f in sorted(glob.glob(O+'ch[0-9][0-9].txt')):
    n=int(f[-6:-4])
    if cs and n not in cs: continue
    g=D+f'chapters/ch{n:02d}/script.json'; raw=open(g).read(); s=json.loads(raw); P={p['id']:p for p in s['panels']}; K=[]; bo={}; them=[]
    for so,l in enumerate(open(f),1):
        l=l.strip()
        if not l or l.startswith('#'): continue
        m=re.match(r'^(ch\d\d)(-p\w+)?#(\S+)\s*\|\s*(.*)$',l)
        if not m or m[1]!=f'ch{n:02d}': loi.append(f'ch{n:02d} dòng {so}: không hiểu "{l[:60]}"'); continue
        k,t=m[3],m[4].strip()
        if not m[2]:
            if k not in('title','hook'): loi.append(f'dòng {so}: {k}?'); continue
            if s.get(k)!=t: K.append((s.get(k),t)); s[k]=t; doi+=1
            continue
        p=P.get(m[1]+m[2])
        if not p: loi.append(f'{m[1]}{m[2]}: không có khung này'); continue
        if t not in('-',) and k not in('sfx','+thoai') and len(t.split())>20: loi.append(f"{p['id']}#{k}: {len(t.split())} chữ, quá 20: {t}")
        if k=='sfx':
            if p['sfx']: K.append((p['sfx'][0]['text'],t)); p['sfx'][0]['text']=t; doi+=1
        elif k in('+dau','+cuoi'): them.append((p,k,t))
        elif k=='+thoai':
            m2=re.match(r'^(\w+),(\w+),([\d.]+),([\d.]+)(,off)?\s*\|\s*(.+)$',t)
            if not m2: loi.append(f"{p['id']}#+thoai: ghi 'người,loại,x,y | lời'"); continue
            if len(m2[6].split())>20: loi.append(f"{p['id']}#+thoai: quá 20 chữ")
            them.append((p,k,dict(who=m2[1],type=m2[2],text=m2[6],x=float(m2[3]),y=float(m2[4]),**({'off':True} if m2[5] else {}))))
        elif k.isdigit() and int(k)<len(p['dialogue']):
            d=p['dialogue'][int(k)]
            if t=='-': bo.setdefault(p['id'],[]).append(int(k)); K.append((d['text'],None))
            elif d['text']!=t: K.append((d['text'],t)); d['text']=t; doi+=1
        else: loi.append(f"{p['id']}#{k}: khung chỉ có {len(p['dialogue'])} bóng")
    for i,js in bo.items():
        for j in sorted(js,reverse=True): del P[i]['dialogue'][j]; doi+=1
    for p,k,t in them:
        if k=='+thoai': p['dialogue'].append(t); doi+=1; K.append((None,f"{p['id']}: {t['who']}: {t['text']}")); continue
        q=dict(who='',type='narr',text=t,x=50.0,y=2.0 if k=='+dau' else 98.0); p['dialogue'].insert(0 if k=='+dau' else len(p['dialogue']),q); doi+=1; K.append((None,f"{p['id']}{k}: {t}"))
    for p in s['panels']:
        if sum(d['type']!='narr' for d in p['dialogue'])>3: loi.append(f"{p['id']}: quá 3 bóng thoại")
    if thu or loi: continue
    ind=2 if raw.startswith('{\n  ') else (1 if raw.startswith('{\n ') else None); open(g,'w').write(json.dumps(s,ensure_ascii=False,indent=ind)+('\n' if raw.endswith('\n') else ''))
    if SL in NGUON:
        q=B+f'.may-ve/nguon/{NGUON[SL]}/c{n:02d}.py'
        if os.path.exists(q):
            t=open(q).read()
            for a,b in K:
                a1=None if a is None else next((x for x in(repr(a),"'"+a+"'",'"'+a+'"') if x in t),None)
                if b is not None and a1: t=t.replace(a1,repr(b),1)
                else: sot+=1
            open(q,'w').write(t)
print('\n'.join(loi) if loi else f"{'(thử) ' if thu else ''}đổi {doi} chỗ"+(f', {sot} chỗ phải sửa tay trong .may-ve/nguon' if sot else '')); sys.exit(bool(loi))
