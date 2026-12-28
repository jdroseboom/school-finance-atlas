#!/usr/bin/env python3
"""Rebuild Pennsylvania 2026-27 state payments from the Public School Code, using the Department of Education's inputs.
Run: python3 -I rebuild-check.py"""
import os, re, zipfile, xml.etree.ElementTree as E
H = os.path.dirname(os.path.abspath(__file__))
N = '{http://schemas.openxmlformats.org/spreadsheetml/2006/main}'


def sheets(p):
    z = zipfile.ZipFile(p)
    ss = [''.join(t.text or '' for t in s.iter(N + 't')) for s in E.fromstring(z.read('xl/sharedStrings.xml'))]
    rel = {r.get('Id'): r.get('Target') for r in E.fromstring(z.read('xl/_rels/workbook.xml.rels'))}
    for s in E.fromstring(z.read('xl/workbook.xml')).iter(N + 'sheet'):
        t = rel[s.get('{http://schemas.openxmlformats.org/officeDocument/2006/relationships}id')].lstrip('/')
        rows = []
        for r in E.fromstring(z.read(t if t.startswith('xl/') else 'xl/' + t)).iter(N + 'row'):
            d = {}
            for c in r.iter(N + 'c'):
                v = c.find(N + 'v')
                if v is not None:
                    d[re.match('[A-Z]+', c.get('r')).group()] = ss[int(v.text)] if c.get('t') == 's' else v.text
            rows.append(d)
        yield s.get('name'), rows


D = os.path.join(H, 'dl/pde-2026-27-%s.xlsx')
def table(book, prefix, key='A'):
    for nm, rows in sheets(D % book):
        if nm.startswith(prefix):
            return {r[key]: r for r in rows if re.fullmatch(r'1\d{8}', r.get(key, ''))}
f = lambda r, k: float(r.get(k) or 0)
def med(v): return pct(v, .5)
def pct(v, p):  # the spreadsheet PERCENTILE function
    v = sorted(v); i = p * (len(v) - 1); j = int(i)
    return v[j] + (i - j) * (v[min(j + 1, len(v) - 1)] - v[j])
rd = lambda x, n: int(x * 10**n + (.5 if x >= 0 else -.5)) / 10**n
SHOW = ['Philadelphia City', 'Reading', 'William Penn', 'Lower Merion', 'Panther Valley', 'Kane Area']

# ---- Basic education funding, section 2502.56
B, W, L, S = (table('bef', p) for p in ('BEF', 'Student', 'Local', 'Spars'))
IDS = [i for i in B if i in W and i in L]
stateadm = sum(f(S[i], 'E') for i in IDS); avgadm = stateadm / len(IDS)
stateden = stateadm / sum(f(S[i], 'D') for i in IDS)
ss = {i: .4 * (1 - .5 * (f(S[i], 'E') / f(S[i], 'D')) / stateden) + .6 * (1 - .5 * f(S[i], 'E') / avgadm) for i in IDS}
s70 = pct(ss.values(), .7)
add, swadm = {}, {}
for i in IDS:
    w = W[i]; adm = f(w, 'AE')
    a, p = (sum(f(w, k) for k in ks) / 3 for ks in ('OQS', 'PRT'))
    conc = any(f(w, k) >= .30 for k in 'OQS')
    x = .6 * a * adm + .3 * p * adm + (.3 * a * adm if conc else 0) + .2 * f(w, 'AA') + .6 * f(w, 'AC')
    avg = sum(f(w, k) for k in ('AE', 'AF', 'AG')) / 3
    sp = .7 * (avg + x) * (ss[i] / s70 - 1) if ss[i] > s70 else 0
    add[i], swadm[i] = x + sp, avg + x + sp
ltr = {i: sum(f(L[i], k) for k in ('V', 'Z', 'AA', 'AB')) for i in IDS}
eff = {i: 1000 * ltr[i] / (f(L[i], 'D') * f(L[i], 'E')) for i in IDS}
spend = {i: (f(L[i], 'Y') - f(L[i], 'AC')) / (f(L[i], 'L') + add[i]) for i in IDS}
wealth = {i: f(L[i], 'W') + f(L[i], 'X') for i in IDS}
me, ms = med(eff.values()), med(spend.values()); mr = med([ltr[i] / wealth[i] for i in IDS])
cap = {i: wealth[i] * mr / (f(L[i], 'L') + add[i]) for i in IDS}; mc = med(cap.values())
leci = {i: rd(rd(eff[i] / me, 2) * min(1, rd(ms / spend[i], 4)), 2) + rd(max(0, 1 - cap[i] / mc), 2) for i in IDS}
prod = {i: swadm[i] * f(W[i], 'L') * leci[i] for i in IDS}
# the statute's pot is the appropriation less the base and supplements; the Department's notes round it to $375,000,000
LEFT = 8320444000 - sum(f(B[i], 'E') + f(B[i], 'F') for i in IDS)
POT = 375000000
bef = {i: POT * prod[i] / sum(prod.values()) for i in IDS}

