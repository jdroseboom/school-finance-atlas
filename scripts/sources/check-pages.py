"""usage: python3 -I scripts/sources/check-pages.py <sources.md> <source-text folder>  (Kansas file names only; adjust the filter for another state) -- does each opinion quote start on the page its label cites?"""
import re,sys,os
t=open(sys.argv[1]).read().split('\n'); d=sys.argv[2]; ws=lambda s:re.sub(r'\s+',' ',s).strip()
def pages(f):
    raw=open(os.path.join(d,f)).read(); parts=re.split(r'=== (?:PAGE|Page|page)\s*(\w+)\s*===|(\x00)',raw)
    out='';marks=[]
    i=1
    out=ws(parts[0])+' '
    while i<len(parts):
        marks.append((len(out),parts[i] or parts[i+1])); seg=parts[i+2]
        if parts[i]: out=re.sub(r' \d+ $',' ',out); marks[-1]=(len(out),marks[-1][1])
        out+=ws(seg)+' '; i+=3
    return out,marks
cache={};files=[];fact='';ok=bad=skip=0;src=''
for l in t:
    if l.startswith('### '): src=l[4:12];files=[]
    m=re.match(r'- File: (.+)',l)
    if m: files=[x.strip() for x in m[1].split(',')]
    if l.startswith('**Fact:**'): fact=l
    if l.startswith('> ') and files and re.match('gannon-|montoy|usd-229|knowles|petrella',files[0]):
        pin=fact.split('—')[0]; c=re.search(r'(?:at|pp?\.)\s*(\d+\w?)(?:-(\d+))?',pin)
        q=ws(l[2:])
        if not c: skip+=1; continue
        a=c[1]; hit=None
        for f in files:
            if f not in cache: cache[f]=pages(f)
            o,mk=cache[f]; k=o.find(q[:60])
            if k>=0 and mk:
                pg=[p for s,p in mk if s<=k]; hit=pg[-1] if pg else 'before first'
                if hit==a: break
        if hit is None: skip+=1
        elif hit==a: ok+=1
        else: bad+=1; print(src,'cites',a,'text starts on',hit,'|',fact[10:90])
print(ok,'on cited page,',bad,'differ,',skip,'not testable')
