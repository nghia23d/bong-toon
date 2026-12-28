# Ghép kim đồng hồ và số vào khung đã vẽ (máy vẽ không vẽ đúng giờ được). Mặt đồng hồ phải vẽ TRỐNG, không kim.
# TRUYEN=<slug> .may-ve/venv/bin/python tools/ve-anh/ghep-kim.py ch08-p08 [...]   (không ghi khung nào = ghép hết khung có trong kim.json)
# truyen/<slug>/kim.json: { "ch08-p08": [
#   {"x":.21,"y":.48,"rx":.09,"ry":.085,"xoay":-8,"gio":"20:04"},            mặt đồng hồ: tâm, bán kính ngang/dọc (tỉ lệ theo bề ngang ảnh), góc nghiêng, giờ
#   {"x":.80,"y":.50,"chu":"20:00","co":.05,"xoay":4,"mau":"#dff6f2"} ] }     số trên màn hình, tờ lịch: tâm, cỡ chữ, màu
# Thêm "nen": "#f3e6d2" để phủ kim, số máy vẽ lỡ vẽ sẵn (với "chu" thì kèm "rong", "cao" của ô phủ, tỉ lệ theo bề ngang).
# Bản chưa ghép giữ ở out/<ảnh>.goc.png, nên chạy lại bao nhiêu lần cũng được.
import json,os,sys,math,shutil
from PIL import Image,ImageDraw,ImageFont
B=os.path.abspath(__file__).split('/tools/ve-anh/')[0]+'/'; D=B+f"truyen/{os.environ['TRUYEN']}/"; K=json.load(open(D+'kim.json')); Z=4
def font(c):
    for f in ('/System/Library/Fonts/Supplemental/Arial Bold.ttf','DejaVuSans-Bold.ttf'):
        try: return ImageFont.truetype(f,c)
        except OSError: pass
    return ImageFont.load_default(c)
def goc(gio):
    h,m=map(int,gio.split(':')); return (h%12*30+m*.5, m*6)
def mat(k,W):      # một lớp trong suốt có kim, đã bóp theo hình bầu dục và xoay
    R=int(k['rx']*W*Z); o=Image.new('RGBA',(2*R,2*R)); d=ImageDraw.Draw(o); mau=k.get('mau','#1b2326')
    if k.get('nen'): d.ellipse((R*.24,R*.24,R*1.76,R*1.76),fill=k['nen'])   # máy vẽ lỡ vẽ kim: phủ màu mặt đồng hồ lên trước
    for g,dai,day in zip(goc(k['gio']),(.52,.80),(.085,.055)):
        a=math.radians(g); u=(math.sin(a),-math.cos(a)); v=(-u[1],u[0]); w=day*R; p=lambda t,s:(R+u[0]*t*R+v[0]*s,R+u[1]*t*R+v[1]*s)
        d.polygon([p(-.14,w*.8),p(-.14,-w*.8),p(dai*.9,-w*.55),p(dai,0),p(dai*.9,w*.55)],fill=mau)
    d.ellipse((R*.91,R*.91,R*1.09,R*1.09),fill=mau); return o.resize((max(2,int(2*k['rx']*W)),max(2,int(2*k['ry']*W))),Image.LANCZOS)
def chu(k,W):
    c=int(k['co']*W*Z); f=font(c); b=f.getbbox(k['chu']); o=Image.new('RGBA',(b[2]-b[0]+2*Z,b[3]-b[1]+2*Z)); ImageDraw.Draw(o).text((Z-b[0],Z-b[1]),k['chu'],font=f,fill=k.get('mau','#1b2326'))
    if k.get('nen'): p=Image.new('RGBA',(int(k['rong']*W*Z),int(k['cao']*W*Z)),k['nen']); p.alpha_composite(o,((p.width-o.width)//2,(p.height-o.height)//2)); o=p   # phủ bảng trước khi ghi số
    return o.resize((o.width//Z,o.height//Z),Image.LANCZOS)
def ghep(im,ds):
    im=im.convert('RGBA'); W,H=im.size
    for k in ds:
        l=(mat if 'gio' in k else chu)(k,W).rotate(-k.get('xoay',0),expand=True,resample=Image.BICUBIC); im.alpha_composite(l,(int(k['x']*W-l.width/2),int(k['y']*H-l.height/2)))
    return im.convert('RGB')
if __name__=='__main__':
    assert goc('20:04')==(242,24) and goc('6:00')==(180,0)
    for i in sys.argv[1:] or K:
        ch,p=i.split('-p'); f=f'{D}chapters/{ch}/out/{p}.png'; g=f[:-4]+'.goc.png'
        if not os.path.exists(f): print('chưa vẽ',i); continue
        if not os.path.exists(g): shutil.copy(f,g)
        ghep(Image.open(g),K[i]).save(f); print('đã ghép',i,[k.get('gio') or k['chu'] for k in K[i]])
