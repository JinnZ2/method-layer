#!/usr/bin/env python3
"""Assemble evidence without copying Git storage, scratch checkouts or caches.
Use sudo only to read intentionally permission-denied fixtures; never changes originals.
"""
import ast,hashlib,json,os,pathlib,re,shutil,stat,sys
from datetime import datetime,timezone
ROOT=pathlib.Path('/home/ubuntu/method-layer-resilience-02');PKG=ROOT/'package';SCR=ROOT/'phase2-scratch';REPO=ROOT/'repository'
SHA='dbb7fbf4e576b0556e215f27c0a57ca7a714f050'
TARGETS=['anchors.py','check_entry.py','deps.py','mutation_check.py','pr50_probes.py','provenance.py','reconstruct.py','resilience_tests.py']
def now():return datetime.now(timezone.utc).isoformat()
def dump(p,v):p.parent.mkdir(exist_ok=True,parents=True);p.write_text(json.dumps(v,indent=2,sort_keys=True)+'\n')
def load(p):return json.loads(p.read_text())
def hp(p):return hashlib.sha256(p.read_bytes()).hexdigest()
PKG.mkdir(exist_ok=True)
for d in ['areas','probes','fixtures','raw','metadata','sources']: (PKG/d).mkdir(exist_ok=True)
mapping=[];omissions=[];modes=[]
def copy_file(src,dst,kind):
 st=src.lstat()
 if stat.S_ISLNK(st.st_mode):
  omissions.append({'path':str(src),'reason':'SYMLINK_NOT_DEREFERENCED','link_target':os.readlink(src)});return
 if not stat.S_ISREG(st.st_mode):
  omissions.append({'path':str(src),'reason':'NONREGULAR_NOT_PACKAGED','mode':oct(st.st_mode)});return
 dst.parent.mkdir(exist_ok=True,parents=True);dst.write_bytes(src.read_bytes());os.chmod(dst,0o755 if st.st_mode&0o111 else 0o644)
 mapping.append({'original':str(src),'package_relative':dst.relative_to(PKG).as_posix(),'sha256':hp(dst),'kind':kind})
 if (stat.S_IMODE(st.st_mode)&0o444)!=0o444:modes.append({'original':str(src),'package_relative':dst.relative_to(PKG).as_posix(),'original_mode':oct(stat.S_IMODE(st.st_mode)),'packaged_mode':oct(stat.S_IMODE(dst.stat().st_mode)),'note':'Original permission fixture left unchanged. Package bytes are readable for integrity checks; recreate original mode ONLY in new isolated replay fixture.'})
def tree(src,dst,kind):
 for dp,dns,fs in os.walk(src,followlinks=False):
  dp=pathlib.Path(dp)
  for dn in list(dns):
   if dn in ['.git','__pycache__','.pytest_cache','node_modules']:
    omissions.append({'path':str(dp/dn),'reason':'GIT_STORAGE_OR_CACHE_EXCLUDED'});dns.remove(dn)
   elif (dp/dn).is_symlink():omissions.append({'path':str(dp/dn),'reason':'SYMLINK_DIRECTORY_NOT_DEREFERENCED','target':os.readlink(dp/dn)});dns.remove(dn)
  st=dp.stat()
  if stat.S_IMODE(st.st_mode)&0o555!=0o555:modes.append({'original':str(dp),'package_relative':(dst/dp.relative_to(src)).relative_to(PKG).as_posix(),'original_mode':oct(stat.S_IMODE(st.st_mode)),'directory':True,'note':'Replay mode metadata; originals not chmodded.'})
  for fn in fs:
   p=dp/fn
   if fn.endswith(('.pyc','.bundle')):omissions.append({'path':str(p),'reason':'CACHE_OR_GIT_BUNDLE_EXCLUDED'});continue
   copy_file(p,dst/p.relative_to(src),kind)
# Governing metadata; no source archive or full history bundle embedded.
for n in ['WORK_ORDER.md','INDEPENDENCE_PLAN.md','FROZEN_TARGET.json','PRESERVATION_REGISTER_METADATA.sha256','BYTE_COMPARISON_ALL_STARTING_FILES.json']:
 copy_file(ROOT/n,PKG/'metadata'/n,'governing_metadata')
tree(ROOT/'phase1-source',PKG/'sources/phase1-source','frozen_phase1_source')
rev=REPO/'experimental/instrument-dispatch/review/reviewer-perplexity/resilience-01'
tree(rev,PKG/'raw/reviewer-perplexity/resilience-01','attributed_reviewer_record')
for n in ['ar_expected.json','ar_expected_corrections.json']:
 copy_file(REPO/'experimental/anchor-provenance/fixtures'/n,PKG/'fixtures/reviewer-perplexity'/n,'official_reviewer_fixture')
