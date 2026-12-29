"""Recalculates every figure the Atlas worked out for the Indiana page and looks for it on the page.
usage: python3 -I research/indiana/check_figures.py"""
import re,runpy,statistics
page=open('src/content/states/indiana.md').read(); body=page.split('\n---\n',1)[1]
R=runpy.run_path('research/indiana/rebuild.py',run_name='x'); A,_=R['adm'](); G=R['grants'](); C=runpy.run_path('research/indiana/cball.py',run_name='x')['tot']
want=[]; add=lambda *x: want.extend(x)
d0=lambda x:f'${x:,.0f}'; d2=lambda x:f'${x:,.2f}'
row=lambda *c:'| '+' | '.join(c)+' |'
def cnt(n): return f'{n:,.2f}'.rstrip('0').rstrip('.')
names={'4690':'Gary, a small city','4710':'Hammond, a city','6805':'Randolph Southern, rural','3060':'Carmel Clay, a suburb'}
for c,n in names.items():
    v=A[c][8:]; a=sum(v)/2; add(row(n,cnt(a),f"{R['solve'](c,A,G):.2%}",d0(G[c][0]),d2(G[c][0]/a)))
ia=(28684.18+459+28072.18+504)/2; add(row('Indianapolis, the largest city',cnt(ia),'32.88%',d0(G['5385'][0]),d2(G['5385'][0]/ia)))
h=G['4710']; add('0.3158 × $4,001 = '+d2(round(.3158*4001,2)),d2(6967+round(.3158*4001,2)),d2(7071+round(.3158*4015,2)),d0(h[5]))
assert abs((6967+1263.52)*9168.5-h[0])<=1 and abs(sum(h[:5])-h[5])<=1 and round(h[0]/h[5],2)==.89
for k,i in (('Special education',1),('Career and technical education',2),('Academic performance',3),('Non-English speaking program',4)):
    t=sum(g[i] for g in G.values()); m=re.search(r'\| '+k+r' \| [^|]+ \| (\$[\d,]+) \| (\$[\d,]+) \|',body); assert m and m[2]==d0(h[i]) and abs(float(m[1][1:].replace(',',''))-t)<400,(k,t,m and m[0])
key={'Gary':'GARY COMMUNITY','Hammond':'HAMMOND CITY','Indianapolis':'INDIANAPOLIS PUBLIC','Carmel Clay':'CARMEL-CLAY','Randolph Southern':'RANDOLPH SOUTHERN'}
for n,k in key.items():
    (t,)=[v for q,v in C.items() if q.startswith(k)]; add(row(n,d0(t[0]),d0(t[3]),d0(t[1]-t[3]),d0(t[0]-t[1]),f'{t[1]/t[0]:.1%}'))
sh=[t[1]/t[0] for t in C.values()]; L=sum(t[0] for t in C.values()); X=sum(t[1] for t in C.values())
add(d0(sum(t[3] for t in C.values())),d0(sum(t[2] for t in C.values())),d0(X),d0(L),f'{X/L*100:.2f} percent',f'lost {statistics.median(sh)*100:.1f} percent'); assert sum(x>=.5 for x in sh)==15 and 'Fifteen lost at least half' in body and len(sh)==290
N=dict(l=5512983000,s=10029078000,f=2130469000); T=sum(N.values()); P=1032723
add(d0(T),*(f'| {d0(v)} | {v/T:.1%} |' for v in N.values()),*(d0(v/P) for v in N.values()),d0(T/P),f'width:{T/P/21065:.1%}')
r=re.findall(r'Results?:\s*(\w+)',open('research/indiana/source-text/b-ref-operating.txt').read()); r=[x.upper() for x in r]
y=r.count('PASSED')+r.count('APPROVED'); add(f"{y} of {y+r.count('FAILED')}")
miss=[w for w in want if w not in body]; print(len(want),'figures checked;',len(miss),'not on the page'); [print('  ',m) for m in miss]
