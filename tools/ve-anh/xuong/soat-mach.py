# soat-mach.py N [N …] : bộ soát MẠCH TRẠNG THÁI (bùn, ướt, rách, đồ đã mất, giờ trong đêm) → tools/ve-anh/out/mach/<slug>/
# TRUYEN=<slug> .may-ve/venv/bin/python tools/ve-anh/xuong/soat-mach.py 4 5 6 ; rồi giao agent mới: "Đọc <lenh.txt> và làm đúng từng bước. Không sửa file nào."
import json,os,sys
from PIL import Image,ImageDraw,ImageFont
B=os.path.abspath(__file__).split('/tools/ve-anh/')[0]+'/'; TR=os.environ.get('TRUYEN','chay-truoc-bien')
D=B if TR=='gio-nguoc' else f'{B}truyen/{TR}/'; R=f'{B}tools/ve-anh/out/mach/{TR}/'; os.makedirs(R,exist_ok=True)
H,COT,MOI=620,6,18; W=H*2//3; f=ImageFont.truetype('/System/Library/Fonts/Supplemental/Arial Bold.ttf',22)
def luoi(ra,ds):
    r=-(-len(ds)//COT); T=Image.new('RGB',(COT*(W+6),r*(H+6)),'white'); d=ImageDraw.Draw(T)
    for i,(t,p) in enumerate(ds):
        x,y=i%COT*(W+6),i//COT*(H+6)
        if os.path.exists(p): a=Image.open(p).convert('RGB'); a.thumbnail((W,H)); T.paste(a,(x,y))
        else: print('thiếu tranh',p)
        d.rectangle((x,y,x+16+len(t)*13,y+28),fill='black'); d.text((x+6,y+2),t,font=f,fill='yellow')
    T.save(ra,quality=86)
ch=[int(x) for x in sys.argv[1:]]; ten=''
for n in ch:
    c=f'{D}chapters/ch{n:02d}/'; P=json.load(open(c+'script.json'))['panels']
    dong=[f"{n}:{p['image']}  "+' ‖ '.join(f"{d.get('who') or 'dẫn'}: {d['text']}" for d in p['dialogue'])+''.join(f" [tiếng động: {s.get('text') if isinstance(s,dict) else s}]" for s in p.get('sfx') or []) for p in P]
    open(f'{R}loi-{n:02d}.txt','w').write('\n'.join(dong)+'\n')
    to=[]
    for k in range(0,len(P),MOI):
        ra=f'{R}ch{n:02d}-{"abcd"[k//MOI]}.jpg'; luoi(ra,[(p['image'],f"{c}out/{p['image']}.png") for p in P[k:k+MOI]]); to.append(ra)
    ten+=f'- Chương {n}: {R}loi-{n:02d}.txt ; '+' ; '.join(to)+f' ; ảnh gốc {c}out/XX.png\n'
open(R+'lenh.txt','w').write(f'''SOÁT MẠCH TRẠNG THÁI
Bạn là người soát tính liên tục (script supervisor) khó tính của một bộ truyện tranh. KHÔNG sửa file nào, KHÔNG chấm đẹp xấu.

Tài liệu:
{ten}
Làm từng chương một, theo đúng thứ tự khung:
1. Đọc file lời từng khung, rồi mở các lưới tranh (số khung ghi ở góc mỗi ô).
2. Ghi ra giấy nháp trạng thái của từng nhân vật và món đồ, khung nào đổi: áo quần (sạch, lấm bùn, ướt, rách, thêm hay mất món), tóc, vết thương, băng, đồ đang cầm, món đồ đã mất hay vỡ, thuyền xe nhà cửa, vị trí đứng, tay trái tay phải, giờ trong ngày, nước cạn hay ngập.
3. Tìm chỗ trạng thái đổi mà truyện không cho lý do. Ví dụ: khung trước lún bùn tới bụng, khung sau áo trắng tinh; khung trước đánh rơi đèn, khung sau lại cầm đèn; lời nói đêm mà tranh sáng như ngày.
4. Tìm chỗ lời nói một đằng, tranh vẽ một nẻo.

Lưu ý để khỏi báo nhầm: khung hồi tưởng và khung cảnh ở nơi khác không tính. Chương sau có thể là hôm sau: đọc lời để biết. Dải đen trên dưới là chừa chỗ cho chữ.
Khung nào nghi ngờ thì mở ảnh gốc để xác nhận trước khi báo. Chỉ báo điều đã nhìn thấy tận mắt.

TRẢ LỜI (tối đa 45 dòng, tiếng Việt, nặng trước nhẹ sau), mỗi dòng: chương:khung | trạng thái trước đó (khung nào) | tranh đang vẽ gì | sửa ngắn nhất (sửa tranh hay sửa lời). Cuối cùng ghi "ĐÃ XEM: …" liệt kê file đã mở.
''')
print('✓',R+'lenh.txt')
