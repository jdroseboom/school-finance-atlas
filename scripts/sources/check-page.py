"""usage: python3 -I check-page.py <state.md> <packet.md>
Compare every quotation of 8+ characters and every figure on the page with the packet's quoted passages."""
import re,sys
page=open(sys.argv[1]).read(); packet=open(sys.argv[2]).read()
quotes=' '.join(re.sub(r'^>\s?','',l) for l in packet.split('\n') if l.startswith('>'))
norm=lambda t: re.sub(r'\s+',' ',t.replace('\u201c','"').replace('\u201d','"').replace('\u2019',"'").replace('\u2018',"'").replace('- ','-')).lower()
Q=norm(quotes)
fm,body=re.match(r'^---\n(.*?)\n---\n(.*)$',page,re.S).groups()
fm=fm.split('\nsources:')[0]
fmq='\n'.join(re.sub(r'^[^"]*"|"\s*$','',l).replace('\\"','\u0001').replace('"','').replace('\u0001','"') for l in fm.split('\n'))
txt=fmq+'\n'+body
txt=re.sub(r'<a href="[^"]*">','',txt); txt=re.sub(r'\]\([^)\s]*\)',']',txt); txt=re.sub(r'<[^>]+>',' ',txt)
miss=0
for para in txt.split('\n'):
    for q in re.findall(r'"([^"]{8,})"',para.replace('\\n\\n','\n')):
        if norm(q).rstrip('.,') not in Q: miss+=1; print('QUOTE ',q[:160])
nums=sorted({n.rstrip('.,') for n in re.findall(r'\$?\d[\d,]*\.?\d*',txt)})
for n in nums:
    b=n.lstrip('$')
    if len(b)>2 and not re.search(r'(?<![\d.])'+re.escape(b)+r'(?!\d)',Q): print('FIGURE',n)
print('done; quotes not matched:',miss)
