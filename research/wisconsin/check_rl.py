"""Compare rebuilt 2026-27 revenue limits with DPI's published survey (November 16, 2026)."""
import os,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from rebuild import *
def survey():
    rows=dict(sheets(f'{D}/dpi/56656'))['DATA_1415_FORWARD']; h=rows[0]
    return {int(r['A']):{h[c]:v for c,v in r.items() if c in h} for r in rows[2:] if r.get('A','').isdigit()}
S=survey()
if __name__=='__main__':
    bad={'max':[], 'l7a':[], 'decl':[]}; k=0
    for c,r in R.items():
        if c not in S: continue
        k+=1; v=revlim(r); s=S[c]
        for a,b in (('max','NEWPP_2627'),('l7a','LINE7_2627'),('decl','DEEXMP_2627')):
            if abs(v[a]-n(s[b]))>1: bad[a].append((r['NAME'],v[a],s[b],v['pm'],s['AVGMEMPY_2627'],v['cm'],s['AVGMEMCY_2627']))
    print('districts',k,{a:len(b) for a,b in bad.items()})
    for a,b in bad.items(): print(a,*b[:8],sep='\n  ')
