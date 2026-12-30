# Bản cho người đọc lạ chấm lời: tranh tả ngắn + lời, kèm thang đếm lỗi ở docs/quy-trinh/2c-ten-va-loi.md mục D.
# TRUYEN=<slug> python3 tools/loi/cho-doc.py [chương…]  → tools/ve-anh/out/loi/<slug>/doc-NN-NN.txt, giao agent mới: "Đọc <file> rồi làm đúng như file dặn."
import importlib.util,os,re,sys,glob,json
H=os.path.dirname(os.path.abspath(__file__)); q=importlib.util.spec_from_file_location('l',H+'/in-loi.py'); l=importlib.util.module_from_spec(q); q.loader.exec_module(l)
cs=[int(a) for a in sys.argv[1:]] or sorted(int(d[-2:]) for d in glob.glob(l.D+'chapters/ch[0-9][0-9]')); ke=l.doc(l.D+'story/da-ke.json')
web=l.doc(l.B+f'src/data/{l.SL}.json'); luat=open(l.B+'docs/quy-trinh/2c-ten-va-loi.md').read(); D_=luat.split('## D.')[1].split('\nĐạt:')[0]
def sach(t):
    t=re.sub(r'(?m)^ch\d\d#title.*\n','',t); t=re.sub(r'(?m)^ch(\d\d)#hook \| ?(.*)$',r'(câu móc in ở CUỐI chương \1: "\2")',t); t=re.sub(r'(#\d+) \w+=',r'\1 ',t); return re.sub(r'(?m)( TRANH: .{230})\S*.*$',r'\1…',t)
than=sach('\n'.join(l.in_chuong(n) for n in cs)); tr='\n'.join(f'Chương {k}: {v}' for k,v in ke.items() if str(k).isdigit() and int(k)<cs[-1] and int(k) not in cs)
ten='\n'.join(f"- {c['name']}: {c.get('role','')}" for c in web.get('cast',[]))
o=f"""Bạn là một độc giả Việt 20 tuổi, hay đọc truyện tranh trên điện thoại, CHƯA TỪNG đọc truyện này. Bạn đọc nhanh, khó tính, không đoán hộ tác giả.
Dưới đây là truyện tranh "{web.get('title','')}" ở dạng chữ. Mỗi khung có dòng TRANH (tiếng Anh, tả thứ thấy trong tranh) rồi tới các bóng thoại theo thứ tự đọc. "[ngoài khung]" là người nói không có mặt trong tranh (trên web có ghi tên cạnh bóng thoại). Chỉ đọc file này, đọc cho HẾT (dài thì đọc nhiều lượt), không mở file khác, không sửa gì.
Trang giới thiệu truyện ghi: {web.get('tagline','')} {' '.join(web.get('long') or [])}
Nhân vật ghi ở trang giới thiệu:
{ten}
{('Các chương trước, kể lại:'+chr(10)+tr) if tr else ''}
{than}

===== HẾT =====
THANG ĐIỂM{D_}

TRẢ LỜI bằng tiếng Việt, đúng mẫu, gọn:
1) KỂ LẠI: mỗi chương 2–3 câu theo ý bạn hiểu. Chỗ nào phải đoán ghi "(đoán)".
2) CHỖ VẤP: từng dòng "[ch01-p05#0] chép câu | cột nào bị trừ | vì sao vấp | câu thay viết sẵn, tối đa 18 chữ, đúng giọng người nói". Ghi hết, đừng gộp, đừng bịa cho đủ. Chương nào sạch thì ghi "chương N: không có".
3) BẢNG ĐIỂM mỗi chương một dòng: chương | dễ hiểu | tự nhiên | hợp người hợp cảnh | cuốn. Ba cột đầu tính đúng bằng 10 trừ các chỗ đã ghi ở mục 2.
4) CẢ TRUYỆN: giọng các nhân vật có phân biệt được không; điều gì làm bạn muốn bỏ giữa chừng (nếu có); tên nhân vật nào khó nhớ hay dễ lẫn.
"""
r=l.B+f'tools/ve-anh/out/loi/{l.SL}/doc-{cs[0]:02d}-{cs[-1]:02d}.txt'; open(r,'w').write(o); print(r,len(o),'chữ cái')
