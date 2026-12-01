#!/usr/bin/env python3
"""Aggregate only MANUS-07's frozen expectations and raw runs; no other investigator evidence."""
import ast, collections, datetime, hashlib, json, pathlib, re, subprocess, sys
sys.dont_write_bytecode=True
ROOT=pathlib.Path(__file__).resolve().parents[1]
SOURCE=pathlib.Path('/home/ubuntu/method-layer-resilience-02/phase1-source/experimental/anchor-provenance')
SHA='dbb7fbf4e576b0556e215f27c0a57ca7a714f050'
def load(p): return json.loads(p.read_text())
def dump(p,x): p.write_text(json.dumps(x,indent=2,sort_keys=True)+'\n')
def h(p): return hashlib.sha256(p.read_bytes()).hexdigest()
ex=load(ROOT/'EXPECTATIONS_ORIGINAL.json'); freeze=load(ROOT/'EXPECTATIONS_FREEZE.json'); assert h(ROOT/'EXPECTATIONS_ORIGINAL.json')==freeze['sha256']
run=pathlib.Path((ROOT/'raw/latest_run_path.txt').read_text().strip()); manifest=load(run/'run_manifest.json'); raw=manifest['cases']
expectations={x['id']:x for x in ex['cases']}; observations={x['id']:load(pathlib.Path(x['result_path'])) for x in raw}
assert len(observations)==39 and not any(x.get('harness_exception') for x in observations.values())

cases=[]
for item in raw:
    i=item['id']; x=observations[i]; e=expectations[i]; stdout=pathlib.Path(item['stdout_path']).read_text()
    counts={}
    m=re.search(r'fields mismatched against corrected expectations: (\d+)',stdout)
    if m: counts['corrected_mismatches']=int(m[1])
    m=re.search(r'fields mismatched against the original expectations: (\d+) \(corrections applied: (\d+), of which fields added: (\d+)\)',stdout)
    if m: counts.update(original_mismatches=int(m[1]),corrections_applied=int(m[2]),fields_added_reported=int(m[3]))
    x['parsed_native_summary']=counts
    cases.append({'id':i,'kind':e['kind'],'independent_expected':e['independent_expected'],'native_actual':x.get('native_result',counts),
                  'independent_reference':x.get('independent_reference'),'native_exit':item['returncode'],'native_exception':x.get('subject_exception'),
                  'fixture_bytes_preserved':x.get('fixture_bytes_preserved'),'measurement_validity':'VALID' if i not in ('C04','C05','C06','C17') else 'CONDITIONAL',
                  'conditional_note':'Runtime observation valid; typed JSON/presence contract is independently declared, not settled as official schema.' if i in ('C04','C05','C06','C17') else e.get('note',''),
                  'raw':item,'scope':'Source function execution with controlled synthetic adapters; not full-world implementation validation.'})

conditions={'python':'3.12.3','platform':'Linux aarch64','subject':'byte-identical isolated copies of two permitted source files',
            'execution':'compare/main/sh/bc AST definitions compiled unchanged, original source line numbers retained; main world and dependency semantics controlled by investigator callbacks',
            'network':'No network calls made; current Python probe processes audit-deny socket operations. This is not an OS-level network namespace guarantee for arbitrary descendants.',
            'timeout_seconds_per_case':45,'bytecode':'PYTHONDONTWRITEBYTECODE=1 and sys.dont_write_bytecode=True','dependencies':'Python stdlib only; no installs or implementation repairs'}
findings=[]
def finding(num,title,category,file,func,line,contract,ids,expected,actual,outcome,validity='VALID',assumptions=None,limits=None,next_step=''):
    fid=f'MANUS-07-F{num:02d}'
    findings.append({'id':fid,'title':title,'category':category,'frozen_sha':SHA,'file':file,'function':func,'source_location':line,'source_lines':line,
     'applicable_contract':contract,'reproducible_command':'cd '+str(ROOT)+' && PYTHONDONTWRITEBYTECODE=1 python3 probes/run_comparator.py --case '+ids[0] if ids else 'Phase2 only; no Phase1 execution authorized.',
     'reproduction_procedure':{'all_discriminating_case_ids':ids,'command_pattern':'PYTHONDONTWRITEBYTECODE=1 python3 probes/run_comparator.py --case <ID>','fixture_inputs':[expectations[i].get('fixture_paths',str(ROOT/'fixtures'/f'{i}.json')) for i in ids]},
     'independent_expected':expected,'observed_actual':actual,'raw_reference':[next(z for z in raw if z['id']==i) for i in ids],
     'operating_conditions':conditions,'conditions':conditions,'assumptions':assumptions or [],'detection_limits':limits or ['Only named synthetic inputs and functions; no official fixture justification or functional correspondence inferred.'],
     'next_investigation':next_step,'evidence_basis':'OBSERVED' if ids else 'DERIVED','measurement_validity':validity,'outcome':outcome,
     'scope':'Phase1 synthetic comparator investigation only; no aggregate pass.'})
