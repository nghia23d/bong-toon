# Người lạ đọc BẢN CHỮ trước khi vẽ: mỗi khung một đoạn "thấy gì" + lời, kèm câu hỏi. Rẻ hơn vẽ xong mới biết khó hiểu.
# TRUYEN=<slug> python3 tools/ve-anh/doc-chu.py 12 13 14  → tools/ve-anh/out/doc/<slug>-chu-12-14.txt, giao agent mới: "Đọc <file> và làm đúng từng bước. Không sửa file nào."
# Lời lấy từ .may-ve/ve-lai/kich-ban/chNN.json nếu có (bản sắp vẽ), không thì chapters/chNN/script.json. Cảnh lấy từ ta-anh.json, ghep.json đè lên.
import json,re,sys,os
B=os.path.abspath(__file__).split('/tools/ve-anh/')[0]+'/'; TR=os.environ.get('TRUYEN','chay-truoc-bien'); D=B+f'truyen/{TR}/'; cs=[int(a) for a in sys.argv[1:]]
def doc(f,md={}): return json.load(open(f)) if os.path.exists(f) else md
T={**doc(D+'ta-anh.json'),**doc(D+'ghep.json')}; ke=doc(D+'story/da-ke.json'); ten={}
for i in os.listdir(D+'characters'):
    b=doc(D+f'characters/{i}/bible.json'); ten[i]=b.get('name',i)
ten={**doc(D+'truyen.json').get('ten_phu',{}),**ten}   # người phụ không có bible: truyen.json → ten_phu
W=doc(D+'world.json').get('anime',{}).get('vat',{})
def canh(k):
    t=re.sub(r'\{@([a-z0-9-]+)\}',lambda m:W.get(m[1],m[1]),T.get(k,'(chưa tả cảnh)')); return re.sub(r'\{([a-z]+)(-[a-z]+)?(\.[a-z0-9]+)?\}',lambda m:ten.get(m[1],m[1]),t)
L=[]
for c in cs:
    f=B+f'.may-ve/ve-lai/kich-ban/ch{c:02d}.json'; P=doc(f if TR=='chay-truoc-bien' and os.path.exists(f) else D+f'chapters/ch{c:02d}/script.json')['panels']; L.append(f'\n===== CHƯƠNG {c} =====')
    for p in P:
        k=f"{c}:{p['image'] or p['id']}"; x=f"{p.get('shot','')}. {', '.join(ten.get(i['id'],i['id'])+' ('+i.get('expression','')+')' for i in p.get('cast') or [])}. {p.get('action_en','')}. Place: {p.get('background_en','')[:90]}{' (ghép sau khi vẽ: '+p['kim']+')' if p.get('kim') else ''}"   # truyện mới tả cảnh ngay trong script.json
        L.append(f"\n[{k}] THẤY: {canh(k) if k in T else x}")
        for d in p['dialogue']: w=d.get('who'); L.append(f"  {'(lời dẫn)' if not w else ('(mọi người)' if w=='all' else ten.get(w,w))}{' (nghĩ)' if d.get('type')=='inner' else ''}: {d['text']}")
        for s in p.get('sfx') or []: L.append(f"  (tiếng động) {s['text'] if isinstance(s,dict) else s}")
truoc='\n'.join(f'Chương {k}: {v}' for k,v in ke.items() if str(k).isdigit() and int(k)<cs[0])
o=f"""Bạn là một độc giả Việt 18 tuổi, hay đọc truyện tranh trên điện thoại, CHƯA TỪNG đọc truyện này. Bạn khó tính, đọc nhanh, không đoán hộ tác giả: chỗ nào phải đọc lại mới hiểu thì coi là khó hiểu.
Đây là bản chữ của một truyện tranh SẮP vẽ. Mỗi khung có dòng THẤY (tiếng Anh, tả thứ sẽ hiện trong tranh) và lời thoại. Chỉ đọc file này, không mở file khác, không sửa gì.

Các chương trước, kể lại:
{truoc}
{chr(10).join(L)}

TRẢ LỜI bằng tiếng Việt, đúng mẫu:
1) KỂ LẠI mỗi chương 5–7 câu. Chỗ nào phải đoán thì ghi "(đoán)".
2) CÂU KHÓ HIỂU: [khung] chép nguyên câu, vì sao khó, câu thay (ngắn, đúng giọng người nói). Không có thì ghi "không có".
3) LỜI KHÔNG KHỚP TRANH: [khung] lời nhắc thứ mà dòng THẤY không có, hoặc ngược lại; người đang ở đâu mà khung sau đã ở chỗ khác không rõ vì sao; đồ vật, vết thương, áo quần, giờ giấc không nối nhau.
4) LOGIC: chỗ nào bạn hỏi "sao họ không làm cách khác", "ủa sao biết". Chỉ nêu chỗ thật sự vấp.
5) KHUNG THỪA hoặc THIẾU: chỗ nào nhảy quá nhanh cần thêm một câu, chỗ nào lặp.
6) ĐIỂM từng chương (thang 10, lẻ 0,5, thẳng tay): Dễ hiểu / Lời tự nhiên / Cảm xúc / Muốn đọc tiếp. Mỗi điểm một câu lý do.
"""
logic=bool(os.environ.get('LOGIC'))   # LOGIC=1 … 1 2 … 14: chấm logic cả truyện thay vì đọc từng chương
if logic: o=f"""Bạn là biên tập viên truyện tranh khó tính, CHƯA TỪNG đọc truyện này, chuyên bắt lỗ hổng cốt truyện. Dưới đây là toàn bộ truyện, lời đã đăng. Mỗi khung có dòng THẤY (tiếng Anh, tả tranh) và lời. File dài, đọc cho HẾT bằng Read nhiều lượt (offset, limit). Không mở file khác, không sửa gì.
{chr(10).join(L)}

===== HẾT TRUYỆN =====
TRẢ LỜI bằng tiếng Việt, đúng mẫu:
ĐÃ ĐỌC: chương mấy tới chương mấy
1) Kể cả truyện trong 10 câu: ai làm gì, vì sao, bí mật là gì, kết ra sao.
2) LỖ HỔNG LOGIC, nặng trước nhẹ sau: [khung] chuyện gì, mâu thuẫn với [khung] nào (chép câu), vì sao người đọc sẽ hỏi, cách vá NHẸ NHẤT bằng một câu thoại hoặc lời dẫn (viết sẵn câu, ghi đặt ở khung nào). Trước khi ghi một lỗi, tìm lại trong truyện xem đã có câu trả lời chưa; có rồi thì bỏ. Xếp mỗi lỗi một mức: NẶNG (hỏng cú lật hay động cơ), VỪA (người đọc sẽ hỏi), NHẸ (ít ai để ý).
3) Bảng: luật thế giới (giờ giấc, ngày tháng, quy tắc riêng của truyện), động cơ của từng người, ai biết gì từ lúc nào. Chỗ nào không khớp thì nói.
4) ĐIỂM logic (thang 10, lẻ 0,5, thẳng tay): nhân quả / động cơ / thời gian / luật thế giới / TỔNG. Mỗi điểm một câu lý do, và nói rõ thiếu gì thì lên 9.
"""
r=B+f'tools/ve-anh/out/doc/{TR}-{'logic' if logic else 'chu'}-{cs[0]:02d}-{cs[-1]:02d}.txt'; os.makedirs(os.path.dirname(r),exist_ok=True); open(r,'w').write(o); print(r,len(o),'chữ cái')
