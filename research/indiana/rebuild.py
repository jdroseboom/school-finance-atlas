"""Rebuild FY 2026 basic grants from IC 20-43-6-3 with IDOE's student counts (tuition support report, appendices A, D and E).
The complexity index is not published by district, so it is solved for, and must land on a four-decimal number (IDOE rounds it, appendix E)
that equals a whole number of students over the October 1, 2024 enrollment (IDOE enrollment by grade, kindergarten to 12).
usage: python3 -I research/indiana/rebuild.py"""
import re, sys, json
sys.path.insert(0, 'research/indiana')
from xlsx_read import sheets
F, M, F27, M27 = 6967, 4001, 7071, 4015
T = open('research/indiana/source-text/m-doe-ts26.txt').read()
num = lambda x: 0 if x == '-' else float(x.replace(',', ''))
def adm():
    """Twelve numbers a row: fall and spring, non-virtual then virtual, for FY 2024, 2025 and 2026. Some virtual counts wrap to the next line."""
    out, bad, L = {}, [], open('research/indiana/source-text/m-doe-ts26-adm-rows.txt').read().split('\n')
    val = lambda l: [num(x) for x in l.split(' | ') if re.fullmatch(r'[\d,]+\.\d\d|-', x)]
    for k, l in enumerate(L):
        if not re.match(r'\d{4} \| ', l): continue
        l = re.sub(r'([A-Za-z.]) ([\d,]+\.\d\d \|)', r'\1 | \2', l, count=1); n, wrap = val(l), []
        for m in L[k+1:k+4]:
            if re.match(r'\d{4} \| |===', m): break
            wrap += val(m)
        if len(n) == 11 and not wrap: wrap = [0]  # Warren County: the dash for no virtual students is missing
        if len(n) + len(wrap) != 12: bad.append((l[:30], len(n), len(wrap))); continue
        row = []
        for slot in range(12):  # a virtual slot holding a full-size count means its own value wrapped
            take = wrap if slot % 2 and wrap and (not n or n[0] > .5*row[slot-1]) else n
            row.append(take.pop(0))
        out[l[:4]] = row
    return out, bad
def grants():
    """Basic, special education, career and technical, academic performance, non-English speaking, total."""
    t = open('research/indiana/source-text/m-doe-ts26-grants-rows.txt').read()
    return {c: [num(x) for x in re.findall(r'[\d,]+\.\d\d', m)] for c, m in re.findall(r'^(\d{4}) .*?((?: ?\|? \$[\d,]+\.\d\d){6})$', t, re.M)}
def basic(fall, vf, spr, vs, ci, f=F, m=M):
    """IC 20-43-6-3(b) and (c); IC 20-43-4-9: the fall count pays July to December, the spring count January to June.
    IDOE rounds the complexity amount per student to the cent (found by matching, not stated in the report)."""
    return sum(.5*(f*a + .85*f*v + round(ci*m + 1e-9, 2)*(a+v)) for a, v in ((fall, vf), (spr, vs)))
def solve(c, A, G):
    f, vf, s, vs = A[c][8:]; return (G[c][0] - basic(f, vf, s, vs, 0)) / (M * (f+vf+s+vs)/2)
if __name__ == '__main__':
    A, bad = adm(); G = grants(); print(len(A), 'counts;', len(G), 'grants; not parsed', bad)
    E = {r['A']: sum(float(r.get(k) or 0) for k in 'DEFGHIJKLMNOP') for r in dict(sheets('research/indiana/dl/m/enr-grade.xlsx'))['2025'][1:]}
    ok, near, off = [], [], []
    for c in sorted(set(A) & set(G)):
        if c == '5385' or not sum(A[c][8:]): continue
        ci = solve(c, A, G); r = round(ci, 4); f, vf, s, vs = A[c][8:]
        gap = G[c][0] - basic(f, vf, s, vs, r); n = ci*E[c] if E.get(c) else None
        whole = n is not None and r == round(round(n)/E[c], 4)
        (ok if abs(gap) <= 2 and whole else near if abs(gap) <= 2 else off).append((c, r, round(gap, 2), n and round(n, 2)))
    print('grant within $2 and index a whole number of students:', len(ok)); print('grant within $2 only:', len(near), near[:12]); print('off:', len(off), off[:40])
    incs = '8635 8685 8950 8980 9000 9015 9040 9090 9130 9135 9140 9145 9365 9380 9531 9538 9650 9651 9737 9829 9954 9975'.split()  # appendix E
    cols = [sum(A[c][k] for c in ['5385'] + [x for x in incs if x in A]) for k in range(8, 12)]
    print('Indianapolis with', len([x for x in incs if x in A]), 'innovation charters: counts', cols, 'missing', [x for x in incs if x not in A], 'rebuilt', round(basic(*cols, .3288)), 'actual', G['5385'][0], 'index solved', round((G['5385'][0]-basic(*cols, 0))/(M*sum(cols)/2), 5))
    tot = [sum(A[c][k] for c in A) for k in range(8, 12)]; print('all counts, FY 2026 fall and spring:', sum(tot[:2]), sum(tot[2:]), '(IDOE table 4: 995,354 and 987,909)'); print('all basic grants', sum(g[0] for g in G.values()), '(IDOE table 2: 7,543,734,063)')
    json.dump({c: solve(c, A, G) for c in A if c in G and sum(A[c][8:])}, open('research/indiana/dl/index.json', 'w'))
    for c in ('4710', '4690', '3060', '6805'):
        print(c, A[c][8:], 'enrolled Oct 2024', E[c], 'index', round(solve(c, A, G), 4), 'students', round(solve(c, A, G)*E[c], 2), G[c])
