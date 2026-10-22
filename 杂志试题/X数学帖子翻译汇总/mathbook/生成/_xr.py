# -*- coding: utf-8 -*-
"""_xr.py —— 标准库读 xlsx：列出工作表、表头、行数，并导出为 tsv 供逐条对照。"""
import io
import re
import sys
import xml.etree.ElementTree as ET
import zipfile
sys.stdout.reconfigure(encoding='utf-8')
P = (r"C:\Users\zyx12\Downloads\Chrome\数学通报"
     r"\X数学推文合集_第二轮逐页深化质检_含积分与版式专项.xlsx")
NS = "{http://schemas.openxmlformats.org/spreadsheetml/2006/main}"
Z = zipfile.ZipFile(P)
print('内部文件:', [n for n in Z.namelist() if 'worksheets' in n])
shared = []
if 'xl/sharedStrings.xml' in Z.namelist():
    for si in ET.fromstring(Z.read('xl/sharedStrings.xml')).findall(NS + 'si'):
        shared.append("".join(t.text or "" for t in si.iter(NS + 't')))
wb = ET.fromstring(Z.read('xl/workbook.xml'))
rels = ET.fromstring(Z.read('xl/_rels/workbook.xml.rels'))
rmap = {r.get('Id'): r.get('Target') for r in rels}
sheets = [(s.get('name'), rmap[s.get('{http://schemas.openxmlformats.org/'
          'officeDocument/2006/relationships}id')])
          for s in wb.find(NS + 'sheets')]


def rows_of(target):
    path = 'xl/' + target.lstrip('/').replace('xl/', '')
    if path not in Z.namelist():
        path = 'xl/worksheets/' + target.split('/')[-1]
    root = ET.fromstring(Z.read(path))
    out = []
    for row in root.iter(NS + 'row'):
        vals = {}
        for c in row.findall(NS + 'c'):
            col = re.match(r"[A-Z]+", c.get('r') or 'A').group(0)
            t, v, isel = c.get('t'), c.find(NS + 'v'), c.find(NS + 'is')
            if t == 's' and v is not None:
                val = shared[int(v.text)]
            elif t == 'inlineStr' and isel is not None:
                val = "".join(x.text or "" for x in isel.iter(NS + 't'))
            else:
                val = v.text if v is not None else ''
            if val:
                vals[col] = re.sub(r"\s+", " ", val)
        if vals:
            out.append(vals)
    return out


for name, target in sheets:
    rs = rows_of(target)
    keys = sorted(set(k for r in rs for k in r), key=lambda x: (len(x), x))
    print('\n===== 表 %s：%d 行，列 %s =====' % (name, len(rs), keys))
    for r in rs[:3]:
        print('  ' + ' | '.join('%s:%s' % (k, r.get(k, '')[:60]) for k in keys))
    fn = '_x2_%s.tsv' % re.sub(r'[^\w]', '', name)[:12]
    with io.open(fn, 'w', encoding='utf-8', newline='\n') as f:
        for r in rs:
            f.write("\t".join(r.get(k, '') for k in keys) + "\n")
    print('  -> %s' % fn)