for n in ['PROVENANCE.md','OUTPUT_VERBATIM.txt']:
 copy_file(REPO/'experimental/instrument-dispatch/review/reviewer-grok/5fca36d'/n,PKG/'raw/reviewer-grok/5fca36d'/n,'causation_only_attributed_text')
# All Phase1 successful area research, preserving complete metadata and native artifacts.
areas=[]
for a in sorted((ROOT/'phase1').glob('MANUS-*')):
 name=a.name
 for p in sorted(a.iterdir()):
  if p.is_file():copy_file(p,PKG/'areas'/name/p.name,'phase1_area_record')
  elif p.name in ['raw','probes','fixtures']:tree(p,PKG/p.name/name,'phase1_'+p.name)
  elif p.name=='scratch':
   omissions.append({'path':str(p),'reason':'SCRATCH_CHECKOUTS_AND_GIT_WORLDS_NOT_PACKAGED','replay':'Rebuild fresh from preserved probes/fixtures and frozen source; original paths retained.'})
   # Native results stored next to M12 workers must not be lost with scratch checkout omission.
   # Keep only evidence files, plus tiny local harness/source copies at top level; never repo trees.
   for dp,dns,fs in os.walk(p):
    dp=pathlib.Path(dp);dns[:]=[x for x in dns if x not in ['.git','code','repo','repository','active','vault','home','tmp','input','evidence','anchors','experimental','premise-traceability','__pycache__']]
    for fn in fs:
     f=dp/fn
     if (fn.endswith(('.stdout','.stderr','.exit','.command.json','.jsonl')) or fn in ['trace.json','subprocess_events.json','worker.command.json','worker.exit','native.command.json','native.exit','stall_started.json','case.json','source_hashes.json']):
      copy_file(f,PKG/'raw'/name/'scratch-evidence'/f.relative_to(p),'phase1_scratch_native_evidence')
     elif dp==p and f.suffix=='.py':copy_file(f,PKG/'probes'/name/'scratch-source'/fn,'phase1_executed_source_copy')
     elif fn=='scratch_lexical.py':copy_file(f,PKG/'fixtures'/name/'scratch-source'/fn,'phase1_executed_lexical_fixture')
 areas.append({'id':name,'assessment':load(a/'ASSESSMENT.json'),'report_path':'areas/'+name+'/REPORT.md','original_path':str(a),'area_record_path':'areas/'+name,'probes_path':'probes/'+name,'fixtures_path':'fixtures/'+name,'raw_path':'raw/'+name})
# Phase2 probe versions, immutable expectation records and full output; no temporary worlds.
for p in sorted(SCR.iterdir()):
 if p.is_file():
  dest=PKG/'probes/phase2'/p.name if p.suffix=='.py' else PKG/'raw/phase2'/p.name
  copy_file(p,dest,'phase2_probe' if p.suffix=='.py' else 'phase2_record')
tree(SCR/'raw',PKG/'raw/phase2','phase2_native_evidence')
# Consolidation preserves literal parsed originals plus exact-byte SHA256/reference to originals.
original={'frozen_sha':SHA,'policy':'Consolidated parsed documents, NOT an oracle replacement. Per-area original bytes/freeze hashes preserved unchanged; corrections are separate.','areas':[],'phase2':{'document':load(SCR/'EXPECTATIONS_ORIGINAL.json'),'sha256':hp(SCR/'EXPECTATIONS_ORIGINAL.json'),'byte_original':'raw/phase2/EXPECTATIONS_ORIGINAL.json'}}
corrections={'frozen_sha':SHA,'policy':'No consolidated original is rewritten. Phase1 adjudication and harness corrections remain distinct from official reviewer corrections.','areas':[],'reviewer_perplexity':{'document':load(REPO/'experimental/anchor-provenance/fixtures/ar_expected_corrections.json'),'sha256':hp(REPO/'experimental/anchor-provenance/fixtures/ar_expected_corrections.json'),'independent_reconciliation':'raw/phase2/comparisons.json'},'phase2':load(SCR/'EXPECTATIONS_CORRECTIONS.json')}
for a in sorted((ROOT/'phase1').glob('MANUS-*')):
 supplements=[]
 for p in sorted(a.glob('EXPECTATIONS*json')):
  if 'FREEZE' not in p.name and 'CORRECTIONS' not in p.name and p.name!='EXPECTATIONS_ORIGINAL.json':supplements.append({'path':'areas/'+a.name+'/'+p.name,'sha256':hp(p),'document':load(p)})
 original['areas'].append({'id':a.name,'byte_original':'areas/'+a.name+'/EXPECTATIONS_ORIGINAL.json','sha256':hp(a/'EXPECTATIONS_ORIGINAL.json'),'freeze_record':'areas/'+a.name+'/EXPECTATIONS_FREEZE.json','document':load(a/'EXPECTATIONS_ORIGINAL.json'),'separate_supplemental_originals':supplements})
 corrections['areas'].append({'id':a.name,'path':'areas/'+a.name+'/EXPECTATIONS_CORRECTIONS.json','document':load(a/'EXPECTATIONS_CORRECTIONS.json')})
