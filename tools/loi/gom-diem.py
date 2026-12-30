# Gom điểm từ các bản chấm lời thành một bảng: python3 tools/loi/gom-diem.py  → logs/cham-loi-3012/diem.md (thấp nhất mỗi cột ở từng bản, và các ô dưới 9)
import re,glob,os
B=os.path.abspath(__file__).split('/tools/loi/')[0]+'/'; L=['# Điểm lời thoại, đợt rà 30/12/2026','','Thang đếm lỗi: `docs/quy-trinh/2c-ten-va-loi.md` mục D. Mỗi bản do một người đọc mới, chưa biết truyện. v1 là vòng đầu sau khi viết lại; các ô dưới 9 đều được sửa ở vòng sau.','','| Truyện | Bản | Chương | Dễ hiểu (thấp nhất) | Tự nhiên | Hợp người, cảnh | Cuốn | Ô dưới 9 |','| --- | --- | --- | --- | --- | --- | --- | --- |']
so=lambda x: float(x.replace(',','.'))
for d in sorted(glob.glob(B+'tools/ve-anh/out/loi/*/')):
    s=d.split('/')[-2]
    for f in sorted(glob.glob(d+'cham-v*.md')):
        R=[]
        for l in open(f):
            m=re.match(r'^\W*(?:Chương |ch0?)?(\d{1,2})\**\s*\|\s*\**([\d,.]+)\**\s*\|\s*\**([\d,.]+)\**\s*\|\s*\**([\d,.]+)\**\s*\|\s*\**([\d,.]+)',l.strip().lstrip('|').strip())
            if m: R.append((int(m[1]),*[so(m[i]) for i in range(2,6)]))
        if not R: L.append(f'| {s} | {os.path.basename(f)[5:-3]} | ? | | | | | |'); continue
        t=[min(r[i] for r in R) for i in range(1,5)]; ten=['dễ hiểu','tự nhiên','hợp','cuốn']
        thap=[f'ch{r[0]} {ten[i-1]} {r[i]:g}' for r in R for i in range(1,5) if r[i]<9]
        L.append(f'| {s} | {os.path.basename(f)[5:-3]} | {len(R)} | '+' | '.join(f'{x:g}' for x in t)+f" | {'; '.join(thap) or 'không'} |")
open(B+'logs/cham-loi-3012/diem.md','w').write('\n'.join(L)+'\n'); print('\n'.join(L[5:]))
