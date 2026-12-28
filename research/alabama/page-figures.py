"""Figures the Alabama page prints that no source prints. Run: python3 -I page-figures.py"""
import re,statistics as st
F='source-text/'
num=lambda x:float(x.replace(',','').replace('$','').strip() or 0)
# RAISE rows: code | name | poverty | sped | ELL | gifted | charter | total | t1 | t2 | t3
def rows27():
    out={}
    for l in open(F+'a-raise27-rows.txt'):
        c=l.strip().split('|')
        if not re.match(r'\d{3}$',c[0].strip()): continue
        n=[float(x.replace(',','')) for x in re.findall(r'[\d,]+(?:\.\d+)?',' '.join(c[2:]))]
        out[c[0].strip()]=(c[1].strip(),n)
    return out
r=rows27(); print(len(r),'RAISE rows')
B=7829
for k in ('114','175','053','189','012','005'):
    name,n=r[k]; print(k,name,n)
    pov,sp=n[0],n[1]; t=n[-3:]
    print('   implied counts: poverty %.2f  tiers %.2f %.2f %.2f'%(pov/(B*.0275),t[0]/(B*.025),t[1]/(B*.10),t[2]/(B*.75)))
    for x in n[2:-4]: print('   amt',x,'as ELL7 %.2f ELL10 %.2f gifted base %.2f'%(x/(B*.07),x/(B*.10),x/(B*.05*.0475)))
print('\nBase factor: FY27', round(5651184334/721814.32,2), ' FY26', round(5437570501/720468.45,2))
W={}
def parse(k):
    n=r[k][1]; tot=[i for i,x in enumerate(n[:-3])][-1]; return n
# column check: poverty + sped + rest = total; tiers = sped
bad=[k for k,(nm,n) in r.items() if abs(sum(n[:-4])-n[-4])>2 or abs(sum(n[-3:])-n[1])>2]
print('rows failing column check',bad)
S=[sum(n[0] for _,n in r.values()),sum(n[1] for _,n in r.values()),sum(n[-4] for _,n in r.values())]
print('poverty, special education, total',S, 'rest (EL, gifted, charter)',S[2]-S[0]-S[1])
whole=lambda x:abs(x-round(x))<.02
np=[(k,r[k][0],r[k][1][0]) for k in r if r[k][1][0] and not whole(r[k][1][0]/(B*.0275))]
print('poverty amounts that are not a whole number of students x weight:',len(np),np[:12])
# FY 2026 rows: sped | poverty | ...
o={}
for l in open(F+'a-raise26-rows.txt'):
    c=[x.strip().strip('$').strip() for x in l.split('|')]
    if re.match(r'\d{3}$',c[0]): o[c[0]]=(c[1],num(re.sub(r'[^\d]','',c[3]) or 0))
same=[(k,r[k][0],r[k][1][0]) for k in r if k in o and r[k][1][0] and abs(o[k][1]-r[k][1][0])<=1]
print('poverty amount equal to FY 2026:',len(same),same[:20])
el=gi=0;elsum=gsum=ch=0;conc=0
for k,(nm,n) in r.items():
    mid=n[2:-4]; nz=[x for x in mid if x]
    # gifted is the amount whose base is a whole enrolment and charter/EL the rest; last nonzero before charter
    cand=[x for x in nz if abs(x/(B*.05*.0475)-round(x/(B*.05*.0475)))<.04]
    els=[x for x in nz if whole(x/(B*.07)) or whole(x/(B*.10))]
    if not cand and k<'800': gi+=1; print('  gifted not whole',k,nm,mid)
    if nz and k<'800' and len(nz)>1 and nz[0] not in els: el+=1; print('  EL not whole',k,nm,mid)
print('gifted misses',gi,'EL misses',el)
