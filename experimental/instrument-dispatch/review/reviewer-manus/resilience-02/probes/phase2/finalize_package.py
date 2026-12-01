#!/usr/bin/env python3
"""Final read-only source check and deterministic package integrity validation."""
import ast,collections,hashlib,json,os,pathlib,re,shutil,subprocess,sys
from datetime import datetime,timezone
ROOT=pathlib.Path('/home/ubuntu/method-layer-resilience-02');P=ROOT/'package';S=ROOT/'phase2-scratch';R=ROOT/'repository';SHA='dbb7fbf4e576b0556e215f27c0a57ca7a714f050'
def hp(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def load(p):return json.loads(p.read_text())
def dump(p,x):p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(x,indent=2,sort_keys=True)+'\n')
def now():return datetime.now(timezone.utc).isoformat()
# Preserve all packaging attempts including final successful output.
for p in S.glob('assembly*'):
 if p.is_file():shutil.copyfile(p,P/'raw/phase2'/p.name)
shutil.copyfile(pathlib.Path(__file__),P/'probes/phase2/finalize_package.py')
errors=[];facts={}
required=['REPORT.md','PROVENANCE.md','REPLAY.md','COVERAGE_REGISTER.json','FINDINGS_REGISTER.json','ANCHOR_ASSESSMENT.json','DEPENDENCY_ASSESSMENT.json','ACQUISITION_REGISTER.json','HISTORICAL_CLOSURE.json','EXPECTATIONS_ORIGINAL.json','EXPECTATIONS_CORRECTIONS.json','probes','fixtures','raw']
for n in required:
 if not (P/n).exists():errors.append('MISSING '+n)
# Exact original bytes and per-area original hash correspondence.
mapdoc=load(P/'metadata/ORIGINAL_PATH_MAPPING.json');mapping={x['original']:x['package_relative'] for x in mapdoc['mapping']}
for x in mapdoc['mapping']:
 if x['kind']=='phase2_record' and pathlib.Path(x['original']).name.startswith('assembly'):
  x['sha256']=hp(P/x['package_relative'])
 if hp(P/x['package_relative'])!=x['sha256']:errors.append('COPY_HASH_MISMATCH '+x['package_relative'])
dump(P/'metadata/ORIGINAL_PATH_MAPPING.json',mapdoc)
freeze=load(P/'raw/phase2/FREEZE_VERIFICATION.json')
for a in freeze['areas']:
 original=P/'areas'/a['area']/'EXPECTATIONS_ORIGINAL.json'
 if hp(original)!=a['frozen_original_sha256']:errors.append('ORIGINAL_FREEZE_HASH_MISMATCH '+a['area'])
coverage=load(P/'COVERAGE_REGISTER.json');ids=[]
for f in coverage['files']:
 src=R/f['file'];t=ast.parse(src.read_text());nodes=list(ast.walk(t))
 funcs=[n for n in nodes if isinstance(n,(ast.FunctionDef,ast.AsyncFunctionDef,ast.Lambda,ast.ListComp,ast.SetComp,ast.DictComp,ast.GeneratorExp))]
 branches=[n for n in nodes if isinstance(n,(ast.If,ast.IfExp,ast.BoolOp,ast.For,ast.AsyncFor,ast.While,ast.Try,ast.TryStar,ast.Assert,ast.comprehension,ast.Match,ast.With,ast.AsyncWith)) or isinstance(n,ast.Compare) and len(n.ops)>1]
 if len(f['functions'])!=len(funcs)+1:errors.append('FUNCTION_INVENTORY_COUNT '+f['file'])
 if len(f['conditional_and_control_branch_regions'])!=len(branches):errors.append('BRANCH_INVENTORY_COUNT '+f['file'])
 if hp(src)!=f['frozen_sha256']:errors.append('SOURCE_HASH_CHANGED '+f['file'])
 git=subprocess.run(['git','-C',str(R),'show',SHA+':'+f['file']],capture_output=True)
 if git.returncode or hashlib.sha256(git.stdout).hexdigest()!=hp(src):errors.append('SOURCE_NOT_FROZEN_GIT_BYTES '+f['file'])
 for n in f['functions']+f['conditional_and_control_branch_regions']:ids.append(n['id'])
if len(ids)!=len(set(ids)):errors.append('DUPLICATE_COVERAGE_IDS')
coverage['inventory_types'].append('ListComp/SetComp/DictComp/GeneratorExp implicit execution regions (not necessarily separate code objects on Python3.12)')
dump(P/'COVERAGE_REGISTER.json',coverage)
findings=load(P/'FINDINGS_REGISTER.json');fids=[]
fields=['id','frozen_commit_sha','file','function','source_location','applicable_contract','reproduction_procedure','independently_established_expected_result','actual_observed_result','raw_output_reference','operating_conditions','assumptions','detection_limitations','proposed_next_investigation','evidence_basis','measurement_validity','outcome']
raw_missing=[]
for f in findings['findings']:
 fids.append(f['id'])
 for k in fields:
  if k not in f or f[k] is None:errors.append('MISSING_FINDING_FIELD '+str(f['id'])+' '+k)
 if f['outcome']=='UNKNOWN' and not f.get('reinvestigation_condition'):errors.append('UNKNOWN_NO_CONDITION '+f['id'])
 for path in re.findall(r'/home/ubuntu/method-layer-resilience-02/[^\s"\']+',json.dumps(f['raw_output_reference'])):
  path=path.rstrip('),.;').split('#')[0]
  if path not in mapping and pathlib.Path(path).is_file():raw_missing.append({'id':f['id'],'path':path})
 # Supply separate links for any multi-source finding, without changing its original file field.
 paths=re.findall(r'(?:experimental|premise-traceability)/[^; ]+\.(?:py|json|md)',str(f['file']))
 if paths:f['frozen_source_links']=['https://github.com/JinnZ2/method-layer/blob/'+SHA+'/'+path for path in paths]
