"""Checks the simulator readings: parts add to totals, and the law's 30 percent rule gives the amount paid."""
import re
t=open('source-text/sim-fy27-six-districts.txt').read()
def sec(n):
    s=t.split(f'=== {n} ===\n')[1].split('===')[0]; d={}
    for l in s.strip().split('\n'):
        k,*v=l.split(' ; ')
        try:d[k]=[float(re.sub(r'[$,%]','',x)) for x in v]
        except ValueError:pass
    return d
a,b,c,i=sec('2024 FORMULA'),sec('1994 FORMULA'),sec('PHASE-IN, CURRENT LAW'),sec('INPUTS')
P=[k for k in a if k.endswith('funding') and 'Total' not in k]; Q=[k for k in b if k.endswith('funding') and 'Total' not in k]
f25=[163687034,1002592495,7821202,23259673,13151937,30596906]
for n,x in enumerate(['Pueblo City','Denver','Center','Aspen','Platte Valley','Steamboat Springs']):
    new,old,paid=a['Total program funding'][n],b['Total program funding'][n],c['Total program funding'][n]
    assert abs(sum(a[k][n] for k in P)-new)<=3,x
    gap=sum(b[k][n] for k in Q)-old  # Center's displayed 1994 parts exceed its total by $122,084; use only its total
    assert abs(gap)<=3 or (x=='Center' and round(gap)==122084),(x,gap)
    blend=old+.3*(new-old) if new>old else old
    assert abs(max(blend,f25[n])-paid)<=2,(x,blend,paid)
    u=a['Funded pupils excl. online & extended high school'][n]; av=i['Total assessed property value'][n]/a['Funded pupil count'][n]
    lev=i['Mill levy'][n]*i['Total assessed property value'][n]/1000+i['Specific ownership taxes'][n]
    print(f"{x}: blend {blend:,.0f} guarantee {f25[n]:,} | COL ${a['Cost of living factor funding'][n]/u:,.0f} locale ${a['Locale factor funding'][n]/u:,.0f} size ${a['Size factor funding'][n]/u:,.0f} | AV/pupil {av:,.0f} per mill {av/1000:,.2f} | levy+SOT {lev:,.0f} local {c['Total local share'][n]:,.0f}")
print('Steamboat full-cost mills',(31727969-933894)/2078954.324)
print('Pueblo 1994 per pupil',141553522/13333.2, 8900.40*1.1584*1.0297)
