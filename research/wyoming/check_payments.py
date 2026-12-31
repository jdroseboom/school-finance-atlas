"""Checks the FY 2025 payment table: guarantee = model + reimbursements; guarantee - local = entitlement or recapture. Run from the repository root."""
import re
from decimal import Decimal as D
rows=[re.split(r'\s*\|\s*',l.strip()) for l in open('research/wyoming/source-text/d-wde-payment-fy25.txt') if l[:7].isdigit()]
n=lambda x: D(x.strip('$ ').replace(',','') if x not in('$-','') else '0')
d={r[1]:[n(r[i]) for i in (2,3,4,5,6)]+[n(r[8])] for r in rows}
w=d.pop('Wyoming'); assert len(d)==48
for k,(m,re,g,l,e,c) in d.items():
    assert abs(m+re-g)<=D('.011'),(k,'guarantee',m+re-g)
    assert abs(g-l-(e-c))<=D('.011'),(k,'payment',g-l-(e-c))
for i,name in enumerate(('model','reimbursements','guarantee','local','entitlement','recapture')):
    t=sum(v[i] for v in d.values()); print(f'{name:15} rows {t:>18,}  printed {w[i]:>18,}  difference {t-w[i]:,}')
for k,v in sorted(d.items(),key=lambda x:-x[1][5]):
    if v[5]: print(f'{k:14} recapture {v[5]:>15,}  local/guarantee {v[3]/v[2]:.2f}')