f='experimental/anchor-provenance/resilience_tests.py'
finding(1,'Absent required field compares equal to explicit JSON null','CONDITIONAL_CONTRACT_DISCREPANCY',f,'compare','130-139 (especially 133,136)',
 'Work order section11 comparator detects expected-value differences; conditional typed JSON required-field membership contract.', ['C04','C17','C18'],
 'Required x:null must be present; absent key is one mismatch. Explicit x:null is a must-accept control.',
 'C04 and C17 returned 0 mismatches and printed observed null / ok for absent x; C18 also returned 0 for explicitly present null.', 'DETECTED','CONDITIONAL',
 ['Presence and null are distinct in the independently declared contract; official fixture schema has not been inspected.'],
 ['Does not establish that an official nullable obligation is omitted.','Python dict.get conflates absence and null by design; contract applicability remains open.'],
 'Reducer should compare an official expected nullable field against present-null, absent-field and absent-case observations with explicit presence checks.')
finding(2,'Boolean/number changes evade the equality comparator, including nested objects','CONDITIONAL_CONTRACT_DISCREPANCY',f,'compare','130-139 (especially 136)',
 'Conditional JSON type-preserving equality, separate from Python numeric equality.', ['C05','C06','C20'],
 'true versus 1 and nested false versus 0 each constitute a changed JSON value/type; number versus string is also a mismatch.',
 'C05 and C06 each returned 0; C20 returned 1. The source equality predicate inherits Python bool/int equality.', 'DETECTED','CONDITIONAL',
 ['Boolean/number identity matters under an official schema only if such a typed contract applies.'],
 ['No official fixture field-type change demonstrated; float/int policy and arbitrary non-JSON objects not tested.'],
 'Reducer should retain typed JSON comparisons and inject true->1 / false->0 at required official boolean fields, including nested fields.')
finding(3,'Correction overlay can agree despite independently invalid correction provenance','OBSERVED_BEHAVIOR_AND_VALIDATION_LIMIT',f,'main','142-149,215-226',
 'Work order section11 corrections have independently supportable reasons; independent criteria K02-K05. Source only prints metadata and overlays values; it declares no validation guarantee.',
 ['M02','M03','M04','M11','M12','M15'],
 'Independent arithmetic validates M02. Stale original metadata, output-only justification, duplicate/conflicting paths and stale fixture binding must be distinguished from valid correction, not certified by corrected equality.',
 'M02/M03/M04/M11/M12/M15 each returned native exit 0 and corrected mismatches 0. Independent validator accepted only M02 among these. Conflicting corrections in M11 were applied in order, final x=3 agreed.',
 'DETECTED', assumptions=['K02-K05 are audit-validity criteria, not a silently imposed official correction-ledger schema.','typed_original in our ledger separates typed old value from display prose.'],
 limits=['Demonstrates lack of independent validation in native overlay, not invalidity of any official correction.','No post-run official chronology or authority claim investigated.'],
 next_step='For each official correction, bind original bytes, independently derive the expected value, test stale original/hash and output-substitution controls, and retain disagreement even if revised fixture agrees.')
finding(4,'Added-field count follows a prose prefix rather than structural addition','CONFIRMED_SYNTHETIC_BOOKKEEPING_DISCREPANCY',f,'main','223-225',
 'Work order section11 added fields distinguishable from changed expected values; structural set difference of original and corrected fixture keys.',
 ['M07','M08','M09'],
 'M07 and M09 each add one absent field. M08 changes one already-present field and adds zero fields, irrespective of absence-marker prose.',
 'M07 reported one addition (correct). M08 reported one addition although /AR-12/x already existed. M09 reported zero additions although /AR-12/new_field was absent originally and present after correction.',
 'DETECTED', assumptions=['Fields added means structurally absent before/present after, as requested; no reliance on marker wording.'],
 limits=['Synthetic metadata controls, not the official ledger.','Native summary does not promise to validate stale metadata, but cannot establish structural additions from that metadata alone.'],
 next_step='Reducer should calculate actual original/corrected key-set and typed value diffs, then cross-check every claimed field addition and marker independently.')
finding(5,'Original fixture bytes and original mismatches survive; covered unrelated regression remains visible','OBSERVED_BEHAVIOR',f,'main/compare','142-149,215-226',
 'Work order section11 original expectations preserved; corrected record separate; comparator detects original differences; corrected expectations do not conceal unrelated covered regressions.',
 ['M01','M02','M05','M07'],
 'Original and ledger bytes stay unchanged. Original x=1 versus independent arithmetic observation2 is one mismatch. Correcting x to2 leaves unrelated GOOD->BROKEN detectable.',
 'All 15 final main-adapter cases preserved both local original and ledger bytes. M01: corrected/original1/1, exit1. M02:0/1, exit0. M05:1/2, exit1, unrelated MISMATCH printed. M07 added obligation:0/0, exit0; separate corrected.json retained independently.',
 'NOT_DETECTED', limits=['No concealment detected for the named covered unrelated field only.','Byte preservation is scoped to synthetic local copies; historical official preservation is NOT_TESTED here.','Native corrected state is an in-memory overlay; separately persisted corrected.json was created by this investigator, not written by native main.'],
 next_step='Phase2 should verify original official fixture bytes against acquisition/history, retain native original-baseline mismatch evidence, and add an unrelated-regression must-detect control.')