if len(fids)!=len(set(fids)):errors.append('DUPLICATE_FINDING_IDS')
if raw_missing:errors.append('UNMAPPED_RAW_REFERENCES')
dump(P/'FINDINGS_REGISTER.json',findings)
# Render report metadata corrections only, no observation changes.
report=(P/'REPORT.md').read_text();report=report.replace('**114 function/module regions and 197 conditional/control regions**','**144 function/module/implicit-comprehension regions and 197 conditional/control regions**').replace('\u200b','')
if 'One subsequent package-builder indentation SyntaxError' not in report:
 report=report.replace('The Phase2 metadata scanner’s initial conservative MANUS12 ordering result is separately retained.','The Phase2 metadata scanner’s initial conservative MANUS12 ordering result is separately retained. One subsequent package-builder indentation SyntaxError is also retained with its stderr/exit; only the investigator script was corrected before successful assembly.')
(P/'REPORT.md').write_text(report)
prov=(P/'PROVENANCE.md').read_text()
if 'A package-builder-only indentation SyntaxError occurred' not in prov:
 prov=prov.replace('No implementation, reviewer record or frozen baseline was edited.','A package-builder-only indentation SyntaxError occurred during a derived assembly update. Its original stderr/exit and subsequent successful attempt are preserved; it did not run or change subject code.\n\nNo implementation, reviewer record or frozen baseline was edited.')
(P/'PROVENANCE.md').write_text(prov)
# Preserve explicit operational failures/metadata corrections without interpreting them as subject bugs.
dump(P/'raw/phase2/PACKAGING_ATTEMPTS.json',{'metadata_initial':'metadata_audit_initial/FREEZE_VERIFICATION.json','metadata_correction':'Recognized observed nested execution.start_at key for MANUS12; no original chronology/expectation changed','assembly_initial':'assembly.initial.stdout','assembly_failed_update':{'stderr':'assembly.syntax_failure.stderr','exit':'assembly.syntax_failure.exit','classification':'INVALID_INVESTIGATOR_PACKAGING_ATTEMPT','cause':'Indentation SyntaxError in new packaging-only script after adding evidence schema handling','subject_execution':'NOT_EXECUTED_IN_FAILED_ASSEMBLY','originals_unchanged':True},'assembly_final':'assembly.final.stdout','policy':'All errors retained; later corrected harness does not erase earlier attempt.'})
post=subprocess.run(['git','-C',str(R),'status','--porcelain=v1','--untracked-files=all'],capture_output=True,text=True,env=dict(os.environ,GIT_OPTIONAL_LOCKS='0'))
facts['repository_status']=post.stdout;facts['repository_status_stderr']=post.stderr;facts['repository_status_exit']=post.returncode
if post.returncode or post.stdout:errors.append('FROZEN_REPOSITORY_NOT_CLEAN')
facts['frozen_head']=subprocess.check_output(['git','-C',str(R),'rev-parse','HEAD'],text=True).strip()
if facts['frozen_head']!=SHA:errors.append('FROZEN_HEAD_CHANGED')
for p in P.rglob('*'):
 if p.name in ['.git','__pycache__','.pytest_cache'] or p.suffix in ['.bundle','.pyc']:errors.append('EXCLUDED_STORAGE_FOUND '+str(p))
 if p.is_symlink():errors.append('SYMLINK_IN_FINAL_PACKAGE '+str(p))
malformed_stimuli=[]
for p in P.rglob('*.json'):
 try:load(p)
 except Exception as e:
  if 'fixtures' in p.relative_to(P).parts:
   malformed_stimuli.append({'path':p.relative_to(P).as_posix(),'parse_error':repr(e),'disposition':'Preserved deliberate malformed-input stimulus; do not rewrite to valid JSON.'})
  else:errors.append('INVALID_JSON '+str(p)+' '+repr(e))
dump(P/'raw/phase2/MALFORMED_FIXTURE_INVENTORY.json',malformed_stimuli)
# Check each main attestation heading rather than assuming area reports alone satisfy the final task.
for i in range(1,15):
 if f'{i}. **' not in report:errors.append('MISSING_ATTESTATION '+str(i))
dump(P/'raw/phase2/package_validation.json',{'checked_at':now(),'errors':errors,'unmapped_existing_raw_references':raw_missing,'area_count':len(freeze['areas']),'finding_count':len(fids),'function_region_count':coverage['function_region_count'],'branch_region_count':coverage['conditional_control_region_count'],'originals_match':all(a['hash_matches'] for a in freeze['areas']),'source_postflight':facts,'validation_limit':'Package integrity/format/reference check only, not aggregate semantic pass or complete branch coverage.'})
if errors:
 print(json.dumps({'errors':errors,'raw_missing':raw_missing}));raise SystemExit(1)
# Every final regular package file except SHA256SUMS itself. Nested original manifests included.
files=sorted(p for p in P.rglob('*') if p.is_file() and p!=P/'SHA256SUMS')
(P/'SHA256SUMS').write_text(''.join(hp(p)+'  '+p.relative_to(P).as_posix()+'\n' for p in files))
print(json.dumps({'package':str(P),'report':str(P/'REPORT.md'),'regular_file_count_hashed':len(files),'validation_errors':0,'finding_count':len(fids),'functions':coverage['function_region_count'],'branch_regions':coverage['conditional_control_region_count'],'frozen_source_clean':not post.stdout}))