dump(PKG/'EXPECTATIONS_ORIGINAL.json',original);dump(PKG/'EXPECTATIONS_CORRECTIONS.json',corrections)
# Canonical findings retain the original record in full, including all alternative scope labels.
def first(d,*ks,default=None):
 for k in ks:
  if k in d and d[k] is not None:return d[k]
 return default
findings=[]
for a in sorted((ROOT/'phase1').glob('MANUS-*')):
 d=load(a/'FINDINGS_REGISTER.json');arr=d if isinstance(d,list) else d.get('findings',[])
 for i,f in enumerate(arr):
  fid=first(f,'id','ID','finding_id');file=first(f,'file','source_file');loc=first(f,'source_location','source_lines','source_locations',default='NOT_ASSESSED')
  row={'id':fid,'frozen_commit_sha':first(f,'frozen_sha','frozen_SHA',default=SHA),'file':file,'function':first(f,'function',default='NOT_ASSESSED'),'source_location':loc,'applicable_contract':first(f,'applicable_contract','contract',default='UNRESOLVED'),'reproduction_procedure':first(f,'reproduction_procedure','reproducible_command',default='See preserved area record'),'independently_established_expected_result':first(f,'independent_expected','independently_established_expected_result','independently_established_expected','expected_result',default='See original record'),'actual_observed_result':first(f,'observed_actual','observed_actual_result','actual_observed','observed_result',default='See original record'),'raw_output_reference':first(f,'raw_reference','raw_output_reference','raw_output_references','raw_references',default='See preserved original area record'),'operating_conditions':first(f,'operating_conditions','conditions',default=load(a/'PROVENANCE.json')),'assumptions':first(f,'assumptions',default=['See original record']),'detection_limitations':first(f,'detection_limits','detection_limitations',default='See original record'),'proposed_next_investigation':first(f,'next_investigation','proposed_next_investigation',default='Review preserved area proposal'),'evidence_basis':first(f,'evidence_basis',default='NOT_ASSESSED'),'measurement_validity':first(f,'measurement_validity',default='NOT_ASSESSED'),'outcome':first(f,'outcome',default='NOT_TESTED'),'classification':first(f,'classification','category',default='SCOPED_RECORD_NOT_AUTOMATIC_DEFECT'),'title':first(f,'title',default=fid),'area':a.name,'original_record_reference':'areas/'+a.name+'/FINDINGS_REGISTER.json#findings['+str(i)+']','original_record':f,'reconciliation_scope_note':'Original investigator classification retained; conditional/open contracts are not silently promoted to unconditional defects.'}
  if row['outcome']=='UNKNOWN':row['reinvestigation_condition']=first(f,'reassessment_condition','reinvestigation_condition','expiry_condition',default=row['proposed_next_investigation'])
  if isinstance(file,str) and file.startswith(('experimental/','premise-traceability/')):
   ll=re.findall(r'\d+',str(loc));line=ll[0] if ll else None
   row['frozen_source_url']='https://github.com/JinnZ2/method-layer/blob/'+SHA+'/'+file+('#L'+line if line else '')
  findings.append(row)
# Phase2 fielded findings: observed/derived scope never collapses into an aggregate verdict.
conditions={'python':'3.12.3','git':'2.43.0','os':'Linux aarch64','synthetic_network':'Denied with Python audit and Git file protocol; not kernel isolation','subject_source':'Unchanged frozen source copied into unique phase2-scratch run','prior_exposure':'Phase2 nonblind; reviewer and all area results exposed before its own freeze'}
def p2(fid,title,file,function,lines,contract,exp,obs,raw,classification,basis='OBSERVED',validity='VALID',outcome='DETECTED',limits=None,nextstep=None):
 return {'id':fid,'title':title,'frozen_commit_sha':SHA,'file':file,'function':function,'source_location':{'lines':lines},'applicable_contract':contract,'reproduction_procedure':'PYTHONDONTWRITEBYTECODE=1 python3 -B probes/phase2/reconcile_probe.py in a NEW isolated workspace after updating ROOT/SCR; original exclusive expectation creation must never be bypassed over preserved originals. See REPLAY.md.','independently_established_expected_result':exp,'actual_observed_result':obs,'raw_output_reference':raw,'operating_conditions':conditions,'assumptions':['Explicit finite domains and synthetic local pin construction; no real historical authority inference'],'detection_limitations':limits or ['Bounded cases; no exhaustive runtime or contract completeness claim'],'proposed_next_investigation':nextstep or 'Retain scope and perform separately authorized discriminating tests before any repair/closure.','evidence_basis':basis,'measurement_validity':validity,'outcome':outcome,'classification':classification,'area':'PHASE2','frozen_source_url':'https://github.com/JinnZ2/method-layer/blob/'+SHA+'/'+file+'#L'+str(lines[0])}