finding(6,'Zero mismatches certifies only tested fixture predicates, not complete observation or correction validity','OBSERVED_DETECTION_LIMIT',f,'compare/main','130-139,215-226',
 'Work order section11 zero corrected mismatches: functional correspondence versus agreement with revised fixtures; K07-K08 coverage and scope control.',
 ['C08','C15','C16','M05','M06','M14'],
 'Projected comparator may ignore extra fields and weak metadata predicates, but missing obligations and unlisted corrected-fixture changes must be registered; never convert vacuous or reduced coverage into functional correspondence.',
 'C08 ignored added regression field; C15 validated only shared Q membership despite valid:false metadata; C16 compared no fields and returned0. M06 omitted unrelated expectation and returned0 despite BROKEN observation, unlike M05. M14 separately stored corrected fixture had unlisted unrelated change rejected by reference; native main returned0 because it consumes the ledger, not that corrected.json artifact.',
 'DETECTED', assumptions=['Projected expected-key comparison is permitted as a limited contract; closed-schema diff is separate.'],
 limits=['M14 is a cross-artifact consistency check, not evidence native main read or accepted a mutated corrected fixture.','No official zero-mismatch report was read or reconciled.'],
 next_step='Reducer should report tested field inventory and before/after structural diff; inject an omitted required field, empty test map and unrelated regression under both baselines; do not accept revised agreement as correction justification.')
finding(7,'Numeric correction-original metadata and invalid test reference yield unhandled exceptions','CONDITIONAL_SCHEMA_RUNTIME_FAILURE',f,'main','148 and 223',
 'Independent correction ledger accepts JSON numeric original metadata; invalid references should be rejected deliberately. Official schema/error-handling contract remains open.',
 ['M10','M13'],
 'Valid numeric old value1 with independent corrected2 should complete bookkeeping or explicitly reject unsupported schema, not fail in string-prefix counting. Invalid test reference must not produce false corrected success.',
 'M10 compared target fields as expected, then raised AttributeError at223: int has no startswith; native driver exited1 before summary. M13 raised KeyError NO_SUCH_CASE at148; exited1 before world execution. Neither falsely returned success.',
 'DETECTED','CONDITIONAL', assumptions=['Our numeric-ledger policy is independently declared; official original-metadata type requirements have not been read.'],
 limits=['Only these two inputs tested; malformed JSON, interruption, missing fields and arbitrary exception recovery are not tested.','Driver catches exceptions solely to retain evidence; original main contains no catch for these paths.'],
 next_step='Reducer should inspect official correction schema, distinguish controlled rejection from crash, and test numeric/string old metadata plus unknown test references without revising originals.')
finding(8,'PR50 helper is a lossy native summary, not a fixture comparator','OBSERVED_PRESENTATION_LIMIT','experimental/anchor-provenance/pr50_probes.py','sh/bc; top-level statically inspected','20-25,34-59',
 'Work order section11 comparator/evidence correspondence; lossless native evidence is required for this audit, while source bc explicitly chooses a prefix-filtered last-four summary.',
 ['B01','B02','B03','B04'],
 'Subprocess exit/stdout/stderr must remain preserved in audit raw evidence. Summary alone cannot certify no regression or full baseline correspondence.',
 'B01 retained all three relevant lines. B02 child exit7 preserved but bc kept four of six relevant lines. B03 stderr UNRELATED_REGRESSION marker exists in retained raw child stderr but is absent from bc return, child exit0. B04 sh retained full stdout/stderr and exit7. Static pr50 top-level has no expected-fixture comparator.',
 'DETECTED', limits=['Full PR50 top-level script, clones, historical pin authority and actual baseline_check were not executed.','Synthetic native child scripts only; summary behavior is intentional filtering, not proven functional defect.'],
 next_step='Reducer should retain unfiltered baseline stdout/stderr/exits alongside summaries and use explicit independent expected-value comparison; inject a regression before the last four prefixed lines and a nonprefixed stderr sentinel.')
finding(9,'Official AR-01/03/11b/12 correction provenance remains Phase2-only','PHASE_BOUNDARY_AND_OPEN_INVESTIGATION',
 'experimental/anchor-provenance/fixtures/ar_expected.json; fixtures/ar_expected_corrections.json','NOT_INSPECTED','NOT_INSPECTED: official fixture bytes/lines prohibited in Phase1',
 'Assignment Phase1 boundary and work order section11 official corrections independently justified only after preservation of Phase1 expectations/results.',[],
 'Official original preservation, separate correction recording, correction-specific mathematical/contract justifications and fixture reconciliation must be assessed in Phase2.',
 'No official fixture, reviewer report, reviewer raw result or another investigator result was read. These four correction justifications have not been reproduced, contradicted, accepted or rejected.',
 'NOT_TESTED','NOT_ASSESSED',assumptions=['Phase2 authorization and preserved Phase1 package required before official access.'],
 limits=['Synthetic criteria and discriminating probes cannot establish official correction validity or historical chronology.'],
 next_step='After authorized Phase2 starts, evaluate AR-01, AR-03, AR-11b and AR-12 individually with this frozen reference policy, and state which controls/contract assumptions actually apply.')
