# -*- coding: utf-8 -*-
import fitz

for f in ['美国普特南大学生数学竞赛-试题与题解.pdf', '美国普特南大学生数学竞赛-题解.pdf', '美国普特南大学生数学竞赛-试题.pdf']:
    print('=' * 20, f, '=' * 20)
    doc = fitz.open(f)
    page = doc[0]
    # 封面所有文本（按 y 排序）
    spans = []
    for b in page.get_text('dict')['blocks']:
        for l in b.get('lines', []):
            for s in l['spans']:
                spans.append((s['bbox'], s['text']))
    spans.sort(key=lambda x: x[0][1])
    for bb, t in spans:
        print('cover: y=%6.1f x0=%6.1f x1=%6.1f ctr=%6.1f w=%6.1f %r' %
              (bb[1], bb[0], bb[2], (bb[0] + bb[2]) / 2, bb[2] - bb[0], t))
    # 水印检查：前 5 页
    wm = sum(1 for i in range(min(5, len(doc))) if '公众号' in doc[i].get_text())
    wm2 = sum(1 for i in range(min(5, len(doc))) if '杂货铺' in doc[i].get_text())
    print('watermark pages (first 5): 公众号=%d 杂货铺=%d' % (wm, wm2))
    doc.close()