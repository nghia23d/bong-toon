# Thẻ tên nhỏ trong bong bóng (trường "ten", hiện khi người nói ở ngoài khung): đổi theo tên mới. python3 tools/loi/doi-nhan.py  (chạy lại bao nhiêu lần cũng được)
import json,glob,os
B=os.path.abspath(__file__).split('/tools/loi/')[0]+'/'
T={'gio-nguoc':{'Sấm':'Rai','Khoa':'Kaji','Lốc':'Mochi','Bà Tư':'Bà Ume','Vy':'Nagi'},
'huong-cuoi':{'Vãn':'Quỳnh','Tô Vãn':'Quỳnh','Lục':'Bách','Lục Cảnh Thâm':'Bách','Giang':'Khiêm','Giang Dật':'Khiêm','Mạn':'Vani','Tiểu Mạn':'Vani'},
'ho-phai-thua':{'Cẩm':'Quyên','Thừa':'Bờm','Lộc':'Tỵ','Mạnh':'Hoạch','Bưu':'Hoạch','Phụ chính':'Tể tướng'},
'muoi-ngay-huu-thu':{'Tiên':'Yên Chi','Khúc Tiên':'Yên Chi','Diễn':'Bùi Diễn','Hạc':'Vân Tùng','Thôi':'Vân Tùng','Thôi Vân Hạc':'Vân Tùng','Vân Hạc':'Vân Tùng','Đông Qua':'Màn Thầu','Phúc':'Bính'},
'chay-truoc-bien':{'Hến':'Yến','Tép':'Xu','Khơi':'Anh Phong','Anh Khơi':'Anh Phong','Nhâm':'Thạch','Chú Bảy':'Chú Hậu','Út Lượm':'Út Quý','Bà Cân':'Bà Gấm'},
'thue-anh-xin-loi-em':{'Ngân':'Khuê','Tín':'Ngôn','Bà Tư':'Bà bán rau'},
'ngay-mai-co-an':{'Uyên':'Trâm','Hiển':'Toàn','Ông Thọ':'Ông Ngọ','Kỳ Yên':'Kỳ Phương','Bác Bách':'Bác Rạng','Loa':'Mỏ Cam','Phúc':'Toàn','Ông Lộc':'Ông Bửu','Lộc':'Ông Bửu','Hạnh':'Cô thư ký'},
'ke-muon-bong':{'Mun':'Haru','Dương':'Haru','Thầy Dù':'Thầy Kumo','Thầy Vũ':'Thầy Kumo','Hạc':'Rin','Lặng':'Shiro'},
'soi-khong-that-hua':{'Rưỡi':'Kai','Lang':'Kai','Mơ':'Suzu','Lưu Ly':'Suzu','Khế':'Ông Zen','Mặc Khế':'Ông Zen','Zen':'Ông Zen','Mầm':'Hana'},
'hai-tac-di-xin':{'Chỉ':'Gòn','Bống':'Nhím'},
'lac-oi-tim-gium':{'Nhớ':'Trí','Cẩn':'Chi Li','Mẹ Nhớ':'Mẹ Trí'},
'phai-te':{'Lỳ':'Cù Lì','Ghi':'Bút Sa','Mầm':'Bé Quạu','Cô Non':'Chị Xíu'},
'trung-khong-chiu-no':{'Đậu':'Út Đậu','Diều':'Nga','Cúp':'Nga','Ông Tư':'Ông Mười','Tí':'Khoai','Tí Trâu':'Khoai','Bảnh':'Con nhà giàu'},
'hat-trung-thi-ve':{'Hò':'Sơn Ca','Vang':'Chòe','Bà Sáu':'Bà Phượng','Ngà':'Én','Na':'Oanh','Cô Sương':'Cô Loan','Ông Bảy':'Ông Két','Phệ':'Vua ngủ gật'}}
for s,m in T.items():
    n=0; con=set()
    for f in glob.glob(B+('chapters' if s=='gio-nguoc' else f'truyen/{s}/chapters')+'/*/script.json'):
        t=open(f).read(); d=json.loads(t); c=0
        for p in d['panels']:
            for q in p['dialogue']:
                if q.get('ten') in m: q['ten']=m[q['ten']]; c+=1
                if q.get('ten'): con.add(q['ten'])
        if c: n+=c; ind=2 if t.startswith('{\n  ') else (1 if t.startswith('{\n ') else None); open(f,'w').write(json.dumps(d,ensure_ascii=False,indent=ind)+('\n' if t.endswith('\n') else ''))
    print(s,n,sorted(con))
# bóng của người ngoài khung mà thiếu thẻ tên (thường là bóng mới thêm): lấy tên trong hồ sơ. Chỉ các truyện vẽ sau 28/12/2026, truyện cũ dùng cách khác.
NGAN={'phai-te':{'lan':'Thầy Lăn','tru':'Trụ'},'soi-khong-that-hua':{'khe':'Ông Zen'},'hai-tac-di-xin':{'chi':'Gòn','lua':'Lụa'},'lac-oi-tim-gium':{'nho':'Trí'},'trung-khong-chiu-no':{'dieu':'Nga'},'hat-trung-thi-ve':{'vang':'Chòe'}}
for s,m in NGAN.items():
    D=B+f'truyen/{s}/'; ten={i:json.load(open(D+f'characters/{i}/bible.json')).get('name',i) for i in os.listdir(D+'characters') if os.path.exists(D+f'characters/{i}/bible.json')}; ten.update(json.load(open(D+'truyen.json')).get('ten_phu',{})); ten.update(m); n=0
    for f in glob.glob(D+'chapters/*/script.json'):
        t=open(f).read(); d=json.loads(t); c=0
        for p in d['panels']:
            for q in p['dialogue']:
                if q.get('off') and not q.get('ten') and q['type'] in('say','shout','yell') and q.get('who') in ten: q['ten']=ten[q['who']]; c+=1; print('  thêm thẻ',p['id'],q['ten'],'|',q['text'][:40])
        if c: ind=2 if t.startswith('{\n  ') else (1 if t.startswith('{\n ') else None); open(f,'w').write(json.dumps(d,ensure_ascii=False,indent=ind)+('\n' if t.endswith('\n') else ''))