dump(ROOT/'FINDINGS_REGISTER.json',{'id':'MANUS-07','frozen_sha':SHA,'findings':findings,'confirmed_defects_scope':['F04 synthetic added-field bookkeeping discrepancies'],
 'conditional_contract_discrepancies':['F01','F02','F07'],'behavior_and_limits':['F03','F05','F06','F08'],'phase2_not_tested':['F09'],'aggregate_pass':None})

# Persistent function/branch inventory: all AST decision constructs, including explicitly untested functions.
traces={z['id']:load(pathlib.Path(z['trace_path'])) for z in raw}; functions=[]; branches=[]
branch_types=(ast.If,ast.For,ast.While,ast.IfExp,ast.BoolOp,ast.comprehension)
for filename,tag in [('resilience_tests.py','RT'),('pr50_probes.py','PR')]:
    p=SOURCE/filename; text=p.read_text(); tree=ast.parse(text); owner={}
    def visit(node,name='<module>'):
        if isinstance(node,(ast.FunctionDef,ast.AsyncFunctionDef)):
            name=node.name if name=='<module>' else name+'.'+node.name
            measured=[]; cs=[]
            for cid,t in traces.items():
                hits=[z for z in t['lines'] if pathlib.Path(z['file']).name==filename and z['function']==node.name and node.lineno<=z['line']<=node.end_lineno]
                if hits: cs.append(cid); measured.extend(z['line'] for z in hits)
            relevant=node.name in ('compare','main','sh','bc')
            functions.append({'id':f'MANUS-07-FUNC-{tag}-{name}','file':'experimental/anchor-provenance/'+filename,'function':name,'source_lines':[node.lineno,node.end_lineno],
              'measured_lines':sorted(set(measured)),'measured_case_ids':cs,'runtime_status':'MEASURED_SOURCE_FUNCTION' if measured else 'NOT_TESTED',
              'semantic_scope':'Comparator/correction or presentation predicates measured with synthetic inputs' if relevant else ('Incidental controlled-adapter execution only; no independent area semantic correctness claim' if measured else 'Outside comparator semantic scope; statically inspected only'),
              'untested_reason':None if measured else 'Comparator-only assignment; full implementation or world function not executed.'})
        owner[id(node)]=name
        for child in ast.iter_child_nodes(node): visit(child,name)
    visit(tree)
    for n in ast.walk(tree):
        if not isinstance(n,branch_types): continue
        line=getattr(n,'lineno',None)
        if line is None: line=getattr(n.iter,'lineno',None)
        col=getattr(n,'col_offset',0); name=owner[id(n)]; ids=[]; ev=[]
        for cid,t in traces.items():
            hits=[z for z in t['lines'] if pathlib.Path(z['file']).name==filename and z['line']==line]
            if hits:
                ids.append(cid); ev.append({'case':cid,'raw_trace':str(run/cid/'trace.json'),'observed_line':line,
                    'successor_arcs':[{'from':z['from_line'],'to':z['to_line'],'hits':z['hits']} for z in t['arcs'] if pathlib.Path(z['file']).name==filename and z['from_line']==line]})
        semantic=None
        if filename=='resilience_tests.py' and name=='compare' and isinstance(n,ast.For): semantic={'iteration_present':['C01'],'empty_iteration':['C16'],'basis':'native output count/lines and trace loop arcs'}
        if filename=='resilience_tests.py' and name=='compare' and isinstance(n,ast.If) and line==134: semantic={'condition_true':['C10','C11','C12'],'condition_false':['C01','C13'],'basis':'line134 successor137 (min branch) versus135, plus independent cardinality must-accept/reject outputs'}
        if filename=='resilience_tests.py' and name=='compare' and isinstance(n,ast.If) and line==135: semantic={'condition_true':['C13','C14','C15'],'condition_false':['C01','C20'],'basis':'line135 successor137 (membership branch) versus136, plus native membership outputs'}
        if filename=='resilience_tests.py' and name=='main' and isinstance(n,ast.For) and line==147: semantic={'iteration_present':['M02'],'empty_iteration':['M01'],'basis':'trace147->148 versus147->150; overlay stdout'}
        if filename=='resilience_tests.py' and name=='main' and isinstance(n,ast.IfExp) and line==146: semantic={'condition_true':['M01','M02'],'condition_false':'NOT_TESTED: absent correction-file path not probed','basis':'all synthetic correction ledgers exist; line trace alone does not prove both ternary arms'}
        if filename=='resilience_tests.py' and name=='main' and isinstance(n,ast.If) and line==216: semantic={'condition_false':['M01','M02'],'condition_true':'NOT_TESTED: no status key in main fixtures','basis':'native trace216->217'}
        if filename=='resilience_tests.py' and name=='main' and isinstance(n,ast.If) and line==220: semantic={'condition_false':['M01','M02'],'condition_true':'NOT_TESTED: evidence_class omitted by comparator adapter; dimension printing not measured','basis':'native trace220->215, no dims invocation'}
        if filename=='resilience_tests.py' and name=='main' and isinstance(n,ast.IfExp) and line==226: semantic={'condition_true':['M01','M05'],'condition_false':['M02'],'basis':'native exit1 with mismatches and exit0 without mismatches, trace/return path'}
        branches.append({'id':f'MANUS-07-BR-{tag}-L{line}-C{col}-{type(n).__name__}','file':'experimental/anchor-provenance/'+filename,'function':name,'source_line':line,
             'construct':type(n).__name__,'source_fragment':ast.get_source_segment(text,n) or ast.dump(n,include_attributes=False),
             'runtime_status':'MEASURED_LINE_ONLY' if ids else 'NOT_TESTED','measured_case_ids':ids,'actual_trace_evidence':ev,
             'semantic_branch_evidence':semantic,'semantic_status':'SCOPED_TRUE_FALSE_OR_PARTIAL_EVIDENCE' if semantic else 'NOT_ASSESSED',
             'untested_region':'Unmeasured decision outcomes remain NOT_TESTED; line execution is not branch/semantic correctness.'})