# ---- Adequacy and tax equity supplements, section 2599.6
A, T, R = table('rtl', 'Adequacy'), table('rtl', 'Tax'), table('rtl', '2026', 'B')
gap, teq, target = {}, {}, {}
rate = {i: sum(f(A[i], k) for k in 'HMNO') / (f(A[i], 'I') + f(A[i], 'J')) for i in IDS}
r90 = pct(rate.values(), .9); mcap = med([f(A[i], 'AF') for i in IDS])
for i in IDS:
    a = A[i]
    sped = sum(wt * sum(f(a, k) for k in ks) / 3 for wt, ks in ((.64, 'RUX'), (4.03, 'SVY'), (9.37, 'TWZ')))
    sped2 = sum(wt * sum(f(a, k) for k in ks) / 3 for wt, ks in ((.64, 'RUX'), (2.08, 'SVY'), (5.34, 'TWZ')))
    target[i] = (14120 * (f(a, 'Q') + sped), sped, sped2)
    gap[i] = max(0, target[i][0] - f(a, 'K')) + f(a, 'G')
    teq[i] = max(0, sum(f(a, k) for k in 'HMNO') - r90 * (f(a, 'I') + f(a, 'J'))) * min(1, 2 - f(a, 'AF') / mcap)
adq = {i: 526440000 * gap[i] / sum(gap.values()) for i in IDS}
tax = {i: 32202000 * teq[i] / sum(teq.values()) for i in IDS}

# ---- Special education, section 2509.5(bbb)
P = table('sef', '2026')
# the Department rounds each three-year average, and each weighted count, to a whole student
hc = {i: sum(rd(w * rd(sum(f(P[i], k) for k in ks) / 3, 0), 0) for w, ks in ((1.64, 'PSV'), (3.08, 'QTW'), (6.34, 'RUX'))) for i in IDS}
q70 = pct([f(P[i], 'AL') for i in IDS], .7); mills = {i: sum(f(P[i], k) for k in ('AO', 'AP', 'AQ')) / 3 for i in IDS}; m70 = pct(mills.values(), .7)
def special(factor):
    z = {i: (hc[i] + rd(max(0, (f(P[i], 'AL') / q70 - 1) * factor * hc[i]), 0)) * f(P[i], 'Z') * rd(min(1, mills[i] / m70), 2) for i in IDS}
    t = sum(f(P[i], 'I') for i in IDS); return {i: t * z[i] / sum(z.values()) for i in IDS}

def report(name, got, want):
    d = sorted(abs(got[i] - want[i]) for i in IDS)
    rel = [abs(got[i] / want[i] - 1) for i in IDS if want[i] > 1000]
    print(f'{name}: state total {sum(want.values()):,.2f}; median miss ${d[len(d)//2]:,.2f}, largest ${d[-1]:,.0f}; within 1%: {sum(r < .01 for r in rel)} of {len(rel)}')
    for i in IDS:
        if any(B[i]['B'].startswith(s) for s in SHOW): print(f"   {B[i]['B']:22} rebuilt {got[i]:>16,.2f}  state {want[i]:>16,.2f}")

if __name__ == '__main__':
    print(len(IDS), 'districts; appropriation less base and supplements', f'{LEFT:,.2f}')
    report('BEF student-weighted', bef, {i: f(B[i], 'G') for i in IDS})
    print('sped weights as the statute reads:', f'{sum(t[0] for t in target.values()):,.0f}', ' state targets:', f"{sum(f(A[i],'AC') for i in IDS):,.0f}", 'total gap', f'{sum(gap.values()):,.0f}', 'state gap', f"{sum(f(A[i],'AD') for i in IDS):,.0f}")
    report('Adequacy', adq, {i: f(A[i], 'E') for i in IDS})
    report('Tax equity', tax, {i: f(T[i], 'D') for i in IDS})
    report('Special education', special(.5), {i: f(P[i], 'I') for i in IDS})  # the statute's 0.5; the Department's note says 0.7
    share = {i: (POT + sum(f(B[j], 'E') + f(B[j], 'F') for j in IDS)) * prod[i] / sum(prod.values()) for i in IDS}
    print('districts whose whole-formula share would exceed their total:', sum(share[i] > f(B[i], 'D') for i in IDS))
    for i in IDS:
        if any(B[i]['B'].startswith(s) for s in SHOW): print(f"   {B[i]['B']:22} all through the formula {share[i]:>16,.0f}  actual {f(B[i], 'D'):>16,.0f}")
