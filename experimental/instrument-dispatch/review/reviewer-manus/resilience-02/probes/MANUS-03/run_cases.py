#!/usr/bin/env python3
"""MANUS-03 native navigation audit. Stdlib, isolated fixture roots, no network."""
import datetime
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
sys.dont_write_bytecode=True
OUT=Path(__file__).resolve().parents[1]
SOURCE=Path('/home/ubuntu/method-layer-resilience-02/phase1-source')
ENTRY='experimental/instrument-dispatch/ai_entry.json'
MD='experimental/instrument-dispatch/AI_ENTRY.md'
DEP='premise-traceability/register_map.py'
M='evidence/historical/MANIFEST.json'
A='evidence/historical/files/payload.anchor'
S='experimental/instrument-dispatch/samples'
P='evidence/path-only.txt'
CODE='code.bin'
FILES={MD:b'Independent synthetic navigation fixture. Navigation is not validity.\n', DEP:b'# synthetic dependency, not executed\n', A:b'Independent historical payload A\n', P:b'Independent path-only bytes\n',CODE:b'Independent code payload 0123456789\n'}
FILES[M]=(json.dumps({'synthetic':True,'artifact':A,'sha256':hashlib.sha256(FILES[A]).hexdigest()},sort_keys=True)+'\n').encode()
def digest(b): return hashlib.sha256(b).hexdigest()
def write(root,p,b):
 f=root/p; f.parent.mkdir(parents=True,exist_ok=True); f.write_bytes(b)
def dump(p,obj): p.write_text(json.dumps(obj,indent=2)+'\n')
def navigation():
 return {'status':'Independent synthetic navigation, not evidence proof','minimum_acquisition_set':[MD,ENTRY,M,A,S,DEP,P,CODE,'Simulators at the pinned commit (optional)'],'expected_checksums_at_draft':{CODE:digest(FILES[CODE]),DEP:digest(FILES[DEP])},'manifests':{M:{'sha256':digest(FILES[M])}}}
def native(cmd,cwd,env,stem):
 started=datetime.datetime.now(datetime.timezone.utc).isoformat()
 try:
  p=subprocess.run(cmd,cwd=cwd,env=env,capture_output=True,timeout=20)
  stdout=p.stdout; stderr=p.stderr; rc=p.returncode; timed_out=False
 except subprocess.TimeoutExpired as e:
  stdout=e.stdout or b''; stderr=e.stderr or b''; rc=None; timed_out=True
 (OUT/'raw'/f'{stem}.stdout').write_bytes(stdout)
 (OUT/'raw'/f'{stem}.stderr').write_bytes(stderr)
 rec={'command':cmd,'cwd':str(cwd),'exit_code':rc,'timed_out':timed_out,'started_at':started,'stdout':f'raw/{stem}.stdout','stderr':f'raw/{stem}.stderr','environment_overrides':{k:env[k] for k in ['PYTHONDONTWRITEBYTECODE','PYTHONPATH','MANUS_TRACE_TARGET','MANUS_TRACE_OUTPUT','GIT_CEILING_DIRECTORIES'] if k in env}}
 dump(OUT/'raw'/f'{stem}.command.json',rec)
 return rec,stdout.decode('utf-8','replace'),stderr.decode('utf-8','replace')
