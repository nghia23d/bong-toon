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
def mo(t,W,BI):
    def mat(m):
        i,_,v=m[1].partition('-'); return _lay(BI[i]['rieng'],v,m[0]) if v else BI[i]['dau']
    return re.sub(r'\{([a-z-]+)\}',mat,do_vat(t,W,BI))
if __name__=='__main__': print(mo(sys.argv[1],*nap(os.environ.get('TRUYEN','chay-truoc-bien'))))
