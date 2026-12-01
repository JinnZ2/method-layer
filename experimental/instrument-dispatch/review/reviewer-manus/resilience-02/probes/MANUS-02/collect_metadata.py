#!/usr/bin/env python3
import datetime
import hashlib
import json
import os
import pathlib
import platform
import subprocess
import sys
sys.dont_write_bytecode=True
root=pathlib.Path(__file__).resolve().parents[1]
repo='/home/ubuntu/method-layer-resilience-02/repository'
frozen='dbb7fbf4e576b0556e215f27c0a57ca7a714f050';start='79e775c7d171fa5bf74a34ca64b1299109537074';prior='d7009efa285d16213b697de2a996ce2ed1de05ad'
env=dict(os.environ,GIT_OPTIONAL_LOCKS='0',PYTHONDONTWRITEBYTECODE='1')
args=[['rev-parse','HEAD'],['show','-s','--format=%H %P',frozen],['rev-list','--all','--count'],['rev-list','--count',frozen],['rev-parse','--is-shallow-repository'],['rev-list','--count',start+'..'+frozen],['diff','--name-status',start,frozen],['rev-list','--count',start+'..'+prior],['diff','--name-status',start,prior],['diff','--numstat',start,frozen,'--','experimental/instrument-dispatch/review/REVIEW_ORDER_2.md']]
records=[]
for a in args:
    cmd=['git','-C',repo,*a];p=subprocess.run(cmd,env=env,capture_output=True,text=True,timeout=30)
    records.append({'command':cmd,'cwd':str(root),'stdout':p.stdout,'stderr':p.stderr,'exit_code':p.returncode,'environment_overrides':{'GIT_OPTIONAL_LOCKS':'0','PYTHONDONTWRITEBYTECODE':'1'}})
source=pathlib.Path('/home/ubuntu/method-layer-resilience-02/phase1-source/experimental/anchor-provenance/provenance.py')
cmd=['git','-C',repo,'show',frozen+':experimental/anchor-provenance/provenance.py'];p=subprocess.run(cmd,env=env,capture_output=True,timeout=30)
# Assigned implementation bytes only: hash output instead of redisplaying.
records.append({'command':cmd,'cwd':str(root),'stdout_sha256':hashlib.sha256(p.stdout).hexdigest(),'stdout_byte_count':len(p.stdout),'stderr':p.stderr.decode(),'exit_code':p.returncode,'source_view_sha256':hashlib.sha256(source.read_bytes()).hexdigest(),'byte_equal':p.stdout==source.read_bytes()})
obj={'id':'MANUS-02','recorded_at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'commands':records,'python':sys.version,'python_executable':sys.executable,'os':platform.platform(),'limits':'metadata command wall30s','reviewer_bytes':'not read; diff is names/count metadata only'}
(root/'raw/final_metadata.json').write_text(json.dumps(obj,indent=2)+'\n')
print('Preserved %d metadata commands, all exit codes: %s'%(len(records),[r['exit_code'] for r in records]))
