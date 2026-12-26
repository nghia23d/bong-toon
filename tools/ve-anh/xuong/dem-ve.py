# Đếm công vẽ của một truyện từ sổ máy vẽ, để biết khung nào, chương nào tốn nhất: python3 tools/ve-anh/xuong/dem-ve.py [chương từ-đến]
import re,sys,collections as C,statistics as S
a,b=((int(x) for x in (sys.argv[1].split('-')*2)[:2]) if len(sys.argv)>1 else (1,99))
D=C.defaultdict(int); G=C.defaultdict(int); sua=giay=0
for l in open('.may-ve/ve.log',errors='ignore'):
    m=re.search(r'/ch(\d+)-(\w+)-h\d+\.png (\d+) giây',l)
    if m:
        c,k,g=int(m[1]),m[2],int(m[3])
        if a<=c<=b: D[c,k]+=1; G[c]+=g
    elif (m:=re.search(r'/k(\d+|d|\w+)/[^/]+\.png (\d+) giây',l)): sua+=1; giay+=int(m[2])
n=len(D); t=sum(D.values()); assert n,'chưa có dòng nào trong .may-ve/ve.log'
print(f'{n} khung, {t} bản vẽ: {t/n:.1f} bản mỗi khung, giữa {S.median(D.values()):g}, nhiều nhất {max(D.values())}; {sum(G.values())/3600:.1f} giờ. Sửa ảnh: {sua} lần, {giay/3600:.1f} giờ')
for c in sorted(G): v=[x for (i,_),x in D.items() if i==c]; print(f'  ch{c:02d}: {len(v)} khung, {sum(v)/len(v):.1f} bản/khung, {G[c]/3600:.1f} giờ')
print('Tốn nhất:',' '.join(f'{c}:{k}={x}' for (c,k),x in sorted(D.items(),key=lambda i:-i[1])[:12]))
