"""Words that show and words in all, tables included. Usage: python3 -I scripts/sources/count-words.py <page.md>"""
import re, sys
body = open(sys.argv[1]).read().split('\n---\n', 1)[1]
FOLD = r'<details class="more">\n(<summary>.*?</summary>).*?</details>'
def words(t):
    t = re.sub(r'<svg.*?</svg>', '', t, flags=re.S)
    return len(re.sub(r'\]\([^)]*\)', ']', re.sub(r'<[^>]+>', ' ', t)).replace('|', ' ').split())
print('showing', words(re.sub(FOLD, r'\1', body, flags=re.S)), 'all', words(body), 'folds', body.count('<details class="more">'))