# Inline summary predicate is a distinct semantic obligation not completely captured by AST line arcs.
branches.append({'id':'MANUS-07-BR-RT-L223-added-prefix-semantic','file':f,'function':'main/<genexpr>','source_line':223,
 'construct':'ADDED_FIELD_PREDICATE','runtime_status':'MEASURED_SYNTHETIC_OUTPUT','semantic_status':'DISCREPANCY_DETECTED',
 'semantic_branch_evidence':{'true':['M07','M08'],'false':['M09'],'exception':['M10'],'basis':'reported added count and exception native stdout/stderr'},
 'actual_trace_evidence':[str(run/i/'trace.json') for i in ('M07','M08','M09','M10')],
 'untested_region':'Other string marker spellings and official correction values not tested.'})
dump(ROOT/'COVERAGE_REGISTER.json',{'id':'MANUS-07','frozen_sha':SHA,'scope':'Two assigned files fully inventoried statically; only named comparator/bookkeeping/presentation functions executed.',
 'functions':functions,'branches':branches,'actual_trace_manifest':str(run/'run_manifest.json'),'measurement_warning':'No coverage percentage or aggregate pass. Executed main lines often perform opaque controlled-adapter world perturbations; they do not establish correctness of investigate/build/deps/reconstruct/provenance or historical claims.',
 'explicit_untested_regions':ex['not_tested']+['RT g/write/build/constraint/investigate and PR clone/prov; module top-level entry paths, provenance/dependency/reconstruction semantics.',
 'RT dims not called; false_verification true outcomes and source-only runtime semantics not independently evaluated.',
 'Missing correction ledger; status skip; dimension-print true branch; arbitrary malformed fixtures, nonmapping observations, wrong min-nav/shared types and process interruptions.'],
 'failed_attempt':{'path':str(ROOT/'raw/execution-p0uch2iq'),'classification':'14 main-case summaries INVALID due investigator callback omission; unaffected comparator/PR cases retained; repeat results used for final evidence.'}})

section11=[
 {'requirement':'Original expectations remain preserved','phase1_result':'Synthetic original/ledger local copy SHA256 unchanged in all 15 final main cases; frozen own expectation record unchanged. Official preservation NOT_TESTED Phase2-only.','cases':['M01','M02','M05'],'finding':'MANUS-07-F05'},
 {'requirement':'Corrected expectations separately recorded','phase1_result':'Independent corrected.json and ledger preserved separately for every main fixture. Native overlay is in memory; native script does not persist its corrected fixture. Official separate records NOT_TESTED.','cases':['M02','M14'],'finding':'MANUS-07-F05'},
 {'requirement':'Corrections independently supportable reasons','phase1_result':'Criteria K01-K08 frozen; independent arithmetic accepts legitimate correction and rejects unsupported/stale/conflicting controls. Official AR01/03/11b/12 reasons NOT_TESTED.','cases':['M02','M03','M04','M11','M12','M15'],'finding':'MANUS-07-F03'},
 {'requirement':'Comparator detects differences against original','phase1_result':'Original mismatch counts1 in M01/M02 and2 in M05 remain printed even after correction. Nullable/type changes evade comparator under conditional typed JSON contract.','cases':['M01','M02','M05','C04','C05','C06'],'finding':'MANUS-07-F05'},
 {'requirement':'Added fields distinguishable from changed expected values','phase1_result':'Independent structural diffs discriminate additions; native prose counter miscounts two discriminating controls.','cases':['M07','M08','M09'],'finding':'MANUS-07-F04'},
 {'requirement':'Corrected expectations do not conceal unrelated regressions','phase1_result':'Covered unrelated regression detected M05; omitted required field M06 goes untested and revised equality returns0. Native projection is not complete functional comparator.','cases':['M05','M06','C08','C16'],'finding':'MANUS-07-F06'},
 {'requirement':'Reported zero corrected mismatches: functional correspondence versus revised-fixture agreement','phase1_result':'Synthetic zero occurs with valid or invalid correction provenance and incomplete coverage. Official zero claim cannot be classified without Phase2 reconciliation; zero alone establishes only tested predicate agreement.','cases':['M02','M03','M04','M06','M11','M15'],'finding':'MANUS-07-F09'}]
