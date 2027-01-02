"""python3 -I rebuild.py : recompute FY 2027 equalization from the inputs printed in each BSA-55 report
(A.R.S. 15-943, 15-945, 15-947, 15-961, 15-971) and compare with the report's own results."""
import re, os
H=os.path.dirname(os.path.abspath(__file__)); BASE=5215.53; QTR=1.5128; MILE=3.07
# weights copied from A.R.S. 15-943, not from the report
ADD={'ELL':.115,'K-3':.06,'K-3 (Reading)':.04,'HI':4.771,'MD-R,A-R,SID-R':6.024,'MD-SC,A-SC,SID-SC':5.988,'MD-SSI':7.947,
 'OI-R':3.158,'OI-SC':6.773,'P-SD':3.595,'DD,ED,MIID,SLD,SLI,OHI':.292,'ED-P':4.822,'MOID':4.421,'VI':4.806,'FRPL':.022,'G':.007}
BAND={'PSD':1.45,'K-8,UE':1.158,'9-12':1.268}; AOI=(1,.95,.85)
n=lambda s:float(s.replace(',','').replace('$',''))
def near(a,b,what,tol=1):
    assert abs(a-b)<=tol,(what,a,b); return a
def load(name):
    t=open(f'{H}/source-text/ade-bsa55-{name}.txt').read(); rows={}
    for k in list(BAND)+list(ADD):
        m=re.search(r'^'+re.escape(k)+r' ([\d,.]+) ([\d,.]+) ([\d,.]+) ([\d.]+) [\d,.]+ [\d,.]+ [\d,.]+$',t,re.M); assert m,(name,k)
        rows[k]=[n(x) for x in m.groups()]
    return t,rows
def one(t,pat):
    m=re.search(pat,t); assert m,pat; return n(m.group(1))
def district(name,small=False):
    t,r=load(name); w=dict(ADD); w.update(BAND)
    if small: w.update({'K-8,UE':1.559,'9-12':1.669})   # 1-99 students, small isolated: 15-943(1)
    for k in r:
        if any(r[k][:3]): assert abs(r[k][3]-w[k])<1e-9,(name,k,r[k][3],w[k])
    weighted=sum(sum(r[k][i]*a for i,a in enumerate(AOI))*w[k] for k in r)
    near(weighted,one(t,r'Total Weighted ADM ([\d,.]+)'),'weighted',.01)
    tei=max(1,one(t,r'Calculated Teachers Experience Index \(FY26\) ([\d.]+)'))
    bsl=weighted*BASE*tei+one(t,r'Total Base Support Level Adjustments \$([\d,.]+)')
    near(bsl,one(t,r'FY27 Adjusted Base Support Level \(BSL\) \$([\d,.]+)'),'BSL',60)
    tsl=one(t,r'FY27 Transportation Support Level \(TSL\) \+? ?\$([\d,.]+)')
    rcl=one(t,r'FY27 Revenue Control Limit \(RCL\) \$([\d,.]+)'); dsl=bsl+tsl
    near(dsl,one(t,r'FY27 District Support Level \(DSL\) \$([\d,.]+)'),'DSL',60)
    low=min(dsl,rcl); ps,hs=[sum(x for x in y) for y in ([sum(r[k][:3])*w[k] for k in ('PSD','K-8,UE')],[sum(r['9-12'][:3])*w['9-12']])]
    d=re.search(r'Adjusted FY27 DAA Base Allocation \$([\d,.]+) \$([\d,.]+) \$([\d,.]+)',t); daa=[n(x) for x in d.groups()]
    nav=one(t,r'Equalization Assessed Valuation \$([\d,.]+)'); levy=nav/100*QTR
    bases=[low*ps/(ps+hs)+daa[0], low*hs/(ps+hs)+daa[1]]; aid=[max(0,b-levy) for b in bases]
    rep=[n(x) for x in re.search(r'FY27 Equalization Assistance \$([\d,.]+) \$([\d,.]+) \$([\d,.]+)',t).groups()]
    near(sum(aid),rep[2],'aid',60)
    adm=one(t,r'Total of Unweighted ADM ([\d,.]+)')
    print(f'{name:12} adm {adm:,.0f} weighted {weighted:,.2f} BSL {bsl:,.0f} TSL {tsl:,.0f} DSL {dsl:,.0f} RCL {rcl:,.0f} DAA {daa[2]:,.0f} base {sum(bases):,.0f} levy/band {levy:,.0f} local {sum(min(b,levy) for b in bases):,.0f} aid {sum(aid):,.2f} report {rep[2]:,.2f}; NAV/student {nav/adm:,.0f}; base/student {sum(bases)/adm:,.0f}')
for a in ('glendale','scottsdale','mesa','tucson'): district(a)
district('young',True)
# Glendale transportation: miles x rate x 180 days, 12% activity trips, extended-year miles x rate
tr=2040.63*MILE*180; near(tr+tr*.12+2630*MILE,1271044.50,'Glendale TSL',.02)
near((74.43+7693.025)*549.45,4267828.15,'Glendale DAA',.02)
# charter: weighted count x base level + audit + additional assistance; no levy subtracted (15-185)
t,r=load('legacy-mesa'); w={**ADD,**BAND}; wt=sum(r[k][0]*w[k] for k in r)
near(wt*BASE+23700+451.7418*2174.54,4402632.99,'charter',3); print('charter ok',round(wt,4))
