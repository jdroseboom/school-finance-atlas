"""Statewide: share of each district's 2026 operations levy lost to property tax credits. A district's rows in several counties are added."""
import re,sys,glob,collections,statistics as st
sys.path.insert(0,'research/indiana')
from xlsx_read import sheets
g={'rows':list(next(iter(sheets('research/indiana/dl/m/levy26.xlsx')))[1])}  # DLGF certified levies, 2026
def funds(p):
    t=re.sub(r'[\s|]+','',re.sub(r'=== PAGE.*','',open(p).read()))
    for m in re.finditer(r'(\d{4})\$([\d,]+?)((?:\$[\d,]+\.\d\d){9})',t):
        yield m[1],float(m[2].replace(',','')),[float(x.replace(',','')) for x in re.findall(r'\$([\d,]+\.\d\d)',m[3])]
norm=lambda c:re.sub('[^a-z]','',c.lower()).replace('saint','st')
tot=collections.defaultdict(lambda:[0,0,0,0]); miss=[]; have=set(); dup=[]
for p in glob.glob('research/indiana/dl/m/cb/*.rows'):
    c=norm(p.split('/')[-1][:-5]); have.add(c)
    by=collections.defaultdict(list)
    for f,l,v in funds(p):
        assert abs(v[0]-v[7]-v[8])<.02,(p,f,v)
        by[(f,l)].append(v)
    for r in g['rows'][1:]:
        if norm(r.get('B',''))==c and r.get('D','').strip().upper().startswith('SCHOOL') and r['G'].strip()=='3300':
            l=float(r.get('J') or 0)
            if not l: continue
            v=by.get(('3300',l))
            if not v: miss.append((c,r['F'].strip(),l)); continue
            if len(v)>1: dup.append((c,r['F'].strip(),l))
            t=tot[r['F'].strip()]; t[0]+=v[0][0]; t[1]+=v[0][7]; t[2]+=v[0][3]; t[3]+=v[0][6]
if __name__=='__main__':
    allc={norm(r.get('B','')) for r in g['rows'][1:] if r.get('D','').strip().upper().startswith('SCHOOL')}
    print('counties read',len(have),'without report',sorted(allc-have)); print('unmatched',miss,'ambiguous',dup)
    sh=sorted((t[1]/t[0],n) for n,t in tot.items() if t[0])
    print(len(sh),'districts; levy',round(sum(t[0] for t in tot.values())),'lost',round(sum(t[1] for t in tot.values())),'supplemental',round(sum(t[2] for t in tot.values())))
    print('median',st.median(x for x,_ in sh)); print('lowest',sh[:5]); print('highest',sh[-15:])
    for k in (.05,.1,.2,.3,.5): print('at least',k,sum(x>=k for x,_ in sh))