limitations=ex['not_tested']+['Not fully blind: work-order claims, frozen metadata and embedded source expectations read before freeze; shared model/tools/environment do not establish statistical independence.',
 'AST function extraction with controlled world/dependency adapters is not full native module/CLI execution; subject files remained byte-identical. Adapter worlds include placeholder .git folders solely for unchanged main perturbation/removal code; they are not actual synthetic Git histories and no history/reconstruction claim is inferred.',
 'Typed JSON/presence and numeric ledger requirements are explicit independent conditional contracts, not settled official schemas.',
 'Initial investigator adapter failure retained and excluded from main-summary findings; expectations never revised.',
 'Network not enforced by OS namespace; Python network audit guard and inspected local-only commands used.']
dump(ROOT/'ASSESSMENT.json',{'id':'MANUS-07','frozen_sha':SHA,'phase':'PHASE1','status':'HOLD MERGE','area':'Expectation provenance / section11 synthetic comparator',
 'executed_case_count':39,'case_count_definition':'39 unique frozen cases in final run; repeated/failed attempts not counted as additional cases.',
 'finding_count':len(findings),'cases':cases,'section11_cases_results':section11,'correction_validity_criteria':ex['correction_validity_criteria'],
 'official_AR01_AR03_AR11b_AR12':{'outcome':'NOT_TESTED','measurement_validity':'NOT_ASSESSED','reason':'Official fixture/correction reasons prohibited in Phase1; reserved Phase2.','reassessment_condition':'Authorized Phase2 after preserving this frozen expectation/results package.'},
 'separation':{'observed_behavior':['F03','F05','F06','F08'],'confirmed_scoped_defect':['F04 synthetic structural bookkeeping discrepancy'],'conditional_contract_discrepancies':['F01','F02','F07'],'open_contracts':['Official nullable-field presence/type semantics','Official correction original metadata type/schema','Whether PR50 summaries are ever used as completeness evidence'],'limitations':limitations},
 'reducer_discriminating_probes':[{'purpose':f['next_investigation'],'case_ids':f['reproduction_procedure']['all_discriminating_case_ids'],'finding':f['id']} for f in findings],
 'aggregate_pass':None,'raw_manifest':str(run/'run_manifest.json'),'expectations_freeze':str(ROOT/'EXPECTATIONS_FREEZE.json')})

provenance={'id':'MANUS-07','frozen_sha':SHA,'starting_sha':'79e775c7d171fa5bf74a34ca64b1299109537074','frozen_parent':'d7009efa285d16213b697de2a996ce2ed1de05ad',
 'acquisition':'Parent-provided source-only acquisition and full local Git repository metadata; investigator performed no network acquisition and read no reviewer bytes or official expectation fixture.',
 'inputs_fully_read':[str(ROOT.parent.parent/'WORK_ORDER.md'),str(ROOT.parent.parent/'INDEPENDENCE_PLAN.md'),str(ROOT.parent.parent/'FROZEN_TARGET.json')],
 'source_read':[str(SOURCE/'resilience_tests.py'),str(SOURCE/'pr50_probes.py')],
 'source_sha256':{name:h(SOURCE/name) for name in ('resilience_tests.py','pr50_probes.py')},
 'before_freeze_exposure':ex['prior_exposure'],'exact_source_expectation_exposures':ex['source_exposures'],
 'independence':'Procedural Phase1 segregation, not full blindness or statistical independence; no reviewer results/fixtures/other investigators read.',
 'freeze':freeze,'runtime_first_execution':'2026-12-01T14:25:26+00:00 (native source functions; later than freeze timestamp)',
 'original_expectations_preserved':h(ROOT/'EXPECTATIONS_ORIGINAL.json')==freeze['sha256'],'expectation_corrections':[],
 'environment':conditions,'environment_raw':str(ROOT/'raw/environment_initial.txt'),'available_history':'Full local Git provided; rev-parse shallow=false; frozen HEAD and parent independently observed.',
 'git_comparison_observation':'Starting->frozen has3 commits and39 changed files. Frozen metadata supplies38 added/1 modified. Historical two-commit/32-added comparison applies to prior intermediate target, not current frozen target; metadata-only verification recorded separately.',
 'git_metadata_only_verification':str(ROOT/'raw/final_integrity.json'),
 'post_freeze_metadata_continuation':'The last truncated FROZEN_TARGET.json metadata filename at line1071 was read at 2026-12-01T14:32:42-00:00; no new expectation value or reviewer content was exposed.',
 'unavailable_python':'python3.8 not installed; no environment treated as3.8','withheld_not_inaccessible':['Official AR original/corrected fixtures','Reviewer reports/raw logs','Other investigators results'],
 'failed_own_harness':str(ROOT/'raw/HARNESS_FAILURES.json'),'no_changes':'Writes only MANUS-07 including isolated source copies/worlds; no frozen source/repo/baseline modifications, repairs, installs, commit, publish or Phase2.',
 'limits':limitations,'completed_at':datetime.datetime.now(datetime.timezone.utc).isoformat()}
