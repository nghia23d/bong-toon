# Ghép kim đồng hồ và số vào khung đã vẽ (máy vẽ không vẽ đúng giờ được). Mặt đồng hồ phải vẽ TRỐNG, không kim.
# TRUYEN=<slug> .may-ve/venv/bin/python tools/ve-anh/ghep-kim.py ch08-p08 [...]   (không ghi khung nào = ghép hết khung có trong kim.json)
# truyen/<slug>/kim.json: { "ch08-p08": [
#   {"x":.21,"y":.48,"rx":.09,"ry":.085,"xoay":-8,"gio":"20:04"},            mặt đồng hồ: tâm, bán kính ngang/dọc (tỉ lệ theo bề ngang ảnh), góc nghiêng, giờ
#   {"x":.80,"y":.50,"chu":"20:00","co":.05,"xoay":4,"mau":"#dff6f2"} ] }     số trên màn hình, tờ lịch: tâm, cỡ chữ, màu
# Thêm "nen": "#f3e6d2" để phủ kim, số máy vẽ lỡ vẽ sẵn (với "chu" thì kèm "rong", "cao" của ô phủ, tỉ lệ theo bề ngang).
# "tay": true thì chữ viết tay (nét bút trên lịch, giấy nhắn).
# {"lich": [[x,y] × 4 góc tờ giấy, tính cả hai theo bề ngang ảnh, từ góc trên trái đi theo chiều kim đồng hồ], "dau": 2 (mùng 1 là thứ mấy, 8 = Chủ nhật), "khoanh": 4, "ghi": "…", "ten": "THÁNG 12"}
#   in cả tờ lịch tháng lên tờ giấy trong tranh (nét kẻ máy vẽ sẵn được xoá), khoanh một ngày bằng bút chì xanh; phải chạy bằng .may-ve/venv/bin/python.
# Bản chưa ghép giữ ở out/<ảnh>.goc.png, nên chạy lại bao nhiêu lần cũng được.
import json,os,sys,math,shutil
from PIL import Image,ImageDraw,ImageFont
B=os.path.abspath(__file__).split('/tools/ve-anh/')[0]+'/'; D=B+f"truyen/{os.environ['TRUYEN']}/"; K=json.load(open(D+'kim.json')); Z=4
def font(c,tay=False):
    for f in ((B+'tools/ve-anh/font/PatrickHand-Regular.ttf',) if tay else ())+('/System/Library/Fonts/Supplemental/Arial Bold.ttf','DejaVuSans-Bold.ttf'):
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
    c=int(k['co']*W*Z); f=font(c,k.get('tay')); b=f.getbbox(k['chu']); o=Image.new('RGBA',(b[2]-b[0]+2*Z,b[3]-b[1]+2*Z)); ImageDraw.Draw(o).text((Z-b[0],Z-b[1]),k['chu'],font=f,fill=k.get('mau','#1b2326'))
    if k.get('nen'): p=Image.new('RGBA',(int(k['rong']*W*Z),int(k['cao']*W*Z)),k['nen']); p.alpha_composite(o,((p.width-o.width)//2,(p.height-o.height)//2)); o=p   # phủ bảng trước khi ghi số
    return o.resize((o.width//Z,o.height//Z),Image.LANCZOS)
def lich(im,k):
    import cv2,numpy as np
    a=np.array(im.convert('RGB')).astype(np.float32); H,W=a.shape[:2]; w,h=1040,1240; o=Image.new('RGB',(w,h),'white'); d=ImageDraw.Draw(o); x0,y0,c,r=60,290,132,148
    fd,fn=font(78),font(56); d.text((w/2,90),k.get('ten','THÁNG 12'),font=fd,fill='#b3261e',anchor='mm')
    for j,t in enumerate(('T2','T3','T4','T5','T6','T7','CN')): d.text((x0+c*(j+.5),y0-60),t,font=font(46),fill='#b3261e' if j==6 else '#3a3330',anchor='mm')
    for j in range(8): d.line((x0+c*j,y0,x0+c*j,y0+r*5),fill='#6d615a',width=4)
    for i in range(6): d.line((x0,y0+r*i,x0+c*7,y0+r*i),fill='#6d615a',width=4)
    for n in range(1,32):
        q=n+k['dau']-3; cx,cy=x0+c*(q%7+.5),y0+r*(q//7+.5); d.text((cx,cy),str(n),font=fn,fill='#b3261e' if q%7==6 else '#3a3330',anchor='mm')
        if n==k.get('khoanh'):
            p=[(cx+66*(1+t*.02)*math.cos(math.radians(t*13-100)),cy+60*(1+t*.02)*math.sin(math.radians(t*13-100))) for t in range(31)]; d.line(p,fill='#1f5fa8',width=13,joint='curve')
            if k.get('ghi'):
                e=Image.new('RGBA',(980,260)); ImageDraw.Draw(e).text((490,130),k['ghi'],font=font(168,True),fill='#1f5fa8',stroke_width=3,stroke_fill='#1f5fa8',anchor='mm'); e=e.rotate(2,resample=Image.BICUBIC); o.paste(e,(30,968),e)
    P=np.float32(k['lich'])*W; m=np.zeros((H,W),np.uint8); cv2.fillPoly(m,[np.int32(P*16)],255,cv2.LINE_AA,4)
    u=np.uint8(a); g=cv2.morphologyEx(u,cv2.MORPH_CLOSE,np.ones((25,25),np.uint8)); trong=cv2.erode(m,np.ones((9,9),np.uint8))[...,None]/255.
    n=cv2.GaussianBlur(g*trong,(0,0),9)/np.maximum(cv2.GaussianBlur(trong.astype(np.float32),(0,0),9)[...,None],.02)
    M=cv2.getPerspectiveTransform(np.float32([[0,0],[w,0],[w,h],[0,h]]),P*3); t=cv2.resize(cv2.warpPerspective(cv2.GaussianBlur(np.array(o),(0,0),.8),M,(W*3,H*3),borderValue=(255,255,255)),(W,H),interpolation=cv2.INTER_AREA).astype(np.float32)/255
    v=cv2.GaussianBlur(cv2.erode(m,np.ones((5,5),np.uint8)),(0,0),1.2)[...,None]/255.
    if k.get('chua'):      # chừa bàn tay, dây bút đè trên tờ lịch
        x=np.zeros((H,W),np.uint8); [cv2.fillPoly(x,[np.int32(np.float32(q)*W*16)],255,cv2.LINE_AA,4) for q in k['chua']]; v=v*(1-cv2.GaussianBlur(x,(0,0),.8)[...,None]/255.)
    return Image.fromarray(np.uint8(np.clip(a*(1-v)+n*t*v,0,255)))
def ghep(im,ds):
    im=im.convert('RGBA'); W,H=im.size
    for k in ds:
        if 'lich' in k: im=lich(im,k).convert('RGBA'); continue
        l=(mat if 'gio' in k else chu)(k,W).rotate(-k.get('xoay',0),expand=True,resample=Image.BICUBIC); im.alpha_composite(l,(int(k['x']*W-l.width/2),int(k['y']*H-l.height/2)))
    return im.convert('RGB')
if __name__=='__main__':
    assert goc('20:04')==(242,24) and goc('6:00')==(180,0)
    for i in sys.argv[1:] or K:
        ch,p=i.split('-p'); f=f'{D}chapters/{ch}/out/{p}.png'; g=f[:-4]+'.goc.png'
        if not os.path.exists(f): print('chưa vẽ',i); continue
        if not os.path.exists(g): shutil.copy(f,g)
        ghep(Image.open(g),K[i]).save(f); print('đã ghép',i,[k.get('gio') or k.get('chu') or 'lịch' for k in K[i]])
