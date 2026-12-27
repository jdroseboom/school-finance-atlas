#!/usr/bin/env python3
"""Rebuild Montana FY 2027 district general fund limits, direct state aid and countywide BASE mills from the statute.
Inputs: dl/FY2027_Budget.xlsx, dl/FY2027_FP9.xlsx, source-text/FY2027_PreliminaryBudgetDataSheets.txt. Run: python3 -I rebuild-check.py
Statute: MCA 20-9-306, 20-9-311, 20-9-321, 20-9-362, 20-9-366, 20-9-368 (2025)."""
import os, re, zipfile, xml.etree.ElementTree as E

H = os.path.dirname(os.path.abspath(__file__))
N = '{http://schemas.openxmlformats.org/spreadsheetml/2006/main}'
SHOW = ['0003', '0965', '0966', '0400', '0401', '0659', '0546']


def sheets(p):
    z = zipfile.ZipFile(p)
    ss = [''.join(t.text or '' for t in s.iter(N + 't')) for s in E.fromstring(z.read('xl/sharedStrings.xml'))]
    names = [s.get('name') for s in E.fromstring(z.read('xl/workbook.xml')).iter(N + 'sheet')]
    for i, nm in enumerate(names, 1):
        rows = []
        for r in E.fromstring(z.read(f'xl/worksheets/sheet{i}.xml')).iter(N + 'row'):
            d = {}
            for c in r.iter(N + 'c'):
                v = c.find(N + 'v')
                if v is not None:
                    d[re.match('[A-Z]+', c.get('r')).group()] = ss[int(v.text)] if c.get('t') == 's' else v.text
            rows.append(d)
        yield nm, rows


bud = dict(sheets(os.path.join(H, 'dl/FY2027_Budget.xlsx')))['OPIBUD27']
head = bud[1]
D = [{head[k]: v for k, v in r.items() if k in head} for r in bud[2:] if r.get('A') == '2027']
f = lambda d, k: float(d.get(k) or 0)

# data sheets: special education percentage in the maximum, housing increase, county and statewide tax base figures
num = lambda s: float(s.replace(',', ''))
SH, CO, UN = {}, {}, {}
TX, le = {}, None
for page in re.split(r'=== PAGE \d+ ===\n', open(os.path.join(H, 'source-text/FY2027_PreliminaryBudgetDataSheets.txt')).read()):
    m = re.search(r'\b\d\d [A-Z][A-Za-z &.]+\n(?:District: ?)?(\d{4}) ', page)
    le = m[1] if m else le
    TX[le] = TX.get(le, '') + page
CONUM = {d['LE']: d['CO'] for d in D}
for le, part in TX.items():
    m = re.search(r'20-9-306\(9\), MCA\]\s*([\d.]+)%', part) or re.search(r'Maximum Budget Limit Increase Amount\s*([\d.]+)%', part)
    i = re.search(r'Maximum Budget Limit Increase Amount\s*(?:[\d.]+%\s*)?([\d,]+\.\d\d)', part)
    if m and i:
        SH[le] = (num(m[1]) / 100, num(i[1]))
    # budget units: the ANB, basic and per-ANB amounts marked "+" are the ones used
    UN[le] = [tuple(num(x) for x in u) for u in re.findall(r'([\d,]+) ([\d,]+\.\d\d) ([\d,]+\.\d\d) \+', part)]
    m = re.search(r'County Taxable Value ([\d,]+) ([\d,]+)', part)
    g = re.search(r'BASE GTBA Area ([\d,.]+) ([\d,.]+)', part)
    if m and g:
        CO[CONUM.get(le)] = (num(m[1]), num(g[1]), num(g[2]))