findings.extend([
 p2('MANUS-P2-F01','AR03/AR12 arithmetic corrections independently supported; original mismatch remains visible','experimental/anchor-provenance/resilience_tests.py','investigate / main',[29,32,98,142,148,222,226],'Work-order11 original versus corrected expectation preservation; finite DOM contract',{'complete_region':[{'x':0,'y':2,'z':0},{'x':1,'y':1,'z':1}],'determination':'UNDERDETERMINED','original_mismatches':2},'Native official fixture run exit0: two original determination mismatches and zero corrected mismatches. Four direct independent-world cases match pre-frozen Phase2 expectations.',['raw/phase2/official_native.stdout','raw/phase2/direct_cases.json','raw/phase2/comparisons.json'],'SUPPORTED_EXPECTATION_CORRECTION_NOT_AGGREGATE_CORRECTNESS'),
 p2('MANUS-P2-F02','AR01/AR11b correction entries are new obligations, not changed original values','experimental/anchor-provenance/provenance.py','assess',[21,25,103,106],'Navigation is not integrity; explicit fallback contract and work-order11',{'structural_additions':['AR-01.historical_continuity','AR-11b.historical_continuity'],'current_no_manifest':'NOT_ASSESSED_NO_MANIFEST'},'Current untouched source reproduces added values and explicit fallback establishment in independent worlds. Reviewer before-fix logs report CONTRADICTED / ESTABLISHED; no independently preserved pre-fix source exists in this package.',['raw/phase2/direct_cases.json','raw/phase2/comparisons.json','raw/reviewer-perplexity/resilience-01/raw/raw_resilience_before_fix.log','raw/reviewer-perplexity/resilience-01/raw/raw_pr50_probes_before_fix.log'],'SUPPORTED_CURRENT_OBLIGATION_ATTRIBUTED_HISTORICAL_CAUSE',validity='CONDITIONAL',limits=['Current behavior reproduced; pre-fix chronology/implementation only attributed from reviewer logs','First Git introduction is not an independent pre-execution fixture timestamp']),
 p2('MANUS-P2-F03','Covered unrelated regression remains detectable; omitted added obligation is absent from original scope','experimental/anchor-provenance/resilience_tests.py','compare / main',[130,149,215,226],'Work-order11 correction nonconcealment; listed-field equality contract',{'AR02_changed_continuity':'One additional mismatch in each comparator','AR01_new_field_removed':'One corrected mismatch but no new original mismatch'},'Injecting only AR02 continuity yields corrected1/original3. Removing AR01 historical_continuity yields corrected1/original2. Native comparator preserved all original obligations; zero corrected mismatches does not prove scope completeness or correction authority.',['raw/phase2/comparisons.json','areas/MANUS-07/FINDINGS_REGISTER.json','areas/MANUS-08/FINDINGS_REGISTER.json'],'SCOPED_COMPARATOR_SENSITIVITY_WITH_COMPLETENESS_LIMIT'),
 p2('MANUS-P2-F04','Reviewer preservation checker can accept a replacement order when Git reference lookup fails','experimental/instrument-dispatch/review/reviewer-perplexity/resilience-01/raw/preservation_check.py','module preservation loop',[6,11],'RESILIENCE_01.md123: original REVIEW_ORDER_2 bytes must remain exact prefix',{'registered_reference_prefix_match':False,'hash_match':False,'verdict':'Reject replacement'},'In no-history synthetic cwd, git show fails and returns empty stdout; unchanged checker prints APPEND_ONLY_OK and problems0, exit0, for a replacement beginning with the dated note. Independent original bytes reject it. Real frozen-tree preservation remains independently verified.',['raw/phase2/preservation-control.stdout','raw/phase2/preservation-control.stderr','raw/phase2/preservation-control.command.json','raw/phase2/PRESERVATION_RECONCILIATION.json'],'CONFIRMED_CHECKER_FALSE_APPEND_ACCEPTANCE_UNDER_GIT_UNAVAILABLE_CONDITION',limits=['Fault is in allowed reviewer checker, not proof of real reviewer-file alteration','Only unavailable-Git prefix control executed; original checker is not comprehensive scope validator']),
 p2('MANUS-P2-F05','The reported two-commit/32-add comparison is accurate at the earlier tip, not current target','experimental/instrument-dispatch/review/reviewer-perplexity/resilience-01/RESILIENCE_01.md','revision / exact changed-file register',[262,295],'Work-order2 frozen revision and independently verified comparison',{'earlier':'2 commits /32 added/1 modified/0 deletions','current':'3 commits/38 added/1 modified/0 deletions'},'Read-only Git reproduces both boundaries. The one modified file has 2 added lines, 0 deleted lines; byte counts independently preserve 5357-byte prefix plus1005 appended bytes.',['raw/phase2/GIT_FACTS.json','raw/phase2/git_metadata_commands.json','raw/phase2/PRESERVATION_RECONCILIATION.json'],'TARGET_BOUNDARY_RECONCILIATION_NOT_REVIEWER_CONTRADICTION'),
 p2('MANUS-P2-F06','Original expectation hash integrity verified; first-execution order remains differently supported by area','experimental/anchor-provenance/resilience_tests.py','audit procedural ordering',[16,20],'Work-order3 hash/freeze before execution',{'hashes':'All twelve must match','ordering':'Do not infer first execution from mtimes'},'All twelve original hashes and their area checksum records match. Ten areas have retained timestamped execution records after freeze. MANUS01 and MANUS04 have declarations/hash-checking probe discipline but no machine-readable first subject-start timestamp found by this audit; stronger global ordering is not established.',['raw/phase2/FREEZE_VERIFICATION.json','raw/phase2/metadata_audit_initial/FREEZE_VERIFICATION.json'],'PROCEDURAL_LIMITATION_NOT_SUBJECT_DEFECT',validity='CONDITIONAL',outcome='UNRESOLVED',limits=['Same-author/machine timestamps are not trusted external preregistration','No absence of unrecorded prior execution is asserted'])
])
dump(PKG/'FINDINGS_REGISTER.json',{'frozen_sha':SHA,'no_aggregate_pass':True,'findings':findings,'count':len(findings),'cross_area_dispositions':[{'ids':['MANUS-05-F01','MANUS-05-F03','MANUS-11-F01','MANUS-11-F03'],'disposition':'Same observed projection/domain-erasure behavior. MANUS05 labels a full-state doc-contract defect; MANUS11 explicitly conditions defect classification on complete-state closure. Source7-19 promises states over declared variables but15 says free variables recorded not filled. Preserve both interpretations; do not settle full-state versus constrained-projection contract silently.'},{'ids':['MANUS-10-F03','MANUS-09-F05'],'disposition':'Baseline skipped exit mismatch is reproduced under explicit baseline docstring through seam; general C02 exit policy remains OPEN. Different defect labels reflect stated contract scope, not conflicting observations.'}],'unknown_policy':'Original UNKNOWN expiry/reinvestigation conditions retained; package completion does not close them.'})
dump(PKG/'ANCHOR_ASSESSMENT.json',{'frozen_sha':SHA,'primary_area':'MANUS-04','assessment':load(ROOT/'phase1/MANUS-04/ASSESSMENT.json'),'supporting_contract_area':load(ROOT/'phase1/MANUS-10/ASSESSMENT.json'),'phase2_reconciliation':'CA04 invalidation claim contradicted for original forbidden inference by MANUS04-F01; bounded CA03 register scope overstates total reconstruction loss. Native6/6 fixture result reproduced but does not attest invalidation semantics or PR50 grounding.','no_aggregate_pass':True})
dump(PKG/'DEPENDENCY_ASSESSMENT.json',{'frozen_sha':SHA,'primary_area':'MANUS-06','assessment':load(ROOT/'phase1/MANUS-06/ASSESSMENT.json'),'phase2_reconciliation':'Reported literal AR06 circularity and AR07 shared-path control reproduced; representation, mandatory-prerequisite, terminal-only and authority boundaries remain as Phase1 findings. GROUNDED is declared graph footing, not independent factual grounding.','no_aggregate_pass':True})
dump(PKG/'ACQUISITION_REGISTER.json',{'frozen_sha':SHA,'original_area_register':load(ROOT/'phase1/MANUS-09/ACQUISITION_REGISTER.json'),'phase2_access_record':'raw/phase2/PHASE2_ACCESS.jsonl','grok_cause':{'outcome':'UNKNOWN','evidence_basis':'OBSERVED','measurement_validity':'CONDITIONAL','reason':'Original attributed text declares failed/partial clone but supplied logs are incomplete. Candidates do not identify actual command/cause.','reinvestigation_condition':'Acquire complete original Grok clone commands, stderr/exits, original order and platform restrictions; separately validate route-specific cause.'},'real_acquisition':'Authorized parent full clone recorded in FROZEN_TARGET; subagent synthetic routes are offline equivalents. No live route/protocol/latency verification performed.','no_aggregate_pass':True})
dump(PKG/'HISTORICAL_CLOSURE.json',{'frozen_sha':SHA,'original_area_record':load(ROOT/'phase1/MANUS-11/HISTORICAL_CLOSURE.json'),'phase2_ar_reconciliation':'raw/phase2/direct_cases.json','limits':'Sixteen unique Phase1 cycles completed and one no-return negative control; replay repetitions are not new independent systems. Real envelope discrepancy is byte-version change, not functional failure. AR08 native run is not a new complete historical-return cycle.','no_aggregate_pass':True})
# Fully independent frozen AST inventory. Union references point to preserved area evidence,
# with conservative runtime status and NO conversion of line hits to branch-outcome proof.
coverage_docs=[]
fnkeys={'functions','function_register'};brkeys={'branches','if_branches','other_branch_regions','ast_region_register','opcode_branch_register','implicit_comprehension_regions'}
def records(v,jp='',file=None,kind=None,area=None):
 if isinstance(v,dict):
  file=first(v,'file','source_file',default=file)
  if kind and ('id' in v or 'function' in v or 'source_line' in v or 'line' in v):coverage_docs.append({'area':area,'json_location':jp,'file':file,'kind':kind,'record':v})
  for k,vv in v.items():
   nk='function' if k in fnkeys else ('branch' if k in brkeys else kind)
   # Do not duplicate nested evidence objects as catalog records.
   if k in fnkeys|brkeys or (kind is None and k in ['files','coverage_regions']): records(vv,jp+'/'+k,file,nk,area)
 elif isinstance(v,list):
  for i,vv in enumerate(v):records(vv,jp+'/'+str(i),file,kind,area)
