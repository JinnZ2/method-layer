#!/usr/bin/env python3
"""Read-only metadata audit; standard library and local Git only."""
import hashlib,json,os,pathlib,re,subprocess,sys
from datetime import datetime,timezone
ROOT=pathlib.Path('/home/ubuntu/method-layer-resilience-02');SCR=ROOT/'phase2-scratch';REPO=ROOT/'repository'
SHA='dbb7fbf4e576b0556e215f27c0a57ca7a714f050';START='79e775c7d171fa5bf74a34ca64b1299109537074';PARENT='d7009efa285d16213b697de2a996ce2ed1de05ad'
def now():return datetime.now(timezone.utc).isoformat()
def hashp(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def dump(p,v):p.parent.mkdir(exist_ok=True,parents=True);p.write_text(json.dumps(v,indent=2,sort_keys=True)+'\n')
commands=[]
def git(*args):
 cmd=['git','-C',str(REPO),*args];t=now();p=subprocess.run(cmd,capture_output=True,env=dict(os.environ,GIT_OPTIONAL_LOCKS='0',GIT_ALLOW_PROTOCOL='file'),timeout=60)
 commands.append({'command':cmd,'started_at':t,'finished_at':now(),'exit':p.returncode,'stdout':p.stdout.decode(errors='replace'),'stderr':p.stderr.decode(errors='replace')})
 if p.returncode:raise RuntimeError((cmd,p.stderr))
 return p.stdout
facts={'frozen_sha':SHA,'starting_sha':START,'head':git('rev-parse','HEAD').decode().strip(),'parents':git('rev-list','--parents','-n','1',SHA).decode().strip(),'shallow':git('rev-parse','--is-shallow-repository').decode().strip(),'stored_reachable_all_ref_count':int(git('rev-list','--all','--count')),'target_ancestor_count':int(git('rev-list','--count',SHA)),'status_before':git('status','--porcelain=v1','--untracked-files=all').decode(),'comparisons':{}}
for tip in [PARENT,SHA]:
 status=git('diff','--name-status',START,tip).decode().splitlines();stats=git('diff','--numstat',START,tip).decode().splitlines();commits=git('rev-list','--reverse',START+'..'+tip).decode().splitlines()
 facts['comparisons'][tip]={'commits':commits,'commit_count':len(commits),'file_statuses':status,'counts':{k:sum(x.startswith(k+'\t') for x in status) for k in ['A','M','D']},'numstat':stats,'modified_numstat':[x for x in stats if x.split('\t')[-1] in [z.split('\t')[1] for z in status if z.startswith('M\t')]]}
# Real preservation reference bytes, not the reviewer checker.
rev=REPO/'experimental/instrument-dispatch/review/reviewer-perplexity/resilience-01';manifest=rev/'PRESERVATION_79e775c.sha256'
entries=[x.split('  ',1) for x in manifest.read_text().splitlines() if x];declared=['experimental/instrument-dispatch/'+x for x in ['review','anchors','contracts']]
starting_paths=git('ls-tree','-r','--name-only',START).decode().splitlines();scope=sorted(x for x in starting_paths if any(x.startswith(p+'/') for p in declared));listed=sorted(p for h,p in entries)
rows=[]
for h,path in entries:
 b=git('show',START+':'+path);current=(REPO/path).read_bytes();r={'path':path,'registered_sha256':h,'starting_sha256':hashlib.sha256(b).hexdigest(),'current_sha256':hashlib.sha256(current).hexdigest(),'starting_size':len(b),'current_size':len(current),'registered_hash_matches_start':hashlib.sha256(b).hexdigest()==h,'exact_bytes':b==current}
 if path.endswith('/REVIEW_ORDER_2.md'):r.update(exact_starting_prefix=current.startswith(b),appended_bytes=len(current)-len(b),append_starts_dated_note=current[len(b):].startswith(b'\nNote 2026-12-01'))
 rows.append(r)
checks=[]
for line in (rev/'SHA256SUMS').read_text().splitlines():
 h,p=line.split('  ',1);f=rev/p;checks.append({'path':str(f.relative_to(REPO)),'declared':h,'observed':hashp(f),'match':h==hashp(f)})
preservation={'declared_scope_source':'RESILIENCE_01.md:123: all starting files under review/, anchors/, contracts/','scope_authority':'Reviewer declaration now inspected; not independent authority for all repository preservation obligations','declared_scope_paths':declared,'registered_count':len(entries),'independent_starting_scope_count':len(scope),'scope_complete':listed==scope,'missing_scope_paths':sorted(set(scope)-set(listed)),'extra_registered_paths':sorted(set(listed)-set(scope)),'rows':rows,'reviewer_SHA256SUMS_check':checks,'reviewer_checker_runtime':'Only targeted unavailable-Git synthetic control executed; full-tree independent byte comparison is separate','limitations':['Scope completeness is relative to the explicit reviewer subtree declaration, not every conceivable preservation obligation','SHA256SUMS can attest package self-consistency, not author-independent authenticity']}
# Hash originals and collect timestamped execution evidence. Do not use mtimes as chronology proof.
areas=[]
for a in sorted((ROOT/'phase1').glob('MANUS-*')):
 f=json.loads((a/'EXPECTATIONS_FREEZE.json').read_text());orig=a/'EXPECTATIONS_ORIGINAL.json';h=hashp(orig);fh=f.get('sha256',f.get('original_sha256'))
 ft=next((f[k] for k in ['frozen_at_utc','frozen_at','timestamp_utc','created_at'] if k in f),None)
 candidates=[]
 for p in (a/'raw').rglob('*.json'):
  if p.stat().st_size>1000000 or 'trace' in p.name:continue
  try:d=json.loads(p.read_text())
  except (ValueError,OSError):continue
  def collect(v,jp='$',runtime_parent=False):
   if isinstance(v,dict):
    runtime=('command' in v or 'argv' in v or 'case_id' in v or 'id' in v or 'execution' in jp) and v.get('runtime_probe') is not False
    for k in ['started_at','started_at_utc','start_utc','started_utc','start_time','start_at']:
     ts=v.get(k)
     if runtime and isinstance(ts,str) and re.match(r'2026-12-01T',ts):
      cmd=str(v.get('command',v.get('argv','')))
      # Git-only metadata/setup is not subject execution. Include Python/API case observations.
      if not (cmd and ('git' in cmd and 'python' not in cmd)):
       candidates.append({'timestamp':ts,'path':str(p),'json_location':jp+'.'+k,'command':v.get('command',v.get('argv')),'scope':'Timestamped Python/case record; setup-only Python records may be included, so no global absence of earlier execution is asserted'})
    for k,vv in v.items():
     if isinstance(vv,(dict,list)):collect(vv,jp+'.'+k,runtime)
   elif isinstance(v,list):
    for i,vv in enumerate(v):collect(vv,jp+'['+str(i)+']',runtime_parent)
  collect(d)
 candidates.sort(key=lambda x:x['timestamp']);earliest=candidates[0] if candidates else None
 ordering='SUPPORTED_FOR_RETAINED_TIMESTAMPED_RECORDS' if earliest and earliest['timestamp']>ft else 'DECLARED_ONLY_ORDERING_NOT_INDEPENDENTLY_ESTABLISHED'
 checksum_checks=[];errors=[]
 for line in (a/'SHA256SUMS').read_text().splitlines():
  try:hh,pp=line.split('  ',1)
  except ValueError:errors.append({'line':line,'error':'UNPARSEABLE'});continue
  p=pathlib.Path(pp);p=p if p.is_absolute() else a/p
  try:match=hashp(p)==hh
  except OSError as e:match=None;errors.append({'path':str(p),'error':str(e)})
  if match is False:errors.append({'path':str(p),'error':'HASH_MISMATCH'})
  checksum_checks.append({'path':str(p),'match':match})
 supplements=[]
 for p in a.glob('*FREEZE*.json'):
  if p.name=='EXPECTATIONS_FREEZE.json':continue
  d=json.loads(p.read_text());supplements.append({'path':str(p),'record':d,'note':'Separate supplementary/correction freeze retained; not substituted for original'})
 areas.append({'area':a.name,'original_path':str(orig),'frozen_original_sha256':fh,'observed_original_sha256':h,'hash_matches':h==fh,'freeze_timestamp':ft,'freeze_record':str(a/'EXPECTATIONS_FREEZE.json'),'earliest_retained_timestamped_candidate':earliest,'candidate_count':len(candidates),'ordering_disposition':ordering,'ordering_limit':'Same-machine, self-authored timestamps and probe checks are procedural evidence, not external trusted timestamping; unrecorded earlier execution cannot be ruled out. Absence of timestamps is NOT_TESTED, not inferred from file mtimes.','checksum_entry_count':len(checksum_checks),'checksum_errors':errors,'supplementary_freezes':supplements})
access=SCR/'PHASE2_ACCESS.jsonl'
with access.open('a') as out:
 for path,t,event in [('reviewer-perplexity/resilience-01/RESILIENCE_01.md','2026-12-01T14:43:37+00:00','FIRST_AUTHORIZED_REPORT_READ'),('experimental/anchor-provenance/fixtures/ar_expected.json','2026-12-01T14:43:37+00:00','FIRST_AUTHORIZED_ORIGINAL_FIXTURE_READ'),('experimental/anchor-provenance/fixtures/ar_expected_corrections.json','2026-12-01T14:43:37+00:00','FIRST_AUTHORIZED_CORRECTION_FIXTURE_READ'),('reviewer-perplexity/resilience-01/raw/*','2026-12-01T14:43:58+00:00','AUTHORIZED_LOG_READ'),('reviewer-grok/5fca36d/OUTPUT_VERBATIM.txt and PROVENANCE.md','2026-12-01T14:43:58+00:00','CAUSATION_ONLY_TEXT_READ')]:
  out.write(json.dumps({'recorded_at':now(),'access_tool_result_timestamp':t,'path':path,'event':event,'timestamp_precision_note':'Tool-result timestamp records completed read, not precise filesystem open time'})+'\n')
 for p in [rev/'RESILIENCE_01.md',manifest,rev/'SHA256SUMS',REPO/'experimental/anchor-provenance/fixtures/ar_expected.json',REPO/'experimental/anchor-provenance/fixtures/ar_expected_corrections.json']:
  out.write(json.dumps({'recorded_at':now(),'event':'PHASE2_SOURCE_HASH_CAPTURE','path':str(p),'sha256':hashp(p)})+'\n')
dump(SCR/'raw/GIT_FACTS.json',facts);dump(SCR/'raw/git_metadata_commands.json',commands);dump(SCR/'raw/PRESERVATION_RECONCILIATION.json',preservation);dump(SCR/'raw/FREEZE_VERIFICATION.json',{'areas':areas,'no_failures_in_parent_fanout':True,'failure_policy':'Failed or unavailable tests remain INVALID/NOT_TESTED as originally classified; not converted by package completion','checked_at':now()})
print(json.dumps({'original_hashes_match':all(a['hash_matches'] for a in areas),'checksum_errors':[(a['area'],a['checksum_errors']) for a in areas if a['checksum_errors']],'freeze_ordering':[(a['area'],a['ordering_disposition']) for a in areas],'scope_complete':preservation['scope_complete'],'registered_count':len(entries),'exact_byte_count':sum(x['exact_bytes'] for x in rows),'git_counts':{tip:v['counts'] for tip,v in facts['comparisons'].items()}}))
