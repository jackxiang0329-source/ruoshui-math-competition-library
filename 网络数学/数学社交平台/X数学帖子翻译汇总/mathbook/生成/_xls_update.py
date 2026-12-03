# -*- coding: utf-8 -*-
r"""_xls_update.py —— 把本轮的复核结论回填到用户给的清单 xlsx 的"状态"列。

不引入 openpyxl：直接改 zip 里的 sheet2.xml（"修改清单"表），H 列写成 inlineStr。
输出到项目根目录的 数学推文合集_逐页质检与修改清单_已复核.xlsx。
"""
import io
import os
import re
import shutil
import sys
import zipfile
sys.stdout.reconfigure(encoding='utf-8')
SRC = (r"C:\Users\zyx12\AppData\Local\Temp\codebuddy-dropped-files"
       r"\4246e026-7a13-4e6c-8c92-875cc28349df\数学推文合集_逐页质检与修改清单.xlsx")
DST = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "数学推文合集_逐页质检与修改清单_已复核.xlsx")

DONE = '已修（本轮）'
VERI = '已核实：新版已无此问题'
DECIDE = '需你决定（超出生成器可改范围）'
REVIEW = '需逐题复核（数学内容，未擅改）'
PART = '部分完成（详见说明）'
STATUS = {}
for i in (12, 13, 16):
    STATUS[i] = DONE
for i in range(24, 30):                       # 占位符
    STATUS[i] = DONE
for i in range(30, 78):                       # 未翻译英文/混排
    STATUS[i] = DONE
for i in (20, 21, 22, 23):                    # 空白页
    STATUS[i] = VERI
for i in (1, 2, 8, 9, 10, 11):
    STATUS[i] = DECIDE
for i in (14, 15, 17, 18, 19):
    STATUS[i] = REVIEW
STATUS[3] = PART + '：PDF 书签已生成、目录页码可点；日期级纸面目录未展开'
STATUS[4] = DONE + '：2433 条来源链接已生成（原为 0），PDF 链接注释已核验'
STATUS[5] = DONE + '：新增参考文献 refs.tex（2433 条，GB/T 7714 网络资源格式）'
STATUS[6] = PART + '：新增 symbols.tex（29 个符号 + 34 条术语）；术语页码索引未做'
STATUS[7] = DONE + '：新增前言 preface.tex（约 800 字）'
STATUS.setdefault(0, '')     # 表头行


def esc(t):
    return (t.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;'))


zin = zipfile.ZipFile(SRC)
sheet = zin.read('xl/worksheets/sheet2.xml').decode('utf-8')
hdr = zin.read('xl/worksheets/_rels/sheet1.xml.rels').decode('utf-8') \
    if 'xl/worksheets/_rels/sheet1.xml.rels' in zin.namelist() else ''

out = []
n_set = 0


def fix_row(m):
    global n_set
    row = m.group(0)
    rnum = m.group(1)
    try:
        rid = int(rnum)
    except ValueError:
        return row
    st = STATUS.get(rid - 1, None)          # 表头是第 1 行
    if not st:
        return row
    n_set += 1
    cell = '<x:c r="H%s" t="inlineStr"><x:is><x:t xml:space="preserve">%s</x:t>' \
           '</x:is></x:c>' % (rnum, esc(st))
    if re.search(r'<x:c r="H%s"' % rnum, row):
        return re.sub(r'<x:c r="H%s".*?</x:c>' % rnum, cell, row, flags=re.S)
    return row[:-len('</x:row>')] + cell + '</x:row>'


sheet2 = re.sub(r'<x:row [^>]*r="(\d+)"[^>]*>.*?</x:row>', fix_row, sheet, flags=re.S)
print('回填行数 =', n_set)

zout = zipfile.ZipFile(DST, 'w', zipfile.ZIP_DEFLATED)
for it in zin.infolist():
    data = sheet2.encode('utf-8') if it.filename == 'xl/worksheets/sheet2.xml' \
        else zin.read(it.filename)
    zout.writestr(it, data)
zout.close()
print('已写出', DST)