def basic(anb, first, step, limit, size):
    return first + step * max(0, (int(anb) - limit) // size) if anb else 0


def per_anb(anb, top, drop, stop):
    n = min(anb, stop)
    return n * top - drop * n * (n - 1) / 2 + max(0, anb - stop) * (top - drop * (stop - 1))


TYPES = [((62554, 3128, 250, 25), (6691, .20, 1000)), ((125110, 6255, 450, 45), (8567, .50, 800)), ((375333, 18768, 800, 80), (8567, .50, 800))]
UNITS = [0, 0, [], []]


def rebuild(d):
    b = p = 0
    for anb, sb, sp in UN.get(d['LE'], []):
        hit = [(basic(anb, *B), per_anb(anb, *P)) for B, P in TYPES if abs(per_anb(anb, *P) - sp) < .01 and sb in (basic(anb, *B), 0)]
        UNITS[0] += 1
        UNITS[1] += bool(hit)
        if hit and not sb:
            UNITS[2].append((d['LE NAME'], anb))     # charter school with no basic entitlement of its own
        b += (hit[0][0] if hit and sb else sb); p += hit[0][1] if hit else sp
        if not hit:
            UNITS[3].append((d['LE NAME'], anb, sb, sp))
    pay = sum(f(d, k) for k in ('QEPymt', 'At Risk Pymt', 'IEFor All Pymt', 'Ai Achieve', 'Data For Achievement'))
    sd, sc = f(d, 'SPEDDIST'), f(d, 'SPEDCOOP')
    ratio, inc = SH.get(d['LE'], (1.75, 0))
    ratio = ratio + 1 if ratio <= 1 else ratio      # the sheet prints the part above 100 percent
    return dict(basic=b, per=p, pay=pay, DSA=.447 * (b + p), BASE=.8 * (b + p) + pay + 1.4 * sd + .4 * sc,
                MAX=b + p + pay + ratio * sd + (ratio - 1) * sc + inc)


R = {d['LE']: rebuild(d) for d in D}
print('budget units matched to a statutory rate:', UNITS[1], 'of', UNITS[0], '\n no basic entitlement:', UNITS[2], '\n unmatched:', UNITS[3][:12])
live = [d for d in D if f(d, 'GF BASE')]
for k, col in (('DSA', 'DSA FDTN'), ('BASE', 'GF BASE'), ('MAX', 'GF MAX')):
    miss = [(d['LE'], d['LE NAME'], round(f(d, col) - R[d['LE']][k], 2)) for d in live if abs(f(d, col) - R[d['LE']][k]) > 1]
    print(f'{k}: {len(live) - len(miss)} of {len(live)} districts within $1; misses:', miss[:14])
for d in D:
    if d['LE'] in SHOW:
        r = R[d['LE']]
        print(d['LE'], d['LE NAME'], {k: round(v, 2) for k, v in r.items()}, '| file', d['DSA FDTN'], d['GF BASE'], d['GF MAX'], '| budget', d['GF BDGT'], 'mult', SH.get(d['LE']))

# countywide levy: requirement / (aid per mill + county mill value)
mills = {r['E']: (r['F'], float(r.get('N') or 0), float(r.get('O') or 0)) for r in dict(sheets(os.path.join(H, 'dl/FY2027_FP9.xlsx')))['PivotCountyMills'] if re.fullmatch(r'\d\d', r.get('E', ''))}
RATIO = (48.03, 85.82)      # OPI, "General Fund GTB Subsidy Per Mill FY2027", April 30, 2026
out, IMP = [], []
for co, (tv0, gE, gH) in sorted((k, v) for k, v in CO.items() if k):
    req = [0, 0]; tv = [0, 0]
    for d in D:
        if d['CO'] != co:
            continue
        aid = sum(f(d, k) for k in ('DSA FDTN', 'SPEDDIST', 'QEPymt', 'At Risk Pymt', 'IEFor All Pymt', 'Ai Achieve', 'Data For Achievement'))
        need = max(0, f(d, 'GF BASE') - aid - f(d, 'DSA NISO') - f(d, 'FBR GF') - (f(d, 'NLREV GF') - f(d, 'NLR OB')))
        for j, (c, lv) in enumerate((('RATIO EL', 'EL'), ('RATIO HS', 'HS'))):
            req[j] += need * f(d, c)
            tv[j] += f(d, 'TAX VAL') if d['Level'] in (lv, 'K12') else 0
    gt = [max(0, (g * x - tv0) / 1000) for g, x in zip((gE, gH), RATIO)]
    calc = [q / (a + t / 1000) if a + t else 0 for q, a, t in zip(req, gt, tv)]
    IMP.append((mills[co][0], *[((q / m - t / 1000) * 1000 + tv0) / g if m and g else 0 for q, m, t, g in zip(req, mills[co][1:], tv, (gE, gH))], *req, *tv, tv0))
    out.append((co, mills[co][0], calc[0], mills[co][1], calc[1], mills[co][2], gt))
for j, nm in ((2, 'elementary'), (4, 'high school')):
    print(nm, 'county BASE mills within 0.5:', sum(abs(o[j] - o[j + 1]) <= .5 for o in out), 'of', len(out))
for o in out:
    if o[1] in ('Beaverhead', 'Yellowstone', 'Glacier', 'Phillips', 'Madison') or max(abs(o[2] - o[3]), abs(o[4] - o[5])) > 1.5:
        print(o[0], o[1], *(round(x, 2) for x in o[2:6]), 'aid per mill', [round(x) for x in o[6]])
import statistics
print('ratio each county\'s mills imply, median:', [round(statistics.median(i[j] for i in IMP if i[j]), 2) for j in (1, 2)])
