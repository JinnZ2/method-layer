#!/usr/bin/env python3
import collections,datetime,hashlib,json,pathlib,subprocess,sys
sys.dont_write_bytecode=True
B=pathlib.Path('/home/ubuntu/method-layer-resilience-02/phase1/MANUS-12');SRC=pathlib.Path('/home/ubuntu/method-layer-resilience-02/phase1-source/experimental/anchor-provenance')
# Credential values are neither test inputs nor required for synthetic execution. Preserve
# names and relevant environment, but redact credential values in metadata only. Native
# stdout/stderr/exit and every expectation original remain byte-for-byte untouched.
redactions=[]
protected={'EXPECTATIONS_ORIGINAL.json','EXPECTATIONS_FREEZE.json','EXPECTATIONS_SUPPLEMENTAL.json','EXPECTATIONS_SUPPLEMENTAL_FREEZE.json','EXPECTATIONS_CORRECTIONS.json','EXPECTATIONS_CORRECTIONS_FREEZE.json','EXPECTATIONS_CORRECTIONS_UPDATED_FREEZE.json'}
def scrub(obj,path):
 changed=False
 if isinstance(obj,dict):
  if isinstance(obj.get('environment'),dict):
   for k,v in obj['environment'].items():
    if (k.upper().endswith('_TOKEN') or k.upper().endswith('_API_KEY') or any(s in k.upper() for s in ['SECRET','PASSWORD','CREDENTIAL'])) and v!='[REDACTED_CREDENTIAL_VALUE]':
     obj['environment'][k]='[REDACTED_CREDENTIAL_VALUE]';redactions.append({'file':str(path.relative_to(B)),'environment_name':k});changed=True
   if changed:obj['environment_record_security']='Credential values redacted after execution; synthetic tests did not use them. Relevant runtime variables retained.'
  for v in obj.values():changed=scrub(v,path) or changed
 elif isinstance(obj,list):
  for v in obj:changed=scrub(v,path) or changed
 return changed
for p in B.rglob('*.json'):
 if p.parent==B and p.name in protected:continue
 try:obj=json.loads(p.read_text())
 except (ValueError,UnicodeError):continue # intentionally malformed input fixtures stay malformed
 if scrub(obj,p):p.write_text(json.dumps(obj,indent=2)+'\n')
(B/'raw/environment_redaction_register.json').write_text(json.dumps({'performed_at':datetime.datetime.now(datetime.timezone.utc).isoformat(),'basis':'Metadata-only security transformation; native stdout/stderr/exits and original expectations untouched. Credential values are not synthetic inputs; no network permitted.','redacted_locations':redactions},indent=2)+'\n')

prov=json.loads((B/'PROVENANCE.json').read_text());integrity=[]
for rel,h in prov['source_hashes'].items():
 p=SRC/pathlib.Path(rel).name;now=hashlib.sha256(p.read_bytes()).hexdigest();integrity.append({'file':rel,'initial_sha256':h['sha256'],'postflight_sha256':now,'unchanged':now==h['sha256']})
prov['postflight_source_integrity']=integrity
prov['execution_limits']['corrected_retry_exception']='M12-R04/R05 have bounded wall wait (4s readiness +8s wait) but no explicit CPU/address-space rlimit; ordinary/initial-supplement cases have8sCPU/512MiB.'
prov['environment_security']='Ambient credential values redacted from metadata; names preserved. Synthetic probes do not use credentials or network.'
prov['postflight_at']=datetime.datetime.now(datetime.timezone.utc).isoformat()
# Independent metadata verification for reported earlier-vs-frozen comparison counts.
repo='/home/ubuntu/method-layer-resilience-02/repository';metadata=[]
for target in ['d7009efa285d16213b697de2a996ce2ed1de05ad',prov['frozen_sha']]:
 commands=[['git','-C',repo,'rev-list','--count',prov['starting_sha']+'..'+target],['git','-C',repo,'diff','--name-status',prov['starting_sha'],target]]
 rs=[]
 for cmd in commands:
  r=subprocess.run(cmd,capture_output=True,text=True,timeout=5);rs.append({'command':cmd,'returncode':r.returncode,'stdout':r.stdout,'stderr':r.stderr})
 metadata.append({'target':target,'commits_since_start':int(rs[0]['stdout']),'name_status_counts':dict(collections.Counter(s.split()[0] for s in rs[1]['stdout'].splitlines())),'commands':rs})
(B/'raw/comparison_metadata_commands.json').write_text(json.dumps(metadata,indent=2)+'\n');prov['independently_rechecked_comparisons']=metadata
(B/'PROVENANCE.json').write_text(json.dumps(prov,indent=2)+'\n')

ass=json.loads((B/'ASSESSMENT.json').read_text());cover=json.loads((B/'COVERAGE_REGISTER.json').read_text());findings=json.loads((B/'FINDINGS_REGISTER.json').read_text())
for t in ['anchors','reconstruct']:
 ass['not_tested'].append({'target':t,'category':'missing_required_JSON_fields','outcome':'NOT_TESTED','reason':'No JSON/required-field schema entrypoint exists. Callable missing-variable references and input/predicate failures were tested; missing required JSON fields not applicable.'})
