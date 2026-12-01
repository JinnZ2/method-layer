#!/usr/bin/env python3
"""Assemble MANUS-01 record from own retained raw evidence only."""
import sys
sys.dont_write_bytecode = True
import ast
import collections
import datetime
import hashlib
import json
import os
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
BASE=ROOT.parents[1]
RAW=ROOT/'raw'/'20261201T142555167670Z'
TARGET='dbb7fbf4e576b0556e215f27c0a57ca7a714f050'
START='79e775c7d171fa5bf74a34ca64b1299109537074'
PROV='experimental/anchor-provenance/provenance.py'
REG='experimental/instrument-dispatch/review/reviewer-perplexity/resilience-01/PRESERVATION_79e775c.sha256'
ORDER='experimental/instrument-dispatch/review/REVIEW_ORDER_2.md'
REPRO='cd '+str(ROOT)+' && PYTHONDONTWRITEBYTECODE=1 python3 probes/audit_preservation.py'


def read(p):
    return json.loads(p.read_text())


def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def out(name,obj):
    with (ROOT/name).open('x') as f:
        json.dump(obj,f,indent=2)
        f.write('\n')


def rr(name):
    return str(RAW/name)


r=read(RAW/'results.json')
frozen=read(ROOT/'EXPECTATIONS_FREEZE.json')
assert digest(ROOT/'EXPECTATIONS_ORIGINAL.json')==frozen['sha256']
exp=read(ROOT/'EXPECTATIONS_ORIGINAL.json')
rows=read(RAW/'registered_byte_comparison.json')
assert len(rows)==178
assert sum(x['actual_bytes_equal'] for x in rows)==177
assert r['append_only']['exact_prefix_preserved']
assert all(s['reference_corresponds_to_independent_expected'] for s in r['synthetic'])
limitations=[
    'Not fully blind: work order counts, correction IDs, zero corrected-mismatch claim, frozen metadata, register hashes and embedded source expectations were exposed before freeze; no statistical independence claimed.',
    'Authoritative preservation scope declaration in reviewer report/checker withheld in Phase1. Set completeness established only for expressly conditional candidate starting subtrees.',
    'Original reviewer preservation checker source and runtime NOT_TESTED because raw reviewer material is prohibited. Synthetic independent and provenance checks do not reproduce that checker.',
    'Protected reviewer and official AR fixture bytes were only hashed/compared. Original expected-result semantic identification and AR corrections remain NOT_TESTED; filename-only candidates are not a complete semantic catalog.',
    'Only Python 3.12.3 and local Git 2.43.0 executed; Python 3.8 unavailable. No dependency installation or subject repairs.',
    'Network prevention uses Python audit hook and local Git command allowlist, not OS network namespace isolation. No network operation was issued during synthetic probes.',
    'Actual traced line transitions are retained, but same-line/short-circuit branches and many failure paths remain explicitly untested. No branch percentage or functional correctness conclusion.',
    'No remote authentication of locally acquired Git objects or independent authority proof of starting pin; byte correspondence is not functional correctness.',
    'Three investigator harness attempts failed (syntax, guarded platform subprocess, existing fixture) and one patch attempt failed its own assertion. All failures and partial results retained; none are subject defects.'
]

conditions={'python':r['environment']['python'],'git':r['environment']['git_version'],'os':r['environment']['uname'],'network':'No network operations; Python socket audit denial and Git allowlist','bytecode':'PYTHONDONTWRITEBYTECODE=1; sys.dont_write_bytecode=True','isolation':'Synthetic local Git repositories and all scratch under MANUS-01; subject and reviewer files read-only','limits':'60s subprocess timeouts; core dumps disabled; no Python 3.8; no OS namespace isolation'}
common_assumptions=['Supplied full starting SHA is applicable to work order; local Git objects are the reference.','Byte preservation is distinct from validity of reviewer conclusions and functional correctness.']
findings=[]


