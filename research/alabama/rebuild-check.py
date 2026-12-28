#!/usr/bin/env python3
"""Rebuild Alabama FY 2027 Foundation Program amounts from the Code, the FY 2027 act and the Department's inputs.
Inputs: dl/RD_FIN_FR_20261211_FY2027AllocationbyDistrict_v3.xlsx, dl/RD_FR_2025124_SY2025-2026ADMReport_v1.xlsx,
Run from research/alabama: python3 -I rebuild-check.py
Law: Code 16-13-231, 16-13-232, 16-13-234(e), 16-13-364; Act 2026-380; Rule 290-2-1."""
import os, re, sys
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H + '/dl')
from xlsx_read import sheets
f = lambda s: float(s or 0)
SHOW = ['114', '175', '053', '189', '012', '005']
DIV = dict(zip('EFGHIJKLMNOPQ', [14.25]*4 + [20.06]*3 + [19.34]*2 + [17.95]*4))  # K-12, Act 2026-380

D, cur = {}, None
for r in sheets(H + '/dl/RD_FIN_FR_20261211_FY2027AllocationbyDistrict_v3.xlsx').__next__()[1]:
    a = (r.get('A') or '').strip()
    if re.match(r'\d{3} ', a): cur = D.setdefault(a[:3], {'name': a[4:]}); sec = ''
    elif cur is not None:
        if a in ('State Funds', 'Local Funds'): sec = a[0] + ':'
        if 'N' in r and a: cur.setdefault(sec + a, f(r['N']) if re.match(r'^-?[\d.]+', r['N']) else 0); cur.setdefault('26 ' + sec + a, f(r['V']) if re.match(r'^-?[\d.]+', r.get('V', '')) else 0)
SCH, sysc = {}, None
for r in list(sheets(H + '/dl/RD_FR_2025124_SY2025-2026ADMReport_v1.xlsx'))[0][1]:
    a = r.get('A', '')
    if re.match(r'\d{3} ', a): sysc = a[:3]; SCH[sysc] = []
    elif re.match(r'\d{4} ', a) and sysc: SCH[sysc].append({k: f(r.get(k)) for k in DIV})
D = {k: v for k, v in D.items() if v.get('Total Foundation Program')}

def report(name, pairs, tol=1.0):
    miss = sorted(((abs(a - b), k, a, b) for k, a, b in pairs), reverse=True)
    n = sum(m[0] <= tol for m in miss)
    print(f'{name}: {n} of {len(miss)} within ${tol:g}; median miss {sorted(m[0] for m in miss)[len(miss)//2]:,.2f}; worst', [(k, D[k]["name"], round(a, 2), round(b, 2)) for _, k, a, b in miss[:3]])

un = lambda d: d['Total Units']
report('Teacher units from school membership (tolerance in units)', [(k, round(sum(round(sum(s[g]/DIV[g] for g in DIV), 2) for s in SCH[k]), 2), d['Teachers']) for k, d in D.items() if k in SCH], 0.05)
report('Units add up', [(k, sum(d.get(x, 0) for x in ('Teachers', 'Principals', 'Assistant Principals', 'Counselors', 'Librarians', 'Career Tech Directors', 'Career Tech Counselors')), un(d)) for k, d in D.items()], 0.011)
for lab, rate in (('Student Materials', 1000), ('Technology', 500), ('Library Enhancement', 157.72), ('Professional Development', 100)):
    report(lab, [(k, un(d)*rate, d[lab]) for k, d in D.items()])
report('Textbooks at $100 per student', [(k, d['System ADM']*100, d['Textbooks']) for k, d in D.items()])
report('Other current expense at $30,330 per unit', [(k, un(d)*30330, d['Other Current Expense']) for k, d in D.items()], 5)
P = ('Salaries', 'Fringe Benefits', 'Other Current Expense', 'Student Materials', 'Technology', 'Library Enhancement', 'Professional Development', 'Textbooks', 'Common Purchase', 'Student Growth')
report('Cost is the sum of its parts', [(k, sum(d.get(x, 0) for x in P), d['Total Foundation Program']) for k, d in D.items()])
report('State share is cost less 10 mills', [(k, d['Total Foundation Program'] - d['L:Foundation Program'], d['S:Foundation Program ETF']) for k, d in D.items()])
# fringe: retirement tier mix is not published by district, so bound it
lo, hi = [], 0
for k, d in D.items():
    fix = un(d)*(1048*12 + 7*120); s = d['Salaries']
    a, b = (fix + s*(t + .062 + .0145 + .00125) for t in (.137, .1466)); hi += a - 2 <= d['Fringe Benefits'] <= b + 2
    if not a - 2 <= d['Fringe Benefits'] <= b + 2: lo.append((k, d['name'], round(a), d['Fringe Benefits'], round(b)))
print(f'Fringe benefits lie between the two retirement tiers: {hi} of {len(D)}', lo[:4])
G = [(k, d) for k, d in D.items() if d.get('Student Growth')]
print('Growth:', len(G), 'districts;', [(k, round(d['System ADM'] - d['26 System ADM'], 2), round(d['Student Growth']/(d['System ADM'] - d['26 System ADM']), 2)) for k, d in G if d['System ADM'] != d['26 System ADM']])
print('  membership grew but no growth money:', [(k, d['name'], round(d['System ADM']-d['26 System ADM'], 2)) for k, d in D.items() if d['System ADM'] > d['26 System ADM'] and not d.get('Student Growth')])
C = [(k, d['S:Capital Purchase'], d['L:Capital Purchase'], d['System ADM'], d['L:Foundation Program']/10) for k, d in D.items() if d.get('S:Capital Purchase')]
per = sorted((s + l)/a for k, s, l, a, m in C); print('Capital purchase state plus local per student: min', round(per[0], 2), 'median', round(per[len(per)//2], 2), 'max', round(per[-1], 2))
top = max((m/a, k) for k, s, l, a, m in C if m); print('  highest mill yield per student', top[1], round(top[0], 2))
print('  local share / (yield relative to top):', sorted(round((l/(s+l))/((m/a)/top[0]), 3) for k, s, l, a, m in C if m)[::25])
for k in SHOW:
    d = D[k]; print(k, d['name'], {x: round(d[x], 2) for x in ('System ADM', '26 System ADM', 'Total Units', 'Salaries', 'Total Foundation Program', 'S:Foundation Program ETF', 'L:Foundation Program', 'S:Capital Purchase', 'L:Capital Purchase', 'S:Transportation Operations', 'S:Fleet Renewal', 'S:Total State Funds') if x in d})
T = lambda x: sum(d.get(x, 0) for d in D.values()); print('Totals', {x: round(T(x), 2) for x in ('System ADM', 'Total Units', 'Total Foundation Program', 'S:Foundation Program ETF', 'L:Foundation Program', 'S:Capital Purchase', 'L:Capital Purchase')})