dump(ROOT/'PROVENANCE.json',provenance)

lines=['# MANUS-07 — Phase1 expectation provenance investigation','',f'**Frozen target:** `{SHA}`  ','**Status:** HOLD MERGE. Phase1 only; no aggregate pass.','',
 '## Bounded result','',
 'Executed **39 unique frozen synthetic cases**: 20 direct comparator cases, 15 unchanged-main correction/bookkeeping cases using explicitly controlled world/dependency adapters, and four PR50 helper cases using local synthetic child scripts. The final run had no investigator harness exceptions. Native exits of 1 are retained as deliberate mismatches or observed native exceptions, not collapsed into an aggregate failure score.','',
 'Original-baseline mismatches survived correction application, synthetic originals and correction-ledger bytes stayed unchanged, and a covered unrelated regression remained detectable. However, zero corrected mismatches also occurred with unsupported/stale/conflicting correction provenance and omitted obligations. Native added-field counting follows a prose prefix rather than structural key differences. Missing-null and boolean/number changes evade comparison under the independently declared typed-JSON contract; its official applicability remains unresolved. The PR50 helper filters/truncates native output and contains no fixture comparator.','',
 'The official AR-01, AR-03, AR-11b and AR-12 reasons, original/corrected fixtures and reported zero-mismatch result were **not read or reconciled**. No conclusion about their validity follows from this package.','',
 '## Independence and expectation freeze','',
 'I read the full work order, independence plan and frozen metadata, and statically inspected only `resilience_tests.py` and `pr50_probes.py` before freezing. The work order had already exposed change counts, correction IDs and the zero-corrected-mismatch claim. Source exposed synthetic constraints, control labels and comparator predicates. Exact file/line exposures are in the original expectation record and provenance. This is not a fully blind or statistically independent investigation.','',
 f'Independent expectation SHA256: `{freeze["sha256"]}`  ',f'Freeze timestamp: `{freeze["frozen_at"]}`. This predates all source-function execution. Originals and frozen fixture hashes remain unchanged; the expectation-correction ledger is empty. Deliberately wrong *synthetic original fixture values* are test inputs, not post-execution amendments to my independent expected results.','',
 '## Method and correction-validity criteria','',
 'The reference comparator is independently implemented from conditional JSON key presence/type equality, recursive value equality, ordered arrays, cardinality bounds and mapping-key membership. The reference structural diff separately identifies ADDED, REMOVED, TYPE_CHANGED and VALUE_CHANGED paths. Native projected equality is kept separate from closed-schema completeness. Numeric original metadata is legitimate under this synthetic policy; display strings can carry a separate `typed_original` value. No official metadata schema was inferred.','',
 'K01–K08 require preserved originals/separate corrected artifacts, exact original-byte binding, correct old value or structural absence, unique correction paths, independently reproducible reasons, allowlisted structural changes, retained unrelated obligations and restricted interpretation of zero mismatches. Legitimate correction control M02 is supported by integer arithmetic: declared inputs 1 and 1 give 2. M04 is rejected because its only evidence is the observed result, not because it was post-execution.','',
 'All native functions were AST-extracted unchanged from byte-identical isolated source copies with original line numbers. `compare` ran directly; `main` ran with investigator-controlled world/dependency callbacks and a synthetic anchors child. This executes correction/application/comparison code, not actual world, provenance, dependency or reconstruction correctness. `sh` and `bc` ran actual local synthetic child processes. Full native modules/CLI and PR50 clone/baseline were not executed. Python stdlib only, bytecode disabled, no installs/subject repairs/network calls. Per-case timeout 45 seconds; Python socket operations audit-denied, not an OS-level network-isolation claim.','',
 '## Findings','',
 '| ID | Scoped observation | Classification |','|---|---|---|']
for x in findings: lines.append('| '+x['id']+' | '+x['title']+' | '+x['outcome']+'; '+x['measurement_validity']+' |')
lines+=['','F04 is a confirmed **synthetic structural bookkeeping discrepancy**: actual additions are independent of prose markers. F01/F02/F07 have valid runtime observations but **conditional contract applicability**. F03/F06/F08 are demonstrated behavior/detection or presentation limits, not automatic violations of a source promise. F05 found no concealment only for covered controls. F09 remains Phase2-only. Every finding retains source/contract/conditions/expected/actual/raw/limits/next-investigation fields.','',
 '### Main-path discriminators','',
 '| Case | Independent correction validity | Native corrected/original mismatches | Native exit | Discriminator |','|---|---|---|---|---|']
for z in cases:
 if z['kind']!='main_adapter': continue
 a=z['native_actual']; n=str(a.get('corrected_mismatches','not reached'))+'/'+str(a.get('original_mismatches','not reached'))
 lines.append(f'| {z["id"]} | {z["independent_reference"]["correction_valid"]} | {n} | {z["native_exit"]} | {expectations[z["id"]]["note"]} |')