for c in ass['cases']:
 if c['id'] in ['M12-R04','M12-R05']:c['conditions']['limits']='Wall bounded4s readiness+8s wait; CPU/address-space rlimit not set for corrected retries.'
 if c['id']=='M12-S13':
  c['measurement_validity']='CONDITIONAL';c['limitations'].append('Trace seam RuntimeError after first evaluated world, not an actual predicate callback exception after an accepted first world. No predicate-partial preservation claim beyond this timing condition. M12-008 supplies actual callback RuntimeError, M12-086 actual post-first-admissible reconstruction callback failure.')
  c['observed_actual']['failure_injection_seam']='Before second rule predicate execution via source-line tracer; first world evaluated with false premise.'
ass['limitations'].append('Credential values redacted in environment metadata after execution; relevant runtime variables and key names retained, native stdout/stderr/exits untouched.')
(B/'ASSESSMENT.json').write_text(json.dumps(ass,indent=2)+'\n')
for f in cover['files']:
 shared=collections.Counter(fn['source_lines'][0] for fn in f['functions'] if fn['function']=='<lambda>')
 for fn in f['functions']:
  if fn['function']=='<lambda>' and shared[fn['source_lines'][0]]>1 and fn['call_events']:
   fn['status']='TRACE_CALL_FIRST_LINE_AMBIGUOUS';fn['individual_function_invocation']='NOT_ASSESSED; same-line lambda code objects are not distinguished by recorded name/firstline.'
(B/'COVERAGE_REGISTER.json').write_text(json.dumps(cover,indent=2)+'\n')
for f in findings['findings']:
 for r in f['raw_reference']:
  if isinstance(r,dict) and r.get('subprocess') and not pathlib.Path(r['subprocess']).exists():
   p=pathlib.Path(r['stdout']).parent/'stall_started.json';r['subprocess']=str(p) if p.exists() else None;r['note']='External SIGKILL prevents final subprocess-event flush; independent actual-dependency/stall invocation record retained instead.'
(B/'FINDINGS_REGISTER.json').write_text(json.dumps(findings,indent=2)+'\n')
p=B/'REPORT.md';s=p.read_text();s=s.replace('The supervisor bounds normal cases at12s, CPU8s and512MiB; real stall supplements use2s wall bounds.','The supervisor bounds normal and initial-supplement cases at12s, CPU8s and512MiB; real stall supplements use2s wall bounds. Corrected checkpoint retries use bounded4s readiness plus8s wait, without explicit CPU/address-space rlimits. Credential values are redacted from environment metadata; relevant runtime variables and credential-key names remain, and native stdout/stderr/exits are unchanged.')
s=s.replace('A separate frozen second-world fault (`M12-S13`) supplies actual post-first-evaluation evidence.','A separate frozen second-world fault (`M12-S13`) supplies post-first-evaluation evidence at a source-trace seam; it is CONDITIONAL and does not establish an actual predicate exception after an accepted first world. Actual predicate exceptions are supplied by M12-008 and post-first-admissible reconstruction failure by M12-086.')
p.write_text(s)

required=['REPORT.md','PROVENANCE.json','EXPECTATIONS_ORIGINAL.json','EXPECTATIONS_FREEZE.json','EXPECTATIONS_CORRECTIONS.json','FINDINGS_REGISTER.json','COVERAGE_REGISTER.json','ASSESSMENT.json']
checks={'required_exist':all((B/p).is_file() for p in required),'initial_expectations_hash_unchanged':hashlib.sha256((B/'EXPECTATIONS_ORIGINAL.json').read_bytes()).hexdigest()==json.loads((B/'EXPECTATIONS_FREEZE.json').read_text())['sha256'],'supplement_hash_unchanged':hashlib.sha256((B/'EXPECTATIONS_SUPPLEMENTAL.json').read_bytes()).hexdigest()==json.loads((B/'EXPECTATIONS_SUPPLEMENTAL_FREEZE.json').read_text())['sha256'],'updated_corrections_hash_matches':hashlib.sha256((B/'EXPECTATIONS_CORRECTIONS.json').read_bytes()).hexdigest()==json.loads((B/'EXPECTATIONS_CORRECTIONS_UPDATED_FREEZE.json').read_text())['sha256'],'all_eight_source_hashes_unchanged':all(x['unchanged'] for x in integrity),'case_count':len(ass['cases']),'finding_count':len(findings['findings']),'invalid_case_count':sum(c['measurement_validity']=='INVALID' for c in ass['cases']),'missing_case_raw_paths':[(c['id'],key) for c in ass['cases'] for key,v in c['raw'].items() if v and not pathlib.Path(v).exists()],'cache_paths':[str(p) for p in B.rglob('*') if p.name=='__pycache__' or p.suffix=='.pyc'],'source_targets_in_coverage':len(cover['files']),'probes_stdlib_only_static':'Imports in supplied new probe sources inspected: all Python stdlib; no dependency installations.','network_during_synthetic_tests':'None; socket connect denied, Git local file protocol only.','merge_commit_publish':'Not performed','timestamp':datetime.datetime.now(datetime.timezone.utc).isoformat()}
(B/'raw/final_validation.json').write_text(json.dumps(checks,indent=2)+'\n')
print(json.dumps(checks,indent=2))
