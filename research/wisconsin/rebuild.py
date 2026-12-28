"""Rebuild 2026-27 equalization aid and revenue limits for every Wisconsin district from DPI's published inputs.
Run: python3 -I research/wisconsin/rebuild.py   (needs research/wisconsin/dl/, which is not in the repository)"""
import os,sys
D=os.path.join(os.path.dirname(os.path.abspath(__file__)),'dl'); sys.path.insert(0,D)
from xlsx_read import sheets
def n(x):
    try: return float(x)
    except (TypeError,ValueError): return 0.0
def data(f,sheet):
    rows=dict(sheets(f'{D}/dpi/{f}'))[sheet]; h=rows[0]
    out={}
    for r in rows[1:]:
        d={h[c]:v for c,v in r.items() if c in h}
        code=r.get('A','')
        if code.isdigit() and 'B' in r: out[int(code)]=d|{'NAME':r['B']}
    return out
def r0(x): return int(x+0.5) if x>=0 else -int(-x+0.5)
def equal(d):
    m,cost,val=n(d['A7']),n(d['E5']),n(d['F1'])
    prim=min(cost,1000*m); sec=min(cost,n(d['E9'])*m)-prim; ter=max(cost-prim-sec,0)
    def tier(c,g): return round(c/(g*m),8)*(g*m-val) if m else 0   # the state rounds each rate to 8 decimals
    p=max(tier(prim,n(d['G1'])),0); s=tier(sec,n(d['G6'])); t=tier(ter,n(d['G11']))
    if s<0: s_t=0            # s. 121.08: negative secondary not charged against primary
    else: s_t=max(s+t,0)     # negative tertiary reduces secondary only
    return p,s,t,p+s_t
def revlim(d):
    base=n(d['Line12A_py'])+n(d['computer_aid_py'])+n(d['HIPOV_PY'])+n(d['persprop_py'])+n(d['LEVY10C_PY'])+n(d['LEVY38C_PY'])+n(d['LEVY41C_PY'])-n(d['AIDPENPY'])-n(d['NONREXMP'])
    y=[n(d[f'fte3f{a}s']) for a in (23,24,25,26)]
    pm,cm=r0(sum(y[:3])/3),r0(sum(y[1:])/3)
    bpm=round(base/pm+1e-9,2) if pm else 0
    inc=n(d['LINE4A'])+max(n(d['LOWRCEILING'])-(bpm+n(d['LINE4A']))-n(d['LINE4C']),0)
    mx=round(bpm+inc,2); l7a=r0(mx*cm)
    return dict(base=base,pm=pm,cm=cm,bpm=bpm,max=mx,l7a=l7a,hh=max(r0(base)-l7a,0) if cm<pm else 0,decl=r0((pm-cm)*mx) if pm>cm else 0)
E=data('56167','DATA'); R=data('56747','Data')
if __name__=='__main__':
    off=[]
    for c,d in E.items():
        got,st=equal(d)[3],n(d['H1A'])
        if abs(got-st)>1: off.append((c,d['NAME'],round(got),round(st),[round(x) for x in equal(d)[:3]]))
    print('equalization aid: districts',len(E),'| off by more than $1:',len(off)); print(*off[:15],sep='\n')
    M=data('56656','Import area') if 0 else {}
    kind={1930000:'K-12',5790000:'UHS',2895000:'K-8'}
    if 'list' in sys.argv:
        print('code|name|type|members|value/member|cost/member|prim|sec|ter|eq aid|gen aid 27|gen aid 26|RL/member|3yr avg|ref nonrec|ref rec|LRC?|levy10|choice|SNSP|decl')
        for c,d in sorted(E.items(),key=lambda x:-n(x[1]['A7'])):
            r=R.get(c); v=revlim(r) if r else {}; p,s,t,g=equal(d); m=n(d['A7']) or 1
            print(c,d['NAME'],kind.get(int(n(d['G1'])),'?'),int(m),round(n(d['F1'])/m),round(n(d['E5'])/m),round(p),round(s),round(t),round(g),d['I5'],r and r['Line12A_py'],v.get('max'),v.get('cm'),r and r['REFNRCY'],r and r['REFRCY'],'LRC' if v and v['bpm']+325<11000 else '',r and r['LEVY10C_CY'],r and r['LINE10H_amount'],r and r['LINE10I_AMOUNT'],v.get('decl'),sep='|')
