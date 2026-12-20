"""usage: python3 -I html2text.py in.html out.txt  -- plain text of a saved page (scripts, styles dropped)"""
import sys, re
from html.parser import HTMLParser
BLOCK = {'p','div','br','li','tr','h1','h2','h3','h4','h5','h6','table','section','article','ul','ol','blockquote'}
class P(HTMLParser):
    def __init__(s): super().__init__(convert_charrefs=True); s.o=[]; s.skip=0
    def handle_starttag(s,t,a):
        if t in('script','style','noscript'): s.skip+=1
        elif t in BLOCK: s.o.append('\n')
        elif t in('td','th'): s.o.append(' | ')
    def handle_endtag(s,t):
        if t in('script','style','noscript'): s.skip=max(0,s.skip-1)
        elif t in BLOCK: s.o.append('\n')
    def handle_data(s,d):
        if not s.skip: s.o.append(re.sub(r'\s+',' ',d))
p=P(); p.feed(open(sys.argv[1],encoding='utf-8',errors='replace').read())
t=re.sub(r'[ \t]+',' ',''.join(p.o)); t=re.sub(r'\n\s*\n+','\n',t)
open(sys.argv[2],'w',encoding='utf-8').write(t); print(sys.argv[2],len(t),'chars')