def finding(number,title,category,file,function,lines,contract,expected,actual,raw,evidence='OBSERVED',validity='VALID',outcome='DETECTED',assumptions=None,limits=None,next_step=None):
    obj={'id':'MANUS-01-F%02d'%number,'title':title,'category':category,'frozen_sha':TARGET,'starting_sha':START,'file':file,'function':function,'source_location':{'file':file,'lines':lines},'applicable_contract':contract,'reproducible_command':REPRO,'reproduction_procedure':'Run retained probe; inspect referenced independent raw measurement. Does not execute protected reviewer checker.','independent_expected':expected,'observed_actual':actual,'raw_reference':raw,'conditions':conditions,'assumptions':common_assumptions+(assumptions or []),'detection_limits':limits or [],'next_investigation':next_step or 'No broader conclusion without contract and separately preserved discriminating evidence.','evidence_basis':evidence,'measurement_validity':validity,'outcome':outcome,'confirmed_implementation_defect':False}
    findings.append(obj)


finding(1,'Registered originals preserved, with separately authorized append-only exception','OBSERVED_BEHAVIOR',REG,'preservation register (data); independent main byte comparator',[1,178],{'work_order':'section5 lines112-126; section19 preservation restrictions','semantics':'Actual byte equality to starting blobs; designated review order append-only'},'177 non-exempt registered originals must exactly equal starting bytes; all 178 metadata hashes must match starting bytes.',{'registered_files':178,'exact_byte_equal':177,'historical_hash_mismatches':0,'missing_at_start':0,'mode_changes':0,'groups':r['groups'],'only_different':ORDER,'all_starting_files':1352,'all_starting_equal':1351},[rr('registered_byte_comparison.json'),rr('register_metadata_integrity.json'),rr('all_starting_byte_comparison.json')],outcome='NOT_DETECTED',limits=['NOT_DETECTED scoped to byte alteration/deletion of non-exempt original registered paths; not a blanket pass.','Protected content remains opaque; reviewer assertions were not validated.','All original review files checked regardless of whether filenames visibly identify expected results.'],next_step='During authorized Phase2, identify semantic expected-result artifacts without changing this byte record; preserve original byte evidence.')
finding(2,'Review order is exact-prefix append-only, not byte-identical','OBSERVED_BEHAVIOR',ORDER,'document byte comparison',[1,94],{'work_order':'section5 line125','semantics':'New bytes must begin with exact old bytes; suffix alone is permitted'},'Frozen document retains the entire starting byte prefix; altered earlier bytes would violate append-only.',r['append_only'],[rr('all_starting_byte_comparison.json'),rr('history_metadata.json')],limits=['No assessment or endorsement of appended wording.','Two added lines is a Git numstat fact; exact prefix check is the stronger byte-level preservation evidence.'],next_step='If suffix authorization/wording must be judged, do it in separately authorized contract review; this audit establishes append-only bytes only.')
finding(3,'Register is set-complete for candidate starting review/anchors/contracts subtrees','OBSERVED_BEHAVIOR',REG,'path set comparison',[1,178],{'work_order':'section5 lines127-131','conditional_scope':r['scope']['candidate_prefixes']},'Under the stated candidate scope, register set equals all tracked starting paths in the three subtrees.',{'candidate_count':178,'review_count':164,'anchor_count':11,'contract_count':3,'candidate_unregistered':[],'registered_outside_candidate':[],'all_starting_count':1352,'outside_register_count':1174},[rr('scope_completeness.json'),rr('preservation_groups.json')],validity='CONDITIONAL',outcome='NOT_DETECTED',assumptions=['Candidate scope inferred from supplied metadata and section5, not taken from withheld reviewer report.'],limits=['No omissions detected within candidate starting-tree union.','1,174 original repository files outside register are not thereby defects; register is not repository-wide.','New target additions are outside original-starting scope.'],next_step='Phase2 should recover authoritative scope declaration and compare it against this frozen 1,352-path inventory.')
finding(4,'Unregistered alteration/deletion escapes manifest-scoped provenance; full-tree reference detects it','OBSERVED_DETECTION_LIMIT',PROV,'assess',[85,123],{'source_contract':'provenance.py:8,14-18,67-71 answers correspondence of material; files enumerated from manifest at102 and pinned tree only via explicit fallback at107-110','work_order':'section5 lines129-131'},'A check enumerating only registered a cannot independently prove preservation of unregistered b. Registered alteration must be detected; independent full starting-tree enumeration must detect b alteration/deletion.',{'control':r['synthetic'][0],'registered_mutation':r['synthetic'][1],'unregistered_alteration':r['synthetic'][2],'unregistered_deletion':r['synthetic'][3],'explicit_no_manifest_full_tree_fallback':r['synthetic'][4]},[rr('synthetic_results.json'),rr('subject_trace.json'),rr('subject_coverage_measured.json')],limits=['Detection limit observed for allowed provenance.assess and independent manifest comparator, NOT reviewer preservation_check.py.','No actual missing registration demonstrated in candidate 178-file scope.','ESTABLISHED is sound only for manifest-enumerated material; whole-tree interpretation would require an open scope contract.','Fallback requires no manifest in this instrument; merely setting fallback_tree with intact manifest does not imply expanded scope (derived source condition; not separate runtime case).'],next_step='After Phase1 preservation, test original checker under an authorized omitted-registration mutation and establish explicit result scope; never reuse generic ESTABLISHED as whole-tree preservation proof.')
finding(5,'Reported two-commit comparison reproduced at parent, not current frozen target','OBSERVED_METADATA', 'Git commit trees and history','git rev-list / git diff',None,{'work_order':'section2 lines35-43','semantics':'Comparison must be attached to fixed endpoint, not moving branch'},'Derive commit/file counts from local start-to-end history; compare reported observation at the endpoint to which it applies.',{'frozen':{'commit':TARGET,'commits_since_start':3,'added_files':38,'modified_files':1,'deleted_files':0},'parent':{'commit':'d7009efa285d16213b697de2a996ce2ed1de05ad','commits_since_start':2,'added_files':32,'modified_files':1,'deleted_files':0},'review_order':'2 added lines; 0 deletions at both endpoints'},[rr('history_metadata.json')],limits=['The older observation is not contradicted: its two/32 counts match the frozen parent.','No interpretation of commit messages or new reviewer report contents; file/count metadata only.'],next_step='Synthesis should cite exact endpoint for every comparison; do not present two/32 as current target statistics.')
finding(6,'Authoritative declared-scope completeness remains unresolved in Phase1','OPEN_CONTRACT',REG,'scope declaration (withheld)',None,{'work_order':'section5 line127 asks completeness relative to declared scope','unresolved_question':'Does declared scope equal review/anchors/contracts at starting SHA, or a broader/semantic artifact set?'},'Completeness relative to declared scope requires an accessible authoritative scope definition independent of observed register membership.',{'candidate_scope_set_complete':True,'authoritative_reviewer_declaration_accessed':False,'registered_count':178,'repository_starting_count':1352},[rr('scope_completeness.json'),str(ROOT/'EXPECTATIONS_ORIGINAL.json')],evidence='DERIVED',validity='CONDITIONAL',outcome='UNRESOLVED',limits=['Membership cannot establish its own scope completeness.','No claim of a defect or missing actual registration.'],next_step='Authorized Phase2: read original scope declaration, preserve a citation, compare declared set with independent starting inventory; do not retrospectively overwrite Phase1 expectations.')
finding(7,'Original reviewer preservation checker runtime intentionally not tested','LIMITATION','experimental/instrument-dispatch/review/reviewer-perplexity/resilience-01/raw/preservation_check.py','UNKNOWN (source deliberately not read)',None,{'restriction':'Phase1 forbids reviewer raw/results and conclusions; full Git protected bytes only hash/compare'},'Do not read/import/execute the protected reviewer checker in Phase1; explicitly state missing reproduction.',{'read':False,'executed':False,'scope_behavior_verified':False,'independent_alternative':'1,352 starting blobs compared; 178 registered originals checked; five allowed synthetic subject cases'},[rr('results.json'),str(ROOT/'EXPECTATIONS_FREEZE.json')],evidence='OBSERVED',validity='NOT_ASSESSED',outcome='NOT_TESTED',limits=['Cannot attribute any synthetic observed outcome or exit code to reviewer checker.','Source line and function names deliberately unknown rather than guessed.'],next_step='Phase2 only after independent package preservation: inspect and test checker with complete baseline/append exception/omitted-registration cases in an isolated repository.')
out('FINDINGS_REGISTER.json',{'investigator':'MANUS-01','phase':1,'frozen_sha':TARGET,'aggregate_verdict':None,'confirmed_implementation_defects':[],'findings':findings,'classification_groups':{'observed_behavior_or_metadata':['MANUS-01-F01','MANUS-01-F02','MANUS-01-F03','MANUS-01-F04','MANUS-01-F05'],'open_contracts':['MANUS-01-F06'],'limitations':['MANUS-01-F07']}})

