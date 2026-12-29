import re, zipfile, xml.etree.ElementTree as E
N='{http://schemas.openxmlformats.org/spreadsheetml/2006/main}'
def sheets(p):
    z=zipfile.ZipFile(p); ss=[]
    if 'xl/sharedStrings.xml' in z.namelist():
        ss=[''.join(t.text or '' for t in s.iter(N+'t')) for s in E.fromstring(z.read('xl/sharedStrings.xml'))]
    names=[s.get('name') for s in E.fromstring(z.read('xl/workbook.xml')).iter(N+'sheet')]
    for i,nm in enumerate(names,1):
        rows=[]
        try: root=E.fromstring(z.read(f'xl/worksheets/sheet{i}.xml'))
        except KeyError: continue
        for r in root.iter(N+'row'):
            d={}
            for c in r.iter(N+'c'):
                v=c.find(N+'v')
                if v is None and c.get('t')=='inlineStr': d[re.match('[A-Z]+',c.get('r')).group()]=''.join(t.text or '' for t in c.iter(N+'t'))
                elif v is not None: d[re.match('[A-Z]+',c.get('r')).group()]=ss[int(v.text)] if c.get('t')=='s' else v.text
            if d: rows.append(d)
        yield nm,rows
