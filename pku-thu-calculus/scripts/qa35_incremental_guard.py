#!/usr/bin/env python3
"""QA35: source pairing, source SHA, snapshots and historical unique-slot guard.
This checks STRUCTURE only; it is not a mathematical proof or PDF build test.
"""
import hashlib, json, pathlib, re
root=pathlib.Path(__file__).resolve().parents[1]
meta=root/'meta'
q=json.loads((meta/'qa35_24_strict_math_checks_2026-10-30.json').read_text())
s=json.loads((meta/'qa35_24_full_question_answer_snapshot_2026-10-30.json').read_text())
names=["01-topics-foundations.tex","02-topics-advanced.tex","03-exams-historical.tex","04-exams-current.tex"]
expected=[808,692,1273,258]
assert len(q['checks'])==len(s['pairs'])==24
seen=set()
for i,name in enumerate(names):
    raw=(root/'book'/name).read_bytes()
    blob=hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\\0'+raw).hexdigest()
    assert blob==q['source_git_blob_sha'][name],(name,blob)
    text=raw.decode('utf-8')
    if i<2:
        n=len(re.findall(r'\\\\problem\\{|\\\\begin\\{taskbox\\}',text))
        a=len(re.findall(r'\\\\solution\\b|\\\\ans\\b',text))
    else:
        n=len(re.findall(r'\\\\begin\\{paperbox\\}',text))
        a=len(re.findall(r'\\\\ans\\b',text))
    assert (n,a)==(expected[i],expected[i]),(name,n,a)
    for p in s['pairs']:
        if p['source_file']==name:
            assert p['question_tex'] in text and p['archived_answer_tex'] in text,p['slot']
            assert p['source_git_blob_sha']==blob
for c,p in zip(q['checks'],s['pairs']):
    assert c['slot']==p['slot']
    assert c['slot'] not in seen
    seen.add(c['slot'])
assert len(seen)==24 and sum(x.startswith('T') for x in seen)==12
assert sum(x.startswith('E') for x in seen)==12
assert len({c['round'] for c in q['checks']})==12
print('QA35 structural guard passed; 24 new slots, 3031 paired archive slots. This is NOT proof of mathematics.')
