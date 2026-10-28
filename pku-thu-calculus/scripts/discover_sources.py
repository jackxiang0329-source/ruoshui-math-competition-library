#!/usr/bin/env python3
"""Refresh remote *metadata only*; never commits original PDFs or claims they are TeX.

Sources are public PKU teaching pages and the public THU-math-source GitHub tree.
Network failures preserve the previous snapshot and return nonzero.
"""
import argparse,csv,json,os,re,sys,urllib.request
from html.parser import HTMLParser
from pathlib import Path
from datetime import datetime,timezone
from urllib.parse import urljoin,urlparse,quote

ROOT=Path(__file__).resolve().parents[1]
DEST=ROOT/'meta'/'discovered_sources.json'
PKU_PAGES={
 'PKU-MATHANALYSIS-2017-FALL':'https://math.pku.edu.cn/teachers/wangjj/2017fall/index.html',
 'PKU-ADV-MATH-A-2021-FALL':'https://math.pku.edu.cn/teachers/wangjj/2021fall/index.html'
}
THU_REPO='mathsdream/THU-math-source'
class AnchorParser(HTMLParser):
 def __init__(self):super().__init__();self.urls=[]
 def handle_starttag(self,tag,attrs):
  if tag!='a':return
  d=dict(attrs);href=d.get('href','')
  if re.search(r'\.pdf(?:\?|$)',href,re.I):self.urls.append(href)
def get(url):
 req=urllib.request.Request(url,headers={'User-Agent':'PKU-THU-Math-SourceIndexer/1.0 (academic provenance)'})
 with urllib.request.urlopen(req,timeout=25) as f:return f.read()