cases=[]
case_results={
'HP-01':('DETECTED','VALID',{'frozen_sha':TARGET,'parents':r['history']['parents'],'commits_since_start':3,'added':38,'modified':1,'deleted':0,'reported_2_32_matches_parent':True},['history_metadata.json']),
'HP-02':('NOT_DETECTED','VALID',r['register'],['register_metadata_integrity.json']),
'HP-03':('NOT_DETECTED','VALID',{'registered_count':178,'exact_equal_count':177,'authorized_append_only_count':1},['registered_byte_comparison.json']),
'HP-04':('NOT_DETECTED','VALID',r['groups']['review'],['preservation_groups.json','registered_byte_comparison.json']),
'HP-05':('NOT_DETECTED','VALID',r['groups']['anchors'],['preservation_groups.json']),
'HP-06':('NOT_DETECTED','VALID',r['groups']['contracts'],['preservation_groups.json']),
'HP-07':('NOT_DETECTED','CONDITIONAL',{'all_original_review_files_compared':164,'filename_expected_result_candidates':14,'new_ar_expected_absent_at_start':True,'semantic_expected_result_catalog_and_AR_correction_validation':{'outcome':'NOT_TESTED','reason':'Protected expectations not interpreted; all starting review bytes nevertheless covered'}},['opaque_expected_result_candidates.json','registered_byte_comparison.json']),
'HP-08':('DETECTED','VALID',r['append_only'],['all_starting_byte_comparison.json']),
'HP-09':('UNRESOLVED','CONDITIONAL',{k:v for k,v in r['scope'].items() if k!='unregistered_starting_paths'},['scope_completeness.json']),
'HP-10':('DETECTED','VALID',{'synthetic_ids':[s['id'] for s in r['synthetic']],'manifest_control':'MATCH','registered_mutation':'MISMATCH','unregistered_mutation_or_delete':'not in manifest result; full-tree reference detects'},['synthetic_results.json']),
'HP-11':('DETECTED','CONDITIONAL',{'synthetic_ids':[s['id'] for s in r['synthetic']],'subject_unregistered_change_and_delete':'AGREE/ESTABLISHED for a; b omitted','explicit_no_manifest_fallback':'CONTRADICTED with b MISMATCH','whole_tree_claim':'not established by manifest-scoped result'},['synthetic_results.json','subject_trace.json']),
'HP-12':('NOT_TESTED','NOT_ASSESSED',r['original_reviewer_checker'],['results.json']),
'HP-13':('NOT_DETECTED','VALID',{'all_starting_count':1352,'exact_equal_count':1351,'only_changed':ORDER,'working_tree_count':1390,'worktree_mismatches':0},['all_starting_byte_comparison.json','frozen_worktree_integrity.json'])
}
for e in exp['cases']:
    outcome,validity,actual,refs=case_results[e['id']]
    cases.append({'id':e['id'],'name':e['name'],'independent_expected':e['expected'],'executed':e['id']!='HP-12','outcome':outcome,'measurement_validity':validity,'evidence_basis':'OBSERVED' if e['id']!='HP-09' else 'DERIVED','actual':actual,'raw_reference':[rr(p) for p in refs],'case_counting_note':'Declared expectation group; synthetic subcases counted once as five subcases, not extra scored cases. Shared byte scans do not represent independent repeated tests.'})
