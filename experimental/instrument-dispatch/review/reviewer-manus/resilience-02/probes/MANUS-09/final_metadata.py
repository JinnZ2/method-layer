#!/usr/bin/env python3
import datetime
import hashlib
import json
import os
import pathlib
import subprocess
import sys
sys.dont_write_bytecode=True
B=pathlib.Path('/home/ubuntu/method-layer-resilience-02/phase1/MANUS-09');I=B.parents[1];R=B/'raw/final_metadata';R.mkdir(exist_ok=False)
roots={'frozen_input_repository':I/'repository','offline_seed':B/'scratch/seed-full','R1_full':B/'scratch/R1-full','R2_after_recovery':B/'scratch/R2-shallow','R7_full':B/'scratch/R7-offline-full'}
env=dict(os.environ);env.update(PYTHONDONTWRITEBYTECODE='1',GIT_CONFIG_GLOBAL='/dev/null',GIT_CONFIG_SYSTEM='/dev/null',GIT_CONFIG_NOSYSTEM='1')
rows={}
for key,root in roots.items():
 item={}
 for cmd,args in [('head',['rev-parse','HEAD']),('ref_reachable_commits',['rev-list','--all','--count']),('target_reachable_commits',['rev-list','dbb7fbf4e576b0556e215f27c0a57ca7a714f050','--count']),('object_type_inventory',['cat-file','--batch-all-objects','--batch-check=%(objecttype)'])]:
  argv=['/usr/bin/git','-C',str(root)]+args;r=subprocess.run(argv,env=env,capture_output=True,timeout=60)
  p=R/(key+'-'+cmd);p.with_suffix('.stdout').write_bytes(r.stdout);p.with_suffix('.stderr').write_bytes(r.stderr)
  (R/(key+'-'+cmd+'.command.json')).write_text(json.dumps({'argv':argv,'cwd':str(B),'exit_code':r.returncode,'environment_overrides':{k:env[k] for k in ('PYTHONDONTWRITEBYTECODE','GIT_CONFIG_GLOBAL','GIT_CONFIG_SYSTEM','GIT_CONFIG_NOSYSTEM')},'purpose':'Git metadata only, no file/blob/reviewer contents displayed or interpreted'},indent=2)+'\n')
  item[cmd]=r.stdout.decode().strip() if cmd!='object_type_inventory' else {'total_commit_objects':r.stdout.decode().splitlines().count('commit'),'metadata_only':True}
 rows[key]=item
allow=json.loads((B/'fixtures/allowlist.json').read_text());initial=json.loads((B/'raw/acquired_source_hashes.json').read_text())
source=[]
for rel in allow:
 row={'file':rel,'initial_git_sha256':initial[rel]}
 for key,root in [('source_view',I/'phase1-source'),('frozen_repository',I/'repository')]:
  row[key+'_sha256']=hashlib.sha256((root/rel).read_bytes()).hexdigest();row[key+'_matches_initial']=row[key+'_sha256']==initial[rel]
 source.append(row)
rows['safe_source_postflight']=source
rows['forbidden_files_materialized']=[]
for p in (B/'scratch').rglob('*'):
 if p.is_file() and '.git' not in p.relative_to(B/'scratch').parts:
  rel=str(p.relative_to(B/'scratch'))
  if 'reviewer-' in rel or '/samples/' in rel or '/fixtures/ar_expected_corrections.json' in rel:rows['forbidden_files_materialized'].append(rel)
rows['bytecode_files']= [str(p) for p in B.rglob('*.pyc')]
rows['timestamp']=datetime.datetime.now(datetime.timezone.utc).isoformat()
(B/'raw/final_metadata.json').write_text(json.dumps(rows,indent=2)+'\n')
print(json.dumps({k:{'reachable':v['ref_reachable_commits'],'all_commit_objects':v['object_type_inventory']['total_commit_objects']} for k,v in rows.items() if isinstance(v,dict) and 'object_type_inventory' in v},indent=2))
print('Source preserved:',all(x['source_view_matches_initial'] and x['frozen_repository_matches_initial'] for x in source),'Forbidden materialized:',len(rows['forbidden_files_materialized']),'Bytecode:',len(rows['bytecode_files']))
