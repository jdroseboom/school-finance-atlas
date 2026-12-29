"""For each page figure that check-page.py does not find: is it a rounding of a packet number, or a listed calculation?
Usage: python3 -I research/massachusetts/check_figures.py"""
import re,subprocess
pg='src/content/states/massachusetts.md'; pk='research/massachusetts/sources.md'
out=subprocess.run(['python3','-I','scripts/sources/check-page.py',pg,pk],capture_output=True,text=True).stdout
q=' '.join(l for l in open(pk).read().split('\n') if l.startswith('>'))
nums={float(x.replace(',','')) for x in re.findall(r'\d[\d,]*\.?\d*',q) if x.replace(',','').replace('.','',1).isdigit()}
C={}
# foundation budget, contribution, aid, last year's aid, students, FY25 required, FY25 actual
V=dict(Brockton=(352935379,64908147,288027232,282074317,16574,321491912,307566022),Boston=(1258580176,1038328645,254265561,245309561,55975,1182075543,1629284358),
Wellesley=(54901422,45293673,11568736,10942336,3915,54537874,109802848),Abington=(34347724,19908440,15164118,14812278,2199,32236385,36623077),
Mohawk=(12109032,7588302,6489734,6372134,735,13524402,19273813),Hoosac=(19737213,7102142,12635071,12259184,1121,18240973,20351060))
for d,(f,c,a,b,n,r,s) in V.items():
    C.update({f'{d} foundation aid':f-c,f'{d} guaranteed':b+160*n,f'{d} aid %':round(a/f*100,1),f'{d} local %':round(c/f*100,1),f'{d} required':a+c,f'{d} required %':round((a+c)/f*100,1),f'{d} spending %':round(s/r*100,1)})
B=[(536,5322.83),(1233,10645.84),(6654,10702.10),(3692,10332.75),(4227,12238.67),(500,18046.96),(657,33245.60),(158,43481.32),(2745,3095.43),(1065,3319.83),(1358,3983.77),(12509,9647.81)]
for i,(n,x) in enumerate(B): C[f'Brockton line {i+1}']=round(n*x)
assert abs(sum(n*x for n,x in B)-352935379.10)<.01
for t,(f,c) in dict(Ashfield=(2170190,1700087),Buckland=(2484710,1427701),Charlemont=(518958,313166),Colrain=(2453258,1262391),Hawley=(172986,121468),Heath=(1132273,397370),Plainfield=(990739,602159),Shelburne=(2185916,1760043),Adams=(14354337,4497272),Cheshire=(5382876,2604870)).items(): C[f'{t} share']=round(c/f*100,1)
T,L,St,F=25557970,12755197,10791502,2011271; M=914958
assert L+St+F==T
C.update({'state share 27':round(8736702268/15831160082*100,1),'aid share 27':round(7658399506/15831160082*100,1),'req share 27':round(16395101774/15831160082*100,1),
'FY24 short':295646848-289073973,'FY24 short %':2.2,'FY25 short %':round(13925891/321491912*100,1),'FY26 carried':358646736-344720845,'minimum 26':2200*150,'growth':1.0312,'low income %':77.5,'Boston growth %':5.83,
'index cap':4.5,'local pp':round(L*1000/M),'state pp':round(St*1000/M),'fed pp':round(F*1000/M),'local':L*1000,'state':St*1000,'fed':F*1000,'total':T*1000,
'local %':round(L/T*100,1),'state %':round(St/T*100,1),'fed %':round(F/T*100,1),'US bar':round(21065/27933*100,1)})
C.update({'Brockton heads':536+1233+6654+3692+4227+500})
assert 16842-536/2==16574
C['factors above aid growth']=194 # rebuild.py prints it
C.update({'US local':8954,'US state':9651,'US federal':2460}) # NCES tables 1 and 4, same row as on the Wisconsin page
assert 295646848-289073973+256490752+58428285==321491912 and 8736702268+7658399506==16395101774
assert 87+51+152+60==350 and round(576528/890143*100)==65
SKIP={'0545','122016','12275','1268','199708','5006','41.00','2015','2017'} # addresses, document and bill numbers, years
bad=0
for n in re.findall(r'^FIGURE (\S+)$',out,re.M):
    if n in SKIP: continue
    x=float(n.lstrip('$').replace(',','')); hit=[k for k,v in C.items() if abs(v-x)<.006]
    if hit: print(n,'calc:',hit[0]); continue
    r=[y for y in nums if y==x or (x>100 and round(y)==x) or round(y,2)==x or round(y,1)==x]
    if r: print(n,'packet:',r[0])
    else: bad+=1; print(n,'*** NOT FOUND')
print('not found:',bad)