for a in sorted((ROOT/'phase1').glob('MANUS-*')):records(load(a/'COVERAGE_REGISTER.json'),'$',None,None,a.name)
def rec_line(r):
 x=first(r,'source_line','line','first_line','source_start','start_line','source_definition_line')
 if isinstance(x,int):return x
 x=r.get('source_lines')
 if isinstance(x,list) and x:return x[0]
 return None
def rec_type(r):return first(r,'construct','ast_type','kind','type')
def positive(v):
 if isinstance(v,bool):return v
 if isinstance(v,(int,float)):return v>0
 if isinstance(v,(list,dict)):return bool(v)
 return False
callkeys=['call_events','actual_calls','actual_call_count','call_count','call_evidence','call_or_generator_resume_counts','calls']
branchkeys=['actual_branch_evidence','measured_outcomes','outcomes_measured','measured_successor_outcomes','raw_evidence','direct_entry_arc_evidence','observed_edges','observed_successor_arcs','actual_trace_evidence','measured_outgoing_line_arcs','observed_arcs','successor_transitions']
files=[]
for name in TARGETS:
 path='experimental/anchor-provenance/'+name;sp=REPO/path;text=sp.read_text();t=ast.parse(text);nodes=list(ast.walk(t));parent={ch:n for n in nodes for ch in ast.iter_child_nodes(n)}
 def owner(n):
  q=parent.get(n);s=[]
  while q:
   if isinstance(q,(ast.FunctionDef,ast.AsyncFunctionDef)):s.append(q.name)
   elif isinstance(q,ast.Lambda):s.append('<lambda>')
   q=parent.get(q)
  return '.'.join(reversed(s)) or '<module>'
 def candidates(n,kind):
  arr=[]
  for c in coverage_docs:
   if c['kind']!=kind:continue
   f=c['file'];r=c['record'];rl=rec_line(r)
   if f and pathlib.Path(str(f)).name!=name:continue
   if not f:
    # Infer only unambiguous owned instruments for single-module area schemas.
    if c['area']=='MANUS-02':f='provenance.py'
    elif c['area']=='MANUS-04':f='anchors.py'
    elif c['area']=='MANUS-05':f='reconstruct.py'
    elif c['area']=='MANUS-06':f='deps.py'
    else:continue
    if f!=name:continue
   if rl!=getattr(n,'lineno',None):continue
   col=first(r,'source_column','column','col_offset')
   allowed_columns=[getattr(n,'col_offset',None)]
   if isinstance(n,ast.Lambda):allowed_columns.append(getattr(n.body,'col_offset',None))
   if col is not None and col not in allowed_columns:continue
   typ=rec_type(r)
   if kind=='branch' and typ and typ in ['If','IfExp','BoolOp','For','While','Try','comprehension','Compare','Assert'] and typ!=type(n).__name__:continue
   if kind=='function':
    rf=r.get('function','').split('.')[-1]
    implicit_names={ast.ListComp:'<listcomp>',ast.SetComp:'<setcomp>',ast.DictComp:'<dictcomp>',ast.GeneratorExp:'<genexpr>'}
    nf=n.name if hasattr(n,'name') else implicit_names.get(type(n),'<lambda>')
    if rf and rf!=nf:continue
   arr.append(c)
  return arr
 funcs=[{'id':'AST:'+name+':<module>:L1:C0','function':'<module>','source_lines':[1,len(text.splitlines())],'ast_type':'Module','runtime_status':'SEE_MODULE_LINE_AND_NATIVE_EVIDENCE','semantic_correctness':'NOT_ASSESSED','area_evidence_registers':['areas/'+a.name+'/COVERAGE_REGISTER.json' for a in sorted((ROOT/'phase1').glob('MANUS-*'))]}]
 branches=[]
 for ordinal,n in enumerate(nodes):
  isfn=isinstance(n,(ast.FunctionDef,ast.AsyncFunctionDef,ast.Lambda,ast.ListComp,ast.SetComp,ast.DictComp,ast.GeneratorExp))
  if isfn:
   cs=candidates(n,'function');namefn=n.name if hasattr(n,'name') else ('<lambda>' if isinstance(n,ast.Lambda) else '<'+type(n).__name__+'>')
   call=[c for c in cs if any(positive(c['record'].get(k)) for k in callkeys)]
   funcs.append({'id':f'AST:{name}:{owner(n)}.{namefn}:L{n.lineno}:C{n.col_offset}:N{ordinal}','function':owner(n)+'.'+namefn,'source_lines':[n.lineno,n.end_lineno],'source_column':n.col_offset,'ast_type':type(n).__name__,'runtime_status':'CALL_OR_RESUME_EVIDENCE_RETAINED' if call else ('LINE_OR_CATALOG_EVIDENCE_ONLY' if cs else 'NOT_TESTED'),'semantic_correctness':'NOT_ASSESSED','evidence_refs':[{'area':c['area'],'path':'areas/'+c['area']+'/COVERAGE_REGISTER.json','json_location':c['json_location'],'record_id':c['record'].get('id'),'measured_call_evidence':c in call} for c in cs],'untested_region':'All semantic properties outside named probes; same-line lambdas without column-distinct evidence are not independently resolved.'})
  if not isinstance(n,(ast.If,ast.IfExp,ast.BoolOp,ast.Compare,ast.For,ast.AsyncFor,ast.While,ast.Try,ast.TryStar,ast.Assert,ast.comprehension,ast.Match,ast.With,ast.AsyncWith)):continue
  # A single comparison is the condition of its enclosing branch, not another branch.
  if isinstance(n,ast.Compare) and len(n.ops)<2:continue
  if isinstance(n,ast.comprehension):
   lineno=getattr(n.iter,'lineno',getattr(n.target,'lineno',0));col=getattr(n.iter,'col_offset',0);end=getattr(n.iter,'end_lineno',lineno)
   proxy=n.iter;cs=[]
  else:lineno=n.lineno;col=n.col_offset;end=n.end_lineno;proxy=n;cs=candidates(n,'branch')
  typ=type(n).__name__;frag=ast.get_source_segment(text,n) if hasattr(n,'lineno') else ast.unparse(n)
  if typ in ['If','IfExp','Assert']:outcomes=['true','false']
  elif typ=='BoolOp':outcomes=[f'operand_{i}_continue_or_short_circuit' for i in range(len(n.values)-1)]
  elif typ=='Compare':outcomes=[f'comparison_{i}_continue_or_short_circuit' for i in range(len(n.ops))]
  elif typ=='comprehension':outcomes=['iterate','exhaust_or_skip']+[f'filter_{i}_true_false' for i in range(len(n.ifs))]
  elif typ in ['For','AsyncFor','While']:outcomes=['body_enter','exit_or_zero_iterations']
  elif typ in ['Try','TryStar']:outcomes=['normal']+['handler_'+str(i) for i in range(len(n.handlers))]+['uncaught_exception']
  elif typ in ['With','AsyncWith']:outcomes=['context_success','context_exception']
  else:outcomes=['case_'+str(i) for i in range(len(n.cases))]+['no_match']
  measured=[c for c in cs if any(positive(c['record'].get(k)) for k in branchkeys) or any(c['record'].get(k) is True for k in ['true_body_entry_observed','explicit_else_entry_observed','body_entry_arc_observed','else_entry_arc_observed','true_distinct_line_evidenced','false_distinct_line_evidenced'])]
  # Matching multiple AST decisions on one line remains ambiguous, even when opcode edges exist.
  branches.append({'id':f'AST:{name}:{owner(n)}:{typ}:L{lineno}:C{col}:N{ordinal}','ast_type':typ,'function':owner(n),'source_lines':[lineno,end],'source_column':col,'source_fragment':frag,'outcomes_to_investigate':outcomes,'area_evidence_refs':[{'area':c['area'],'path':'areas/'+c['area']+'/COVERAGE_REGISTER.json','json_location':c['json_location'],'record_id':c['record'].get('id'),'actual_edge_or_outcome_evidence_present':c in measured,'reported_outcomes':first(c['record'],'measured_outcomes','outcomes_measured','measured_successor_outcomes','semantic_outcomes',default='NOT_ASSESSED')} for c in cs],'runtime_evidence_status':'AREA_EDGE_OR_OUTCOME_EVIDENCE_RETAINED' if measured else ('LINE_OR_CATALOG_ONLY' if cs else 'NOT_TESTED'),'branch_outcome_proof':'NOT_ASSESSED_AT_CONSOLIDATED_AST_NODE; use exact original opcode/predicate evidence and its scope. Same-line decisions are not equated merely by source line.','untested_outcomes':outcomes,'untested_note':'Every outcome without exact original branch-specific proof remains explicitly NOT_TESTED; line/arcs/call hits are not proof of branch correctness.'})
 # Aggregate actual line evidence separately; line status never grants branch credit.
 line_union=set()
 for c in coverage_docs:
  if c['file'] and pathlib.Path(str(c['file'])).name==name:
   r=c['record']
   for key in ['executed_lines_in_span','measured_lines','measured_executed_lines','observed_lines_in_range','executed_lines','executed_source_lines']:
    x=r.get(key,[])
    if isinstance(x,list):line_union.update(z for z in x if isinstance(z,int))
   for key in ['line_evidence','line_counts','measured_line_counts','executed_lines']:
    x=r.get(key,{})
    if isinstance(x,dict):line_union.update(int(k) for k,v in x.items() if str(k).isdigit() and positive(v))
   for key in ['measured_line_execution']:
    for x in r.get(key,[]):
     if isinstance(x,dict) and x.get('count',0)>0:line_union.add(x['line'])
 files.append({'file':path,'frozen_sha256':hp(sp),'frozen_source_url':'https://github.com/JinnZ2/method-layer/blob/'+SHA+'/'+path,'functions':funcs,'conditional_and_control_branch_regions':branches,'union_actual_line_evidence':sorted(line_union),'line_evidence_scope':'Union of preserved area register measurements; execution in modified/adapter worlds retains original area qualification. No semantic proof.','explicit_untested':'See every region outcomes plus full original area registers; Python3.8, unrestricted inputs and many exception/race branches remain NOT_TESTED.'})
