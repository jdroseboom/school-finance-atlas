"""For each page figure that check-page.py does not find: is it a rounding of a packet number, or a listed calculation?"""
import re,subprocess
pg='src/content/states/wisconsin.md'; pk='research/wisconsin/sources.md'
out=subprocess.run(['python3','-I','scripts/sources/check-page.py',pg,pk],capture_output=True,text=True).stdout
q=' '.join(l for l in open(pk).read().split('\n') if l.startswith('>'))
nums={float(x.replace(',','')) for x in re.findall(r'\d[\d,]*\.?\d*',q) if x.replace(',','').replace('.','',1).isdigit()}
V=dict(Bel=(3069267814,6268,77348803.15),Mil=(44917839800,66353,1062137975.30),Mad=(47380662661,27037,515688585.93),Gib=(7222292258,509,18184536.55),But=(180774037,129,1539141.03),Gr=(2409842162,1340,21348532.92),UHS=(3380173604,898,16257050.95))
L=dict(Bel=(75283432,77298197,59035135,61144427,16248298,16153770,0,3418996286),Mil=(1058262348,1141807378,705843407,716398423,352418941,425408955,26000000,48243370900),Mad=(466530908,497061721,56511407,49482070,410019501,447579651,64706831,49131120565),Gib=(13072602,13119418,54975,54975,13017627,13064443,3711032,7909825408),But=(1650915,2182389,735575,631685,915340,1550704,125000,194800321),Gr=(19898574,20136936,9430108,8353044,10468466,11783892,2048163,2487937182),UHS=(14011201,14034948,4688364,5047309,9322837,8987639,5586976,3508154043))
C={}
for d,(v,m,c) in V.items(): C[f'{d} value per student']=round(v/m); C[f'{d} cost per student']=round(c/m)
for d,(l0,l1,a0,a1,t0,t1,o,e) in L.items():
    C.update({f'{d} limit change':abs(l1-l0),f'{d} aid change':abs(a1-a0),f'{d} tax change':abs(t1-t0),f'{d} aid %':round(a1/l1*100,1),f'{d} total tax':t1+o,f'{d} rate':round((t1+o)/e*1000,2)})
C.update({'Beloit prim %':round((1-489672.593/1930000)*100,2),'sec %':round((1-489672.593/2290124)*100,2),'ter %':round((1-489672.593/1157514)*100,2),'all %':round(60559975.11/77348803.15*100,2),
 'aid left':round(60536375-2263885.33-273518.2-8154975.25),'two deductions':2263885+273518,'oe+service':217476+49661,'total levies':5619245496+1270548829,'four years of 325':1300,'both Waterford':round(9.71,2),
 'Chilton':11361.57,'Norris':41023.5,'local share':round(6789399/15680578*100,1)})
bad=0
for n in re.findall(r'^FIGURE (\S+)$',out,re.M):
    x=float(n.lstrip('$').replace(',','')); hit=[k for k,v in C.items() if abs(v-x)<.006]
    if hit: print(n,'calc:',hit[0]); continue
    r=[y for y in nums if y==x or (x>100 and round(y)==x) or abs(y*1e3-x)<1 or abs(y*1e6-x)<1]
    print(n,'packet:',r[0]) if r else (print(n,'*** NOT FOUND'),)
