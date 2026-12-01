#!/usr/bin/env python3
"""Additional replications of frozen C14/C39 expectations; never modifies originals."""
import datetime
import hashlib
import json
import os
from pathlib import Path
import shutil
import sys
sys.dont_write_bytecode=True
from run_cases import OUT,SOURCE,ENTRY,native,dump,digest
latest=json.loads((OUT/'raw/latest_campaign.json').read_text())
results=json.loads(Path(latest['results_path']).read_text())
checker=latest['checker_copy']
supplement={'id':'MANUS-03','created_at':datetime.datetime.now(datetime.timezone.utc).isoformat(),'original_cases':['C14','C39'],'reason':'Strengthen C14 native traversal/open distinction and C39 projection with real declared machine minimum set; no expectation correction.','independent_expected':{'C14-open':'Existing retained artifact under denied parent raises PermissionError on native open for UID1000; missing and inaccessible must not be conflated.','C39-projection':'Every actual ai_entry named path exists, listed source checksums mathematically match, so external checker exits0; documented checkout-local checker invocation exits2 because minimum list does not include it. The fabricated empty samples directory establishes directory presence only.'},'condition':'Samples bytes are Phase1-withheld; create an empty directory as an explicit synthetic projection, never copy or read recorded outputs.'}
p=OUT/'EXPECTATIONS_SUPPLEMENT_ORIGINAL.json'
with p.open('x') as f: json.dump(supplement,f,indent=2); f.write('\n')
with (OUT/'EXPECTATIONS_SUPPLEMENT_FREEZE.json').open('x') as f: json.dump({'timestamp_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'sha256':digest(p.read_bytes()),'file':str(p)},f,indent=2); f.write('\n')
env=dict(os.environ,PYTHONDONTWRITEBYTECODE='1',PYTHONPATH=str(OUT/'probes'),MANUS_TRACE_TARGET=checker,GIT_CEILING_DIRECTORIES=str(OUT/'fixtures'))
old=next(r for r in results if r['case_id']=='C14'); target=str(Path(old['fixture_root'])/'evidence/historical/files/payload.anchor')
env14=dict(env,MANUS_TRACE_OUTPUT=str(OUT/'raw/C14.followup.trace.json'))
rec14,out14,err14=native([sys.executable,'-c','import os,sys; print("uid",os.getuid()); open(sys.argv[1],"rb").read()',target],OUT,env14,'C14.followup')
assert 'PermissionError' in err14 and rec14['exit_code']==1
root=OUT/'fixtures'/('C39-real-minimum-projection-'+datetime.datetime.now(datetime.timezone.utc).strftime('%Y%m%dT%H%M%S%f'))
root.mkdir()
j=json.loads((SOURCE/ENTRY).read_text())
projection=[]
for p in j['minimum_acquisition_set']:
 if p.startswith('Simulators'):
  projection.append({'path':p,'acquisition':'OPTIONAL_EXTERNAL_NOT_ACQUIRED'}); continue
 f=SOURCE/p
 if p.endswith('/'):
  (root/p).mkdir(parents=True,exist_ok=True); projection.append({'path':p,'acquisition':'SYNTHETIC_EMPTY_DIRECTORY_NO_RECORDED_BYTES_READ'}); continue
 assert f.is_file(),p
 dest=root/p; dest.parent.mkdir(parents=True,exist_ok=True); dest.write_bytes(f.read_bytes()); projection.append({'path':p,'acquisition':'PERMITTED_SOURCE_BYTES','sha256':digest(dest.read_bytes())})
assert not (root/'experimental/anchor-provenance/check_entry.py').exists()
dump(root/'PROJECTION_CONTEXT.json',{'synthetic_projection':True,'no_samples_bytes_read':True,'files':projection})
env39=dict(env,MANUS_TRACE_OUTPUT=str(OUT/'raw/C39.projection.trace.json'))
rec39,out39,err39=native([sys.executable,checker,str(root)],root,env39,'C39.projection')
launch,launchout,launcherr=native([sys.executable,str(root/'experimental/anchor-provenance/check_entry.py'),str(root)],root,env,'C39.projection.launch')
assert rec39['exit_code']==0 and launch['exit_code']==2
# A direct, non-traced native control checks startup instrumentation correspondence.
control=next(r for r in results if r['case_id']=='C01')
plain=dict(os.environ,PYTHONDONTWRITEBYTECODE='1'); plain.pop('PYTHONPATH',None)
plainrec,plainout,plainerr=native([sys.executable,checker,control['fixture_root']],Path(control['fixture_root']),plain,'C01.uninstrumented')
original=(OUT/control['native']['stdout']).read_text()
assert plainrec['exit_code']==0 and plainout==original and not plainerr
follow={'created_at':datetime.datetime.now(datetime.timezone.utc).isoformat(),'C14_native_open':rec14,'C39_actual_minimum_projection':{'root':str(root),'external_navigation':rec39,'documented_local_launch':launch,'projection':projection},'C01_uninstrumented_control':plainrec,'instrumented_control_stdout_equal':True}
dump(OUT/'raw/followup_results.json',follow)
print(json.dumps({'C14_native_open_exit':rec14['exit_code'],'C39_projection_navigation_exit':rec39['exit_code'],'C39_documented_launch_exit':launch['exit_code'],'C01_direct_control_exit':plainrec['exit_code'],'control_stdout_equal':True},indent=2))
