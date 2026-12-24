# nhan.py <tệp kết quả workflow .output> : lấy lời tả mới (ve_lai / sua) ghi vào ta-anh.json, bong bóng → in ra dạng dat.py
import json,sys,re,glob,os
B=os.path.abspath(__file__).split('/tools/ve-anh/')[0]+'/'; TR=os.environ.get('TRUYEN','chay-truoc-bien')
F=B+f'truyen/{TR}/ta-anh.json'; T=json.load(open(F)); r=json.load(open(sys.argv[1])); r=r.get('result',r) if isinstance(r,dict) else r
r=json.loads(r) if isinstance(r,str) else r
BI={f.split('/')[-2]:json.load(open(f))['anime'] for f in glob.glob(B+f'truyen/{TR}/characters/*/bible.json')}; n=0
for c in r:
    L=[(f"{c['n']}:{v['khung']}",v['ta_moi'],v['loi']) for v in c['ve_lai']] if 've_lai' in c else [(v['khung'],v['ta_moi'],v['vi_sao']) for v in c['sua']]
    for k,t,l in L:
        if not t: print('trống',k,l); continue
        loi=[]
        if k not in T: loi.append('khung lạ')
        for m in re.findall(r'\{([^}]*)\}',t):
            i,_,v=m.partition('-')
            if i not in BI or (v and v not in BI[i].get('rieng',{})): loi.append('chỗ trống sai '+m)
        if re.search(r'[Oo]n the (left|right)[,:]|letter X|X-shaped|big X\b',t): loi.append('trái luật')
        if re.search(r'[à-ỹđ]',t): loi.append('tiếng Việt')
        if loi: print('!!',k,loi,t[:200]); 
        if 'khung lạ' in loi or any('chỗ trống' in x for x in loi): continue
        T[k]=t; n+=1
    if 'bong' in c: print(f"--- bong bóng chương {c['n']}"); print('\n'.join(c['bong']))
json.dump(T,open(F,'w'),ensure_ascii=False,indent=0); print('đã nhận',n)