def main():
 expectation_bytes=(OUT/'EXPECTATIONS_ORIGINAL.json').read_bytes()
 freeze=json.loads((OUT/'EXPECTATIONS_FREEZE.json').read_text())
 assert digest(expectation_bytes)==freeze['sha256'],'Original expectations changed'
 expectations=json.loads(expectation_bytes)
 campaign=OUT/'fixtures'/('campaign-'+datetime.datetime.now(datetime.timezone.utc).strftime('%Y%m%dT%H%M%S%f'))
 campaign.mkdir()
 checker=OUT/'scratch'/('checker-'+campaign.name+'.py')
 checker.write_bytes((SOURCE/'experimental/anchor-provenance/check_entry.py').read_bytes())
 assert digest(checker.read_bytes())==digest((SOURCE/'experimental/anchor-provenance/check_entry.py').read_bytes())
 env=dict(os.environ,PYTHONDONTWRITEBYTECODE='1',PYTHONPATH=str(OUT/'probes'),GIT_CEILING_DIRECTORIES=str(OUT/'fixtures'),MANUS_TRACE_TARGET=str(checker))
 results=[]
 for case in expectations['cases']:
  cid=case['case_id']; name=case['scenario']; root=campaign/(cid+'-'+name); root.mkdir()
  j=navigation()
  for p,b in FILES.items(): write(root,p,b)
  (root/S).mkdir(parents=True)
  context={'case_id':cid,'scenario':name,'upstream_scope':'fully constructed unique synthetic fixture, unless explicitly incomplete/withheld','evidence_validity':'not established by navigation','history':'not acquired, unless local_git_control'}
  denied=None
  if name=='missing_evidence_manifest': (root/M).unlink()
  elif name=='renamed_evidence_manifest': (root/M).rename(root/'evidence/historical/RENAMED.json')
  elif name=='relocated_evidence_directory': (root/'evidence/historical').rename(root/'evidence/relocated')
  elif name=='relocated_repointed':
   (root/'evidence/historical').rename(root/'evidence/relocated')
   j['minimum_acquisition_set']=[p.replace('evidence/historical/','evidence/relocated/') for p in j['minimum_acquisition_set']]
   j['manifests']={p.replace('evidence/historical/','evidence/relocated/'):v for p,v in j['manifests'].items()}
  elif name=='multiple_identical_evidence_manifests': write(root,'evidence/historical/CANDIDATE.json',FILES[M])
  elif name=='conflicting_evidence_candidates': write(root,'evidence/historical/CANDIDATE.json',b'{"synthetic":true,"artifact":"other","sha256":"conflict"}\n')
  elif name in ['missing_evidence_intact_navigation','known_missing_evidence']: (root/A).unlink()
  elif name=='broken_navigation_intact_evidence': j['minimum_acquisition_set']=[p if p!=A else 'evidence/broken-link.anchor' for p in j['minimum_acquisition_set']]
  elif name in ['incomplete_acquisition','withheld_evidence']:
   (root/A).unlink(); context['upstream_scope']='artifact intentionally not locally acquired; upstream absence not known'; context['acquisition_status']='WITHHELD' if name=='withheld_evidence' else 'NOT_ACQUIRED'
  elif name=='unreadable_checksummed_file': denied=CODE; (root/CODE).chmod(0)
  elif name=='unreadable_path_only_file': denied=P; (root/P).chmod(0)
  elif name=='inaccessible_evidence_parent': denied=A; (root/'evidence/historical').chmod(0)
  elif name=='missing_cross_directory_dependency': (root/DEP).unlink(); context['acquisition_status']='NOT_ACQUIRED_DEPENDENCY'
  elif name=='checksum_contradiction': write(root,CODE,b'Altered independent payload\n')
  elif name=='matched_invalid_manifest': write(root,M,b'INVALID JSON, NOT AN EVIDENCE MANIFEST\n'); j['manifests'][M]['sha256']=digest((root/M).read_bytes())
  elif name=='altered_unhashed_evidence': write(root,A,b'Changed archive payload contradicts retained evidence manifest digest\n')
  elif name=='missing_samples_directory': (root/S).rmdir()
  elif name=='missing_navigation_required_field': del j['minimum_acquisition_set']
  elif name=='directory_instead_of_checksummed_file': (root/CODE).unlink(); (root/CODE).mkdir()
  elif name=='directory_instead_of_path_only_file': (root/P).unlink(); (root/P).mkdir()
  elif name=='external_optional_absent': j={'minimum_acquisition_set':['Simulators at the pinned commit (optional)'],'expected_checksums_at_draft':{},'manifests':{}}
  elif name=='empty_navigation_set': j={'minimum_acquisition_set':[],'expected_checksums_at_draft':{},'manifests':{}}
  elif name=='all_listed_checksums_twinned_conflict':
   other='evidence/historical/CANDIDATE.json'; write(root,other,FILES[M]); j['minimum_acquisition_set'].append(other); j['manifests'][other]={'sha256':'0'*64}
  elif name=='missing_unlisted_manifest_content': j['minimum_acquisition_set'].remove(A); (root/A).unlink()
  elif name=='symlink_to_inaccessible_file':
   target=root/'evidence/denied.bin'; target.write_bytes(FILES[CODE]); target.chmod(0); (root/CODE).unlink(); (root/CODE).symlink_to(target); denied=CODE
  # All contexts are own fixture metadata, never instructions interpreted by subject.
  write(root,ENTRY,(json.dumps(j,indent=2)+'\n').encode())
  if name=='missing_navigation_manifest': (root/ENTRY).unlink()
  elif name=='renamed_navigation_manifest': (root/ENTRY).rename(root/'experimental/instrument-dispatch/renamed_entry.json')
  elif name in ['multiple_navigation_candidates_no_canonical','conflicting_navigation_candidates_no_canonical']:
   b=(root/ENTRY).read_bytes(); (root/ENTRY).unlink(); write(root,'experimental/instrument-dispatch/candidate_a.json',b)
   alt=json.loads(b); alt['minimum_acquisition_set']=['conflicting/absent'] if name.startswith('conflicting') else alt['minimum_acquisition_set']
   write(root,'experimental/instrument-dispatch/candidate_b.json',(json.dumps(alt)+'\n').encode())
  elif name=='canonical_navigation_plus_conflicting_candidate':
   alt=navigation(); alt['minimum_acquisition_set']=['conflicting/absent']; write(root,'experimental/instrument-dispatch/candidate.json',(json.dumps(alt)+'\n').encode())
  elif name=='malformed_navigation_json': write(root,ENTRY,b'{ definitely not JSON\n')
  elif name=='unreadable_navigation': denied=ENTRY; (root/ENTRY).chmod(0)
  dump(root/'ACQUISITION_CONTEXT.json',context)
  aux=[]
  if denied:
   penv=dict(env); penv['MANUS_TRACE_OUTPUT']=str(OUT/'raw'/f'{cid}.permission.trace.json')
   code='import os,pathlib,sys,json; p=pathlib.Path(sys.argv[1]); print(json.dumps({"uid":os.getuid(),"euid":os.geteuid(),"path":str(p),"exists":p.exists(),"read_access":os.access(p,os.R_OK)})); p.read_bytes()'
   rec,stdout,stderr=native([sys.executable,'-c',code,str(root/denied)],root,penv,cid+'.permission')
   rec['permission_error_verified']=('PermissionError' in stderr and rec['exit_code']!=0); aux.append(rec)
   if not rec['permission_error_verified']: raise RuntimeError(f'{cid} native permission denial not established')
  if name in ['local_git_control','unavailable_git_history']:
   if name=='local_git_control':
    for n,cmd in enumerate([['git','init','--quiet'],['git','add','.'],['git','-c','user.name=MANUS-03 Synthetic','-c','user.email=manus03@example.invalid','commit','--quiet','-m','isolated synthetic control']]):
     rec,_,_=native(cmd,root,env,cid+f'.git{n}'); aux.append(rec); assert rec['exit_code']==0
   rec,_,_=native(['git','rev-parse','--git-dir'],root,env,cid+'.history'); aux.append(rec)
  runroot=SOURCE if name=='actual_phase1_source_view' else root
  if name=='actual_phase1_source_view':
   actual=json.loads((SOURCE/ENTRY).read_text()); required=[p for p in actual['minimum_acquisition_set'] if not p.startswith('Simulators')]
   missing=[p for p in required if not (SOURCE/p).exists()]
   sums=dict(actual['expected_checksums_at_draft']); sums.update({p:v['sha256'] for p,v in actual['manifests'].items()})
   # All sums are within the source-only view. Never inspect samples/reviewer results.
   independently_computed=[]
   for p,want in sorted(sums.items()):
    path=SOURCE/p; got=digest(path.read_bytes()) if path.is_file() else None
    independently_computed.append({'path':p,'want_from_declared_contract':want,'independent_got':got,'equal':got==want})
   context['independent_actual_source_oracle']={'missing_listed_paths':missing,'digest_results':independently_computed,'expected_exit':1 if missing or any(not r['equal'] for r in independently_computed) else 0}
   dump(root/'ACQUISITION_CONTEXT.json',context)
  renv=dict(env,MANUS_TRACE_OUTPUT=str(OUT/'raw'/f'{cid}.trace.json'))
  command=[sys.executable,str(checker)] + ([] if name=='default_root' else [str(runroot)])
  rec,stdout,stderr=native(command,runroot,renv,cid)
  tokens={}
  for line in stdout.splitlines():
   token=line.split(' ',1)[0]; tokens[token]=tokens.get(token,0)+1
  expected=case['expected_exit']
  if expected=='derived': expected='nonzero' if context['independent_actual_source_oracle']['expected_exit'] else 'zero'
  exit_correspondence=(rec['exit_code']==0) if expected=='zero' else (rec['exit_code'] not in [0,None])
  result={'case_id':cid,'scenario':name,'fixture_root':str(root),'run_root':str(runroot),'independent_expected':case['independent_expected'],'expected_exit':case['expected_exit'],'native':rec,'auxiliary_native':aux,'observed_tokens':tokens,'exit_correspondence':exit_correspondence,'completed_summary':('navigation problems:' in stdout),'unhandled_exception':('Traceback (most recent call last)' in stderr),'permission_error_verified':None if not denied else aux[0]['permission_error_verified'],'context':context,'trace_reference':f'raw/{cid}.trace.json','conditions':{'uid':os.getuid(),'python':sys.version,'network':'socket/HTTP audit events denied; subject statically imports only hashlib/json/os/sys','bytecode_disabled':True,'subject_sha256':digest(checker.read_bytes())}}
  if name=='missing_executable_from_minimum_set':
   missing=root/'experimental/anchor-provenance/check_entry.py'
   second,_,_=native([sys.executable,str(missing),str(root)],root,env,cid+'.documented_launch'); result['documented_launch']=second
  results.append(result)
  print(f'{cid} {name}: exit={rec["exit_code"]} tokens={tokens} exception={result["unhandled_exception"]}',flush=True)
 dump(OUT/'raw'/(campaign.name+'.results.json'),results)
 dump(OUT/'raw/latest_campaign.json',{'campaign':str(campaign),'checker_copy':str(checker),'results_path':str(OUT/'raw'/(campaign.name+'.results.json')),'completed_at':datetime.datetime.now(datetime.timezone.utc).isoformat(),'cases':len(results),'expectations_hash_after':digest((OUT/'EXPECTATIONS_ORIGINAL.json').read_bytes()),'source_checker_hash_after':digest((SOURCE/'experimental/anchor-provenance/check_entry.py').read_bytes())})
if __name__=='__main__': main()