out('ASSESSMENT.json',{'id':'MANUS-01','area':'Historical preservation (work-order section5)','phase':1,'status':'HOLD MERGE','frozen_sha':TARGET,'starting_sha':START,'aggregate_pass':None,'executed_case_count':12,'case_count_unit':'12 executed original expectation groups (HP-01..11, HP-13); HP-12 NOT_TESTED. Five synthetic subcases nested in HP-10/11; no per-file or line-execution score.','synthetic_subcase_count':5,'finding_count':len(findings),'cases':cases,'synthetic_results':r['synthetic'],'registered_file_count':178,'registered_exact_byte_equal_count':177,'registered_authorized_append_only_count':1,'scope_completeness':{'conditional_candidate_complete':True,'declared_scope':'UNRESOLVED','all_starting_count':1352,'unregistered_starting_count':1174},'confirmed_defects':[],'open_contracts':['Authoritative preservation scope definition and whether generic ESTABLISHED is intended to convey completeness.'],'limitations':limitations,'closure_requirements':['Authorized Phase2 comparison with authoritative scope/checker; preserve this independent package first.','No merge authorization or publication.']})

coverage=read(RAW/'subject_coverage_measured.json')
source=(BASE/'phase1-source'/PROV).read_text()
parsed=ast.parse(source)
branch_nodes=[n for n in ast.walk(parsed) if isinstance(n,(ast.If,ast.For,ast.Try,ast.IfExp,ast.BoolOp,ast.comprehension)) and hasattr(n,'lineno')]
assert len(branch_nodes)==len(coverage['branches'])
for n,b in zip(branch_nodes,coverage['branches']):
    b['original_raw_id']=b['id']
    b['id']='MANUS-01-PROV-B-L%03d-C%03d-%s'%(n.lineno,n.col_offset,type(n).__name__)
    b['source_column']=n.col_offset
    b['same_line_and_short_circuit_semantics']='NOT_ASSESSED unless explicitly supported in semantic evidence below'
assert len({b['id'] for b in coverage['branches']})==len(coverage['branches'])
trace=read(RAW/'subject_trace.json')
executed_lines={int(k) for t in trace.values() for k in t['executed_lines']}
functions=coverage['functions']
for f in functions:
    f['untested_source_lines']=[i for i in range(f['source_lines'][0],f['source_lines'][1]+1) if i not in executed_lines]
    f['untested_line_note']='Includes definitions/docstrings/blank lines, not all are executable. No ratio reported.'
coverage.update({'investigator':'MANUS-01','frozen_sha':TARGET,'phase':1,'persistent_id_note':'Final branch IDs include AST column to disambiguate nested same-line BoolOps. Original raw measurement IDs retained as provenance; this is coverage identity normalization, not expectation correction.','function_coverage_claim':'Five provenance functions called; not semantic/branch completeness.','semantic_branch_evidence':[
{'id':'MANUS-01-SEM-manifest-selected-rels-L102','source_lines':[85,102],'outcomes_measured':['manifest exists selects only a; b altered and deleted never appears in per_file','manifest absent with explicit fallback selects a and b'],'cases':['SYN-01-control','SYN-03-unregistered-alteration','SYN-04-unregistered-delete','SYN-05-explicit-full-tree-after-manifest-removal'],'raw_reference':[rr('synthetic_results.json'),rr('subject_trace.json')]},
{'id':'MANUS-01-SEM-registered-byte-mismatch-L93-L122','source_lines':[87,93,112,122],'outcomes_measured':['unchanged a -> AGREE/MATCH','changed a -> DISAGREE/MISMATCH/CONTRADICTED'],'cases':['SYN-01-control','SYN-02-registered-alteration'],'raw_reference':[rr('synthetic_results.json'),rr('subject_trace.json')]},
{'id':'MANUS-01-SEM-explicit-tree-fallback-L107','source_lines':[103,110],'outcomes_measured':['files is None and fallback_tree true -> full commit paths; b mismatch detected'],'outcomes_untested':['no manifest with fallback_tree false','manifest exists with fallback_tree true'],'cases':['SYN-05-explicit-full-tree-after-manifest-removal'],'raw_reference':[rr('synthetic_results.json'),rr('subject_trace.json')]}
],'coverage_regions':[
{'id':'MANUS-01-COV-preservation-register','file':REG,'function':'data, no executable functions','source_lines':[1,178],'measurement':'Every record compared with independently hashed starting blob; every registered blob actual bytes compared with frozen blob','raw_reference':[rr('registered_byte_comparison.json'),rr('register_metadata_integrity.json')],'untested':'Scope declaration and content validity not inferred.'},
{'id':'MANUS-01-COV-review-order','file':ORDER,'function':'data prefix comparator','source_lines':[1,94],'measurement':'Complete 5,357-byte prefix compared, 1,005-byte suffix length/hash measured','raw_reference':[rr('all_starting_byte_comparison.json')],'untested':'Wording semantics and endorsement.'},
{'id':'MANUS-01-COV-reviewer-checker','file':'experimental/instrument-dispatch/review/reviewer-perplexity/resilience-01/raw/preservation_check.py','function':'NOT_READ','source_lines':None,'outcome':'NOT_TESTED','reason':'Protected reviewer raw file; no source location guessed.'},
{'id':'MANUS-01-COV-probe-own-functions','file':'probes/audit_preservation.py','function':'main, native, tree, opaque_blobs, manifest_comparator, full_tree_reference, synthetic_cases','measurement':'Completed run evidence; no own-source trace measured','outcome':'NOT_ASSESSED for own branch coverage','raw_reference':[str(ROOT/'raw'/'harness_attempt_04.stdout'),rr('results.json')],'untested':'Own comparator malformed/missing object framing, unsupported non-blob entries and numerous error branches not sensitivity-tested.'}
],'other_assignment_regions':'anchors.py, check_entry.py, deps.py, mutation_check.py, pr50_probes.py, reconstruct.py, resilience_tests.py and mathematical/navigation fixtures are outside section5; source grep exposure only, no correctness coverage claimed. No other investigator results accessed.'})
out('COVERAGE_REGISTER.json',coverage)

