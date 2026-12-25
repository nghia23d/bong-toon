# tờ trước/sau gửi Nghĩa: truoc_sau.py <ra.jpg> <cột cặp> ch:khung …
import sys,os; from PIL import Image,ImageDraw,ImageFont
B=os.path.abspath(__file__).split('/tools/ve-anh/')[0]+'/'; ra,cot,*K=sys.argv[1:]; cot=int(cot); w,h=300,450; F=ImageFont.truetype('/System/Library/Fonts/Supplemental/Arial Bold.ttf',20)
o=Image.new('RGB',(cot*(2*w+30)+10,((len(K)-1)//cot+1)*(h+42)+10),(245,244,240)); d=ImageDraw.Draw(o)
for i,k in enumerate(K):
    c,p=k.split(':'); x=10+i%cot*(2*w+30); y=10+i//cot*(h+42)
    for j,f in enumerate((f'{B}.may-ve/ve-lai/truoc-goal9/ch{c}/{p}.png',f'{B}truyen/chay-truoc-bien/chapters/ch{c}/out/{p}.png')):
        a=Image.open(f).convert('RGB'); s=min(w/a.width,h/a.height); a=a.resize((int(a.width*s),int(a.height*s)),Image.LANCZOS); o.paste(a,(x+j*(w+4),y+30)); d.text((x+j*(w+4)+4,y+4),('Trước' if j==0 else 'Sau')+f'  {int(c)}:{p}',fill=(190,60,40) if j==0 else (20,110,70),font=F)
o.save(ra,quality=88); print(o.size)
