# mo_the.py: mở thẻ trong lời tả, để mặt, áo quần, đồ vật ở mọi khung dùng đúng một câu
#   {hen}       mặt, tóc            ← bible.json → anime.dau     ({hen-be}: anime.rieng.be)
#   {hen.nua}   mặt + áo, khung nửa người ← bible.json → anime.do.nua
#   {hen.ca}    mặt + cả bộ, khung cả người ← bible.json → anime.do.ca   (thêm bộ nào thì đặt tên bộ đó: do.bun, do.dong)
#   {@xuong}    đồ vật, nơi chốn dùng lại ← world.json → anime.vat.xuong
# Chạy thử: python3 tools/ve-anh/xuong/mo_the.py "1girl, solo, {hen.ca}, on {@xuong}"
import json,re,glob,os,sys
B=os.path.abspath(__file__).split('/tools/ve-anh/')[0]+'/'
def nap(tr): return (json.load(open(B+f'truyen/{tr}/world.json')).get('anime',{}),{f.split('/')[-2]:json.load(open(f)).get('anime',{}) for f in glob.glob(B+f'truyen/{tr}/characters/*/bible.json')})
def _lay(d,k,cho):
    if k not in d: raise SystemExit(f'thẻ lạ {cho}: chưa có trong bible.json / world.json (đang có: {", ".join(d) or "trống"})')
    return d[k]
def do_vat(t,W,BI):   # mở {@…} và {x.bộ}, còn chừa lại {x}
    t=re.sub(r'\{@([a-z0-9-]+)\}',lambda m:_lay(W.get('vat',{}),m[1],m[0]),t)
    return re.sub(r'\{([a-z]+)(-[a-z]+)?\.([a-z0-9]+)\}',lambda m:'{'+m[1]+(m[2] or '')+'}, '+_lay(BI[m[1]].get('do',{}),m[3],m[0]),t)
# Bản tả nhân vật hay khoá sẵn nét mặt ("small shy smile", "sleepy eyes"). Khung nào tự tả cảm xúc thì gỡ nét khoá sẵn, không thì người đang khóc, đang sợ vẫn mỉm cười (Hải Tặc ch1 khung 33, 29/12).
CAM=re.compile(r"\b(cry\w*|tears?|teary|scream\w*|shout\w*|yell\w*|scared|terrif\w*|fear\w*|afraid|angr\w*|furious|rage|sad\w*|shock\w*|surpris\w*|stunned|serious|worr\w*|panic\w*|pain\w*|glar\w*|trembl\w*|shaking|pale face|nervous|embarrass\w*|blush\w*|desperate|determined|stern|silent|guilty|annoyed|frown\w*|pout\w*|smil\w*|grin\w*|laugh\w*|frozen|exhausted|tired|unconscious|sleeping|asleep|eyes closed|closed eyes|wide eyes|sweatdrop|gritted|clenched teeth|confused|suspicious|disgust\w*|lonely|hurt|sob\w*|gasp\w*|proud|cold eyes|empty eyes|blank)\b")
def bo_net_mat(d):
    d=', '.join(p for p in d.split(', ') if not re.fullmatch(r"(?:(?:small|big|soft|happy|thin|easy|kind|sheepish|polite|calm|cool|lazy|shy|gentle|open|cold|warm|bright|no) )*(?:smile|grin|frown|face)",p.strip().rstrip('.')))
    return re.sub(r"\b(?:cheerful|gentle calm|calm|relaxed|sleepy half-closed|sleepy kind|sleepy|soft sad|smiling|sad) (?=[a-z -]*(?:boy|girl|man|woman|child|eyes)\b)",'',d)
def mo(t,W,BI):
    rieng=CAM.search(re.sub(r'\{[^}]*\}','',t))
    def mat(m):
        i,_,v=m[1].partition('-'); d=_lay(BI[i]['rieng'],v,m[0]) if v else BI[i]['dau']; return bo_net_mat(d) if rieng else d
    return re.sub(r'\{([a-z-]+)\}',mat,do_vat(t,W,BI))
if __name__=='__main__': print(mo(sys.argv[1],*nap(os.environ.get('TRUYEN','chay-truoc-bien'))))