def collect():
 results=[]
 for sid,url in PKU_PAGES.items():
  parser=AnchorParser();parser.feed(get(url).decode('utf-8',errors='replace'))
  seen=set()
  for href in parser.urls:
   full=urljoin(url,href)
   # Exclude any link that is not an actual official PKU PDF URL
   if urlparse(full).netloc!='math.pku.edu.cn' or full in seen:continue
   seen.add(full)
   results.append({'source_id':sid,'school':'PKU','kind':'assignment_pdf','url':full,
    'course_page':url,'license':'unknown','transcription':'not_started'})
 raw=json.loads(get('https://api.github.com/repos/'+THU_REPO+'/git/trees/main?recursive=1'))
 if raw.get('truncated'):raise ValueError('GitHub response truncated; refuse incomplete inventory')
 for item in raw['tree']:
  path=item['path']
  if item['type']!='blob' or not path.lower().endswith(('.pdf','.doc','.docx','.md')):continue
  category='exam_pdf' if ('往年考题' in path and path.lower().endswith('.pdf')) else ('homework' if '作业' in path else 'course_material')
  results.append({'source_id':'THU-MATH-SOURCE','school':'THU','kind':category,
   'url':'https://github.com/'+THU_REPO+'/blob/main/'+quote(path,safe='/'),
   'repository_path':path,'github_sha':item['sha'],'byte_size':item.get('size'),
   'license':'individual_rights_unknown','transcription':'not_started'})
 # Additional PKU finals and THU homework are independent *source references* only.
 # Narrow the tree traversal to course folders; avoid scanning an entire giant repo.
 extra=[('PKU','zhuozhiyongde/Advanced-Mathematics-B-2022-PKU','main',None),
        ('THU','PKUanonym/REKCARC-TSC-UHT','master','大一上/微积分A(1)'),
        ('THU','PKUanonym/REKCARC-TSC-UHT','master','大一下/微积分A(2)')]
 for school,repo,branch,subpath in extra:
  try:
   if subpath:
    meta=json.loads(get('https://api.github.com/repos/'+repo+'/contents/'+quote(subpath,safe='/')+'?ref='+branch))
    # Contents API returns a list; inspect the corresponding directory SHA with a separate tree fetch.
    if not isinstance(meta,list):continue
    # For large repositories prefer the narrowly scoped contents response, then fetch each first-level folder.
    candidates=[{'path':subpath+'/'+x['name'],'type':'blob' if x['type']=='file' else 'tree',
                 'sha':x['sha'],'size':x.get('size')} for x in meta]
    for x in list(candidates):
     if x['type']!='tree':continue
     sub=json.loads(get('https://api.github.com/repos/'+repo+'/git/trees/'+x['sha']+'?recursive=1'))
     if sub.get('truncated'):continue
     for y in sub.get('tree',[]):
      if y['type']=='blob':candidates.append({**y,'path':x['path']+'/'+y['path']})
   else:
    payload=json.loads(get('https://api.github.com/repos/'+repo+'/git/trees/'+branch+'?recursive=1'))
    if payload.get('truncated'):continue
    candidates=payload['tree']
   for x in candidates:
    path=x.get('path','')
    if x.get('type')!='blob' or not path.lower().endswith(('.pdf','.md','.tex','.docx')):continue
    kind=('homework' if any(t in path.lower() for t in ('/hw/','作业','homework')) else
          'exam' if any(t in path.lower() for t in ('/exam/','期末','期中')) else 'other_course_file')
    if kind=='other_course_file':continue
    results.append({'source_id':repo,'school':school,'kind':kind,
      'url':'https://github.com/'+repo+'/blob/'+branch+'/'+quote(path,safe='/'),
      'repository_path':path,'github_sha':x.get('sha'),'byte_size':x.get('size'),
      'license':'third_party_rights_unreviewed','transcription':'not_started'})
  except Exception as e:
   print(f'Warning: source scan failed for {repo}/{subpath}: {e}',file=sys.stderr)
 # PKU 2020 official MA20 homework index. Keep one parent record with 12
 # linked homework/solution pairs; no PDF mirroring or exercise transcription.
 MA20_HOMEWORK='https://faculty.bicmr.pku.edu.cn/~zhennan/teaching/MA20/hw.html'
 try:
  parser=AnchorParser()
  parser.feed(get(MA20_HOMEWORK).decode('utf-8',errors='replace'))
  pairs={}
  for href in parser.urls:
   full=urljoin(MA20_HOMEWORK,href)
   parsed=urlparse(full)
   if parsed.hostname not in ('bicmr.pku.edu.cn','faculty.bicmr.pku.edu.cn'):
    continue
   if '/~zhennan/teaching/MA20/' not in parsed.path:
    continue
   m=re.search(r'/(Solution_HW|HW)(\\d+)\\.pdf
 ap=argparse.ArgumentParser();ap.add_argument('--offline-validate',action='store_true');args=ap.parse_args()
 if args.offline_validate:
  assert DEST.is_file();data=json.loads(DEST.read_text(encoding='utf8'));assert len(data['items'])>10
  print('Offline catalog:',len(data['items']));return
 try:items=collect()
 except Exception as e:
  print(f'Failed to refresh; preserving older catalog: {type(e).__name__}: {e}',file=sys.stderr);raise SystemExit(2)
 # Merge remote scan with separately verified human-curated records, without deleting them.
 # URL is the identity: a remote inventory cannot erase a curated record.
 previous=[]
 if DEST.exists():
  try:
   doc_prev=json.loads(DEST.read_text(encoding='utf8'))
   previous=doc_prev.get('items',[])
  except (ValueError,OSError) as e:
   raise RuntimeError('Refusing to overwrite malformed curated source index') from e
 by_url={}
 for x in previous:
  if isinstance(x,dict) and isinstance(x.get('url'),str):
   by_url[x['url']]=x
 for x in items:
  if isinstance(x,dict) and isinstance(x.get('url'),str):
   # Retain human verification/status fields when a scanned URL already exists.
   by_url[x['url']]={**by_url.get(x['url'],{}),**x,
     **{k:v for k,v in by_url.get(x['url'],{}).items()
        if k in ('status','rights','github_blob_sha','solutions','transcription_notes')}}
 items=list(by_url.values())
 doc={'updated_utc':datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),
      'semantics':'mixed verified source references and discovered links; neither counts as a transcribed exercise', 'items':items}
 DEST.write_text(json.dumps(doc,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
 print('Indexed',len(items),'files; no PDFs republished or marked as TeX')
if __name__=='__main__':main(),parsed.path,re.I)
   if m is None:
    continue
   number=int(m.group(2))
   if not 1<=number<=12:
    continue
   slot=pairs.setdefault(number,{})
   slot['solution_url' if m.group(1).lower().startswith('solution') else 'assignment_url']=full
  if len(pairs)==12 and all('assignment_url' in p and 'solution_url' in p for p in pairs.values()):
   homeworks=[{'number':i,**pairs[i],
              'link_status':'listed_on_official_homework_index',
              'pdf_access_status':'not_verified_by_reader',
              'transcription':'not_started'} for i in range(1,13)]
   results.append({'source_id':'PKU-ADV-MATH-A-2020-FALL',
     'url':'https://faculty.bicmr.pku.edu.cn/~zhennan/teaching/MA20/index.html',
     'school':'PKU','year':2020,'course':'高等数学 A（1）',
     'official_homework_url':MA20_HOMEWORK,
     'verified_homework_link_count':12,'verified_solution_link_count':12,
     'homeworks':homeworks,
     'last_auto_index_scan_utc':datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')})
  else:
   print(f'Warning: MA20 returned only {len(pairs)} homework numbers; keeping manually curated index',file=sys.stderr)
 except Exception as e:
  print(f'Warning: MA20 homework scan unavailable; preserving prior records: {e}',file=sys.stderr)
 return results

def main():
 ap=argparse.ArgumentParser();ap.add_argument('--offline-validate',action='store_true');args=ap.parse_args()
 if args.offline_validate:
  assert DEST.is_file();data=json.loads(DEST.read_text(encoding='utf8'));assert len(data['items'])>10
  print('Offline catalog:',len(data['items']));return
 try:items=collect()
 except Exception as e:
  print(f'Failed to refresh; preserving older catalog: {type(e).__name__}: {e}',file=sys.stderr);raise SystemExit(2)
 # Merge remote scan with separately verified human-curated records, without deleting them.
 # URL is the identity: a remote inventory cannot erase a curated record.
 previous=[]
 if DEST.exists():
  try:
   doc_prev=json.loads(DEST.read_text(encoding='utf8'))
   previous=doc_prev.get('items',[])
  except (ValueError,OSError) as e:
   raise RuntimeError('Refusing to overwrite malformed curated source index') from e
 by_url={}
 for x in previous:
  if isinstance(x,dict) and isinstance(x.get('url'),str):
   by_url[x['url']]=x
 for x in items:
  if isinstance(x,dict) and isinstance(x.get('url'),str):
   # Retain human verification/status fields when a scanned URL already exists.
   by_url[x['url']]={**by_url.get(x['url'],{}),**x,
     **{k:v for k,v in by_url.get(x['url'],{}).items()
        if k in ('status','rights','github_blob_sha','solutions','transcription_notes')}}
 items=list(by_url.values())
 doc={'updated_utc':datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),
      'semantics':'mixed verified source references and discovered links; neither counts as a transcribed exercise', 'items':items}
 DEST.write_text(json.dumps(doc,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
 print('Indexed',len(items),'files; no PDFs republished or marked as TeX')
if __name__=='__main__':main()