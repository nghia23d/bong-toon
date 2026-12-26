"""Sửa lời, vị trí bong bóng mà không đụng phần khác của script.json (và bản nháp .may-ve/ve-lai/kich-ban nếu có).
TRUYEN=<slug> PYTHONPATH=tools/ve-anh/xuong python3 -c "from sua_loi import sua; sua(1,[('05',1,{'text':'…','y':8}),('06','fx',{'text':'…'})])"
số thứ hai là thứ tự bong bóng đếm từ 1 (xem bằng loi.py), 'fx' là chữ tượng thanh"""
import json,os
B=os.path.abspath(__file__).split('/tools/ve-anh/')[0]+'/'; TR=os.environ.get('TRUYEN','chay-truoc-bien')
def sua(n,S):
    c='ch%02d'%n
    for f in (B+f'truyen/{TR}/chapters/{c}/script.json',B+f'.may-ve/ve-lai/kich-ban/{c}.json'):
        if not os.path.exists(f) or ('.may-ve' in f and TR!='chay-truoc-bien'): continue
        s=open(f).read(); d=json.loads(s); P={p['image']:p for p in d['panels']}
        for k,i,v in S:
            if k not in P: print('thiếu khung',k,f); continue
            (P[k]['sfx'][0] if i=='fx' else P[k]['dialogue'][i-1]).update(v)
        open(f,'w').write(json.dumps(d,ensure_ascii=False,indent=1)+('\n' if s.endswith('\n') else ''))