lines+=['','M08 falsely reported one addition for an existing field; M09 reported none for an actual addition using an alternative marker. M10 failed with `AttributeError` at line223 because numeric original metadata has no `startswith`. M13 failed with `KeyError` at148 for unknown test reference; neither was false success. M14 is intentionally separate: the independently stored corrected artifact diverged outside the ledger allowlist, but native main does not consume that artifact. It is not evidence main read/accepted that altered corrected file.','',
 '## Complete section11 disposition','']
for z in section11: lines+=['### '+z['requirement'],'',z['phase1_result'],'']
lines+=['## Coverage and retained investigator failure','',
 'The coverage register inventories every function and every AST decision construct in the two assigned files, with persistent IDs and original source lines. Each measured region points to actual `sys.settrace` line/arc evidence and named native predicate outputs when those distinguish inline outcomes. Line hits do not establish branch completeness or semantic correctness. Untested functions and decision outcomes are explicitly marked; no percentage or branch-total claim is made.','',
 'The initial harness omitted `D.shared`. Fourteen main cases therefore could not reach valid summary measurement; their raw files and initial executable are retained and classified INVALID for those summaries. C/B cases were unaffected; M13 failed earlier. Only the investigator adapter was corrected, and all 39 cases were repeated under unchanged frozen expectations. The initial failures must not be counted as implementation defects.','',
 '## Concrete reducer probes','',
 '1. For each official correction, bind exact preserved original bytes; derive the correction independently; mutate old-value/hash metadata and justification without changing the corrected target. Native equality alone must not authorize correction provenance. Use M02/M03/M04/M15.','2. Compute key-set/type/value diffs, then change only marker wording. Distinguish actual addition from existing-field change. Use M07/M08/M09.','3. Keep one unrelated control GOOD->BROKEN in both original/corrected obligation inventories, then omit it. Report detection loss, not improved correctness. Use M05/M06 and C08/C16.','4. Distinguish explicit null, absent field and absent case; inject true->1/false->0 at typed boolean obligations. Apply only when the official contract supports presence/type significance. Use C04/C17/C18/C05/C06/C20.','5. Preserve native stdout/stderr/exits rather than PR50 filtered summaries; put a regression before the last-four window or in nonprefixed stderr. Use B02/B03/B04.','6. Inspect numeric-original/invalid-reference schema and deliberate rejection versus exceptions. Use M10/M13.','',
 '## Final attestation','',
 '1. **Acquired:** provided source-only view, frozen metadata and local full-Git metadata; own isolated copies and synthetic fixtures. No network acquisition.','2. **Inspected:** full governing input documents; two source files; own metadata/trace/results only.','3. **Executed:** the 39 synthetic case commands, unchanged comparator/main/helper source functions through the explicit adapter route, and local synthetic child scripts.','4. **Derived:** conditional equality/presence/type rules, structural diffs, bounded correction criteria and integer-addition justification.','5. **Inaccessible/withheld:** Python3.8 unavailable; official fixture/reviewer/other investigator contents intentionally withheld, not evidence-absent.','6. **Pre-freeze exposure:** work-order claims, frozen metadata and exact source embedded-expectation lines declared.','7. **Reported findings reproduced:** none claimed; only independently constructed synthetic mechanisms measured.','8. **Reported findings contradicted:** none claimed; official records were not read.','9. **Instrument failures:** native numeric-metadata and invalid-reference exceptions measured; structural added-field counter misclassified two controls; additional comparator discrepancies conditional on contract. Initial callback omission was my harness failure.','10. **Open assumptions:** official fixture/correction schemas, null/presence/type semantics and use of summary output as evidence.','11. **Survived historical loss:** NOT_TESTED for actual subject operations; comparator functions need no history in these synthetic adapters, which is not acquisition resilience evidence.','12. **Underdetermined reconstructions:** NOT_TESTED; adapter states are not reconstruction results.','13. **Historical return discrepancies:** NOT_TESTED outside this bounded assignment.','14. **Before closure:** authorized Phase2 official AR01/03/11b/12 justification, preservation/reconciliation, contract applicability and full native operation checks. HOLD MERGE remains.','',
 '## Package','',
 f'[Assessment and all 39 case results]({ROOT}/ASSESSMENT.json), [finding register]({ROOT}/FINDINGS_REGISTER.json), [coverage register]({ROOT}/COVERAGE_REGISTER.json), [provenance]({ROOT}/PROVENANCE.json), [original expectations]({ROOT}/EXPECTATIONS_ORIGINAL.json), [timestamped freeze]({ROOT}/EXPECTATIONS_FREEZE.json), [empty corrections ledger]({ROOT}/EXPECTATIONS_CORRECTIONS.json), [executable probe]({ROOT}/probes/run_comparator.py), [native run manifest]({run}/run_manifest.json) and [retained harness failure]({ROOT}/raw/HARNESS_FAILURES.json).','']
(ROOT/'REPORT.md').write_text('\n'.join(lines))
print(json.dumps({'id':'MANUS-07','finding_count':len(findings),'executed_case_count':39,'report_path':str(ROOT/'REPORT.md'),'coverage_functions':len(functions),'coverage_constructs':len(branches)},sort_keys=True))