dump(PKG/'COVERAGE_REGISTER.json',{'frozen_sha':SHA,'created_at':now(),'method':'Independent ast.parse scan of all eight frozen byte-identical source files, union references to actual preserved Phase1 catalogs and their raw evidence. Line evidence kept separate from branch proof.','inventory_types':['FunctionDef','AsyncFunctionDef','Lambda','Module','If','IfExp','BoolOp','chained Compare','For','AsyncFor','While','Try','TryStar','Assert','comprehension iterator and every filter','Match','With','AsyncWith'],'files':files,'area_evidence_record_count':len(coverage_docs),'function_region_count':sum(len(f['functions']) for f in files),'conditional_control_region_count':sum(len(f['conditional_and_control_branch_regions']) for f in files),'no_aggregate_pass':True,'coverage_limit':'The conservative consolidated AST register does not manufacture complete branch coverage; each original opcode/predicate/line-arc measurement remains scoped. Unmatched same-line short circuits/comprehension filters are visible as NOT_TESTED. Every syntactic function and conditional/control region is inventoried, even if evidence cannot uniquely map to it.','original_area_registers':['areas/'+a.name+'/COVERAGE_REGISTER.json' for a in sorted((ROOT/'phase1').glob('MANUS-*'))]})
dump(PKG/'metadata/AREA_INDEX.json',areas)
dump(PKG/'metadata/ORIGINAL_PATH_MAPPING.json',{'mapping':mapping,'policy':'Paths in original reports/logs/JSON are intentionally retained; use this map to resolve relocated files. Scratch repositories are reconstructed, not copied.'})
dump(PKG/'metadata/OMISSIONS.json',{'omissions':omissions,'scope':'Git storage/bundles, caches, entire scratch checkouts, directory symlinks only. All retained native outputs inside scratch were selectively copied to raw/<area>/scratch-evidence. Not evidence of missing historical data.'})
dump(PKG/'metadata/PERMISSION_FIXTURE_MODES.json',{'records':modes,'policy':'Original permissions untouched; protected bytes copied with read privilege into readable package for full hashing. Replay must recreate modes in fresh fixture, never chmod originals.'})
print(json.dumps({'package':str(PKG),'files_copied':len(mapping),'findings':len(findings),'functions':sum(len(f['functions']) for f in files),'branch_regions':sum(len(f['conditional_and_control_branch_regions']) for f in files),'permission_records':len(modes)}))
