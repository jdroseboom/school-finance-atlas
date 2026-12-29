"""Rebuild FY2027 chapter 70 for every district from G.L. c. 70, s. 2-3 and the rates in St. 2026, c. 137, s. 3.
Inputs: DESE's complete formula spreadsheet (dl/dese/chapter-2027.json, made by dl/load.py). Run from the repository root."""
import json
B = json.load(open('research/massachusetts/dl/dese/chapter-2027.json'))
f = lambda x: float(x) if x not in (None, '', ' ') else 0.0
num = lambda r: str(r.get('A', '')).strip().isdigit()

# 1. Foundation budget: enrollment x rate, wage factor on all but materials (Z), benefits (AD), special education tuition (AE)
rates = {}
for r in B['Rates']:
    if num(r): rates[int(r['A'])] = [f(r.get(c)) for c in 'CDEFGHIJKLM']
R = {}
bad_fb = []
for r in B['dist435'][4:]:
    if not num(r) or r['A'] == '999': continue
    enr = [f(r.get(c)) for c in 'CDEFGHIJKLMN']      # PK..EL high school = rate lines 1-12
    grp = int(f(r.get('R')))
    cats = [0.0] * 11
    for i, e in enumerate(enr, 1):
        for k in range(11): cats[k] += e * rates[i][k]
    if grp:
        for k in range(11): cats[k] += f(r.get('O')) * rates[12 + grp][k]
    waf = f(r['Q'])
    cats = [c * (1 if k in (5, 9, 10) else waf) for k, c in enumerate(cats)]
    fb = sum(cats)
    R[int(r['A'])] = dict(name=r['B'].strip(), fb=fb, their_fb=f(r.get('AF')))
    if abs(fb - f(r.get('AF'))) > 1: bad_fb.append((r['A'], r['B'].strip(), round(fb), round(f(r.get('AF')))))

# 2. Required local contribution, by city or town
T = B['Townwide Contributions']
pp, ip = f(T[4]['D']), f(T[4]['F'])
towns, bad_t = {}, []
for r in T[6:]:
    if not num(r) or r['A'] == '999' or not r.get('C'): continue
    fb = f(r['H'])
    if not fb: continue
    cey = f(r['C']) * pp + f(r['E']) * ip
    target = min(cey, .825 * fb)
    prior = f(r['N']); prel = prior * (1 + f(r['O']))
    gap = 100 * (target - prel) / fb
    rlc = prel
    if prel > target: rlc = target                       # effort reduction percentage: 100
    elif gap > 7.5: rlc += .02 * prior
    elif gap > 2.5: rlc += .01 * prior
    if cey >= 1.75 * fb: rlc = max(rlc, .825 * fb)
    towns[int(r['A'])] = dict(name=r['B'], cey=cey, fb=fb, target=target, prel=prel, rlc=rlc, theirs=f(r['X']), gap=gap, mrgf=f(r['O']))
    if abs(rlc - f(r['X'])) > 2: bad_t.append((r['A'], r['B'], round(rlc), round(f(r['X'])), round(gap, 2)))

# 3. Aid
A, bad_a, kind = {}, [], {}
for r in B['Aid436'][7:]:
    if not num(r) or r['A'] == '999' or str(r.get('B')).strip().isdigit(): continue
    base, fb, rc, e = f(r.get('H')), f(r.get('I')), f(r.get('J')), f(r.get('O'))
    fa = max(0, fb - rc)
    minaid = max(160 * e, f(r.get('T')) - base) if e and f(r.get('C')) else 0    # T: DESE's minimum aid adjustment (needs the 2019 rates)
    aid = max(fa, base + minaid)
    if f(r.get('C')) == 0: aid = min(aid, fb)            # non-operating districts
    A[int(r['A'])] = dict(name=r['B'].strip(), aid=aid, theirs=f(r.get('Y')), fa=fa, base=base, fb=fb, rc=rc, e=e, op=f(r.get('C')))
    if abs(aid - f(r.get('Y'))) > 2: bad_a.append((r['A'], r['B'].strip(), round(aid), round(f(r.get('Y')))))
if __name__ == '__main__':
    print('foundation budgets', len(R), 'mismatch', len(bad_fb), bad_fb[:8])
    print('towns', len(towns), 'mismatch', len(bad_t), bad_t[:8])
    print('aid', len(A), 'mismatch', len(bad_a), bad_a[:8])
    op = [a for a in A.values() if a['op'] and a['e']]
    fd = [a for a in op if a['fa'] >= a['base'] + 160 * a['e']]
    print('operating', len(op), 'foundation aid at least base + $160 a student', len(fd), 'foundation aid above base', sum(a['fa'] > a['base'] for a in op), 'total aid', round(sum(a['theirs'] for a in A.values())))
    print('at 82.5 target', sum(t['target'] >= .825 * t['fb'] - 1 for t in towns.values()), 'CEY>=175%', sum(t['cey'] >= 1.75 * t['fb'] for t in towns.values()))
    g = 7658399506 / 7361864552 - 1
    print('growth factor above growth in aid', sum(x['mrgf'] > g for x in towns.values()), 'of', len(towns), 'highest', max(x['mrgf'] for x in towns.values()))
    assert not bad_fb and not bad_t and [x[0] for x in bad_a] == ['352'], 'rebuild no longer matches DESE'   # 352 Devens: not a town or district with a foundation budget