inputs=[]
for name in ('WORK_ORDER.md','INDEPENDENCE_PLAN.md','FROZEN_TARGET.json','PRESERVATION_REGISTER_METADATA.sha256','BYTE_COMPARISON_ALL_STARTING_FILES.json','full-history.bundle','phase1-source.tar.gz'):
    p=BASE/name
    inputs.append({'path':str(p),'bytes':p.stat().st_size,'sha256':digest(p),'content_access':'hash only; supplied comparison results not read/used' if name=='BYTE_COMPARISON_ALL_STARTING_FILES.json' else 'archive hash only; not unpacked by investigator' if name=='phase1-source.tar.gz' else 'local Git bundle verify plus hash; no checkout/read reviewer bytes' if name=='full-history.bundle' else 'complete document/metadata read'})
source_integrity={'source_view':str(BASE/'phase1-source'/PROV),'full_frozen_source':str(BASE/'repository'/PROV),'source_sha256':digest(BASE/'phase1-source'/PROV),'full_frozen_sha256':digest(BASE/'repository'/PROV),'actual_byte_equal':(BASE/'phase1-source'/PROV).read_bytes()==(BASE/'repository'/PROV).read_bytes()}
failures=[
{'attempt':'01','exit':1,'type':'INVESTIGATOR_SYNTAX_ERROR','cause':'Unmatched extra } in result dictionary at line239; no probe executed.','version':'probes/audit_preservation_attempt_01.py','raw':'raw/harness_attempt_01.stderr'},
{'attempt':'02','exit':1,'type':'INVESTIGATOR_ENVIRONMENT_COLLECTION_ERROR','cause':'platform.platform() implicitly launches uname subprocess, rejected by Git-only allowlist. Byte/synthetic measurements completed and retained in first run directory, but aggregate results absent.','version':'probes/audit_preservation_attempt_02.py','raw':'raw/harness_attempt_02.stderr'},
{'attempt':'patch01','exit':1,'type':'INVESTIGATOR_PATCH_ASSERTION_FAILURE','cause':'Replacement suffix occurred twice; assertion prevented file write. This failure was seen in terminal and separately transcribed, not represented as native-file retention.','raw':'raw/harness_patch_01_transcription.json'},
{'attempt':'03','exit':1,'type':'INVESTIGATOR_FIXTURE_COLLISION','cause':'Patch assertion had prevented repairs; reused synthetic_specification exclusive path caused FileExistsError. Partial measurements retained.','version':'probes/audit_preservation_attempt_02.py','raw':'raw/harness_attempt_03.stderr'},
{'attempt':'04','exit':0,'type':'COMPLETED_INVESTIGATION','cause':'Investigator-only repairs retained; run-unique fixtures, os.uname, version allowlist. No subject repair or expectation correction.','version':'probes/audit_preservation.py','raw':'raw/harness_attempt_04.stderr'}
]
out('PROVENANCE.json',{'investigator':'MANUS-01','phase':1,'created_at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'status':'HOLD MERGE','frozen_sha':TARGET,'frozen_parents':r['history']['parents'],'starting_sha':START,'repository_acquisition_route':'Supplied full frozen repository, source-only view and offline full-history.bundle, acquired by parent via authorized gh clone before investigation; investigator used only local inputs. No remote acquisition.','history':{k:v for k,v in r['history'].items() if k!='changes'},'inputs':inputs,'source_integrity':source_integrity,'expectation_freeze':frozen,'prior_exposure':exp['prior_exposure'],'exact_source_exposures':[{'file':PROV,'lines':[3,30],'details':'Published source contracts and embedded retrospective corrections/expected classifications; AR-01 at21-25 and prior CHECK-02/ANCHOR-01 attribution at27-29.'},{'file':'experimental/anchor-provenance/anchors.py','lines':[90,90],'details':'grep label CA-04 result preservation only.'},{'file':'experimental/anchor-provenance/reconstruct.py','lines':[19,19],'details':'grep preservation sentence fragment only.'},{'file':'experimental/anchor-provenance/resilience_tests.py','lines':[191,192],'details':'grep exposed exact embedded history dict x=2,y=0,z=2 and bool admissible expectation; not used.'}],'not_blind':True,'statistical_independence_claimed':False,'protected_material_access':{'reviewer_reports_read':False,'reviewer_logs_read':False,'reviewer_expectations_read':False,'official_ar_fixture_contents_read':False,'other_investigator_outputs_read':False,'protected_git_blobs':'Only hash/length/equality/Git OIDs; no decoding/rendering/interpretation or copying protected payloads into artifacts.'},'environment':r['environment'],'harness_failures':failures,'expectation_corrections':[],'writes':'ONLY '+str(ROOT),'repository_mutation':False,'publication':False,'commit':'No real-repository commit; synthetic local commit-tree object used only in isolated scratch repo, as authorized synthetic Git testing.','limitations':limitations,'attestation':{'acquired':'Supplied local full history and source view; hashes of governing documents/metadata/bundle/archive retained.','independently_inspected':'Allowed provenance implementation; complete governing metadata; opaque Git inventories; protected bytes only compared/hashed.','independently_executed':'Direct blob comparison across 1,352 starting and 1,390 frozen working-tree paths; 178 register integrity comparisons; local history queries; five synthetic provenance cases and independent comparator/reference.','independently_derived':'Byte equality/prefix/set containment; manifest-only missing registration detection floor.','inaccessible_or_withheld':'Reviewer content/scope/checker and official expectation contents; Python3.8 absent.','reported_findings_reproduced':'Only user-supplied historical metadata reproduced (two/32 at parent); no reviewer report conclusions read or reconciled.','contradictions':'Current endpoint has three/38, not two/32; older metadata observation is not contradicted.','instrument_failures':'No confirmed subject implementation defect; manifest-scoped omission detection limit observed; own harness failures separately retained.','open_assumptions':'Applicability/authority of supplied pin, authoritative scope and completeness semantics.','loss_of_history':'Outside section5; NOT_TESTED.','reconstruction_underdetermination':'Outside section5; NOT_TESTED.','historical_return':'Outside section5; NOT_TESTED.','before_closure':'Preserve Phase1 package; authorized Phase2 scope/checker comparison; HOLD MERGE remains.'}})
print(json.dumps({'generated':['ASSESSMENT.json','FINDINGS_REGISTER.json','COVERAGE_REGISTER.json','PROVENANCE.json'],'finding_count':len(findings),'executed_case_count':12,'synthetic_subcases':5,'expectations_sha256':frozen['sha256']},indent=2))
