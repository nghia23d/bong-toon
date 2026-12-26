# to_anh.py <ra.jpg> <cột> <cao ô> <ảnh...> : bảng ảnh, mỗi ảnh vừa khít ô 2:3, có tên
import sys
from PIL import Image,ImageDraw,ImageFont
ra,c,H=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); F=sys.argv[4:]; W=H*2//3; r=-(-len(F)//c)
T=Image.new('RGB',(c*(W+6),r*(H+6)),'white'); d=ImageDraw.Draw(T); f=ImageFont.truetype('/System/Library/Fonts/Supplemental/Arial Bold.ttf',22)
for i,p in enumerate(F):
    a=Image.open(p).convert('RGB'); a.thumbnail((W,H)); x,y=i%c*(W+6),i//c*(H+6); T.paste(a,(x,y)); t=p.split('/')[-1][:-4]; d.rectangle((x,y,x+16+len(t)*13,y+28),fill='black'); d.text((x+6,y+2),t,font=f,fill='yellow')
T.save(ra,quality=88); print(T.size)
