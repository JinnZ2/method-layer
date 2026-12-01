#!/usr/bin/env python3
import sys
sys.dont_write_bytecode = True
import ast
import collections
import datetime
import hashlib
import json
from pathlib import Path
import platform
import shutil
import subprocess

ROOT = Path(__file__).resolve().parents[1]
REPO = Path('/home/ubuntu/method-layer-resilience-02/repository')
SOURCE = Path('/home/ubuntu/method-layer-resilience-02/phase1-source/experimental/anchor-provenance/reconstruct.py')
SHA = 'dbb7fbf4e576b0556e215f27c0a57ca7a714f050'
START = '79e775c7d171fa5bf74a34ca64b1299109537074'
PARENT = 'd7009efa285d16213b697de2a996ce2ed1de05ad'
results_path = ROOT / 'raw/20261201T142546-befe363dd4fe/RESULTS.json'
results = json.loads(results_path.read_text())
by_id = {item['case_id']: item for item in results['cases']}
fixtures = json.loads((ROOT / 'fixtures/cases.json').read_text())['cases']
fixture_by_id = {item['id']: item for item in fixtures}
original = json.loads((ROOT / 'EXPECTATIONS_ORIGINAL.json').read_text())
freeze = json.loads((ROOT / 'EXPECTATIONS_FREEZE.json').read_text())
now = datetime.datetime.now(datetime.timezone.utc).isoformat()

def write_json(name, value):
    with (ROOT / name).open('x') as handle:
        json.dump(value, handle, indent=2, sort_keys=True)
        handle.write('\n')

# Metadata-only local Git operations. No reviewer contents are opened/displayed.
commands = [
    ['git', '-C', str(REPO), 'rev-parse', 'HEAD'],
    ['git', '-C', str(REPO), 'rev-list', '--parents', '-n', '1', SHA],
    ['git', '-C', str(REPO), 'rev-parse', '--is-shallow-repository'],
    ['git', '-C', str(REPO), 'rev-list', '--count', '--all'],
    ['git', '-C', str(REPO), 'rev-list', '--count', START + '..' + SHA],
    ['git', '-C', str(REPO), 'rev-list', '--count', START + '..' + PARENT],
    ['git', '-C', str(REPO), 'diff', '--name-status', START, SHA],
    ['git', '-C', str(REPO), 'diff', '--name-status', START, PARENT],
    ['git', '-C', str(REPO), 'diff', '--numstat', START, SHA, '--', 'experimental/instrument-dispatch/review/REVIEW_ORDER_2.md'],
]
git_meta = []
for command in commands:
    proc = subprocess.run(command, capture_output=True, timeout=10)
    git_meta.append({'command': command, 'stdout': proc.stdout.decode(), 'stderr': proc.stderr.decode(), 'exit': proc.returncode})
write_json('raw/git_metadata.json', {'records': git_meta})

def statuses(index):
    count = collections.Counter(line.split('\t', 1)[0] for line in git_meta[index]['stdout'].splitlines())
    return dict(count)

line_counts = collections.Counter()
arcs = collections.Counter()
raw_by_case = {}
for case in results['cases']:
    native = json.loads((Path(case['raw_directory']) / 'stdout.json').read_text())
    raw_by_case[case['case_id']] = native
    for item in native['trace']['line_counts']:
        line_counts[(item['function'], item['line'])] += item['count']
    for item in native['trace']['arcs']:
        arcs[(item['function'], item['from'], item['to'])] += item['count']

def ref(cid, pointer):
    return str(Path(by_id[cid]['raw_directory']) / 'stdout.json') + '#' + pointer

def evidence_for_condition(function, line):
    return [{'case_id': cid, 'raw': ref(cid, '/trace/condition_snapshots'), 'snapshots': [snap for snap in native['trace']['condition_snapshots'] if snap['function'] == function and snap['line'] == line]}
            for cid, native in raw_by_case.items() if any(snap['function'] == function and snap['line'] == line for snap in native['trace']['condition_snapshots'])]

branches = [
    {'id': 'MANUS-05-BR-R01', 'function_id': 'MANUS-05-FN-R', 'source_lines': [28,29,30,31], 'condition': 'not constraints', 'measured_outcomes': [True,False], 'evidence': evidence_for_condition('reconstruct',28), 'outcome': 'NOT_DETECTED (scoped)', 'limits': 'List inputs only; truthiness of arbitrary iterable constraints not tested.'},
    {'id': 'MANUS-05-BR-R02', 'function_id': 'MANUS-05-FN-R', 'source_lines': [32,33,35], 'condition': 'Cartesian iteration body / natural exhaustion', 'measured_outcomes': ['body entered', 'natural exhaustion'], 'evidence': [{'case_id': cid, 'raw': ref(cid,'/trace/arcs'), 'body_count': sum(item['count'] for item in native['trace']['line_counts'] if item['function']=='reconstruct' and item['line']==33)} for cid,native in raw_by_case.items() if native['actual_reconstruct']['admissible'] is not None], 'outcome': 'NOT_DETECTED (scoped)', 'limits': 'Zero iterations due to an EMPTY CONSTRAINED variable domain NOT_TESTED. Empty unresolved domain C14 does not traverse that branch. Interrupted/excessive searches NOT_TESTED.'},
    {'id': 'MANUS-05-BR-R03', 'function_id': 'MANUS-05-FN-R', 'source_lines': [34], 'condition': 'all predicates true / predicate false and short circuit', 'measured_outcomes': ['accepted state', 'rejected state', 'short circuit skips later anchor'], 'evidence': [{'case_id': cid, 'raw': ref(cid,'/predicate_calls'), 'true_calls':sum(bool(item['result']) for item in native['predicate_calls']), 'false_calls':sum(not bool(item['result']) for item in native['predicate_calls'])} for cid,native in raw_by_case.items()], 'short_circuit_example': {'case_id':'M05-C07','raw':ref('M05-C07','/predicate_calls'),'observed':'For x=1, x-is-zero returns false; x-is-one is not called for that state.'}, 'outcome': 'NOT_DETECTED (scoped)', 'limits': 'Boolean pure predicates only. Predicate exceptions, mutation, nondeterminism, inaccurate read metadata NOT_TESTED.'},
    {'id': 'MANUS-05-BR-R04', 'function_id': 'MANUS-05-FN-R', 'source_lines': [35,36], 'condition': 'admissible projection count = 0 / 1 / >1', 'measured_outcomes': [0,1,'>1'], 'evidence': evidence_for_condition('reconstruct',35)+evidence_for_condition('reconstruct',36), 'outcome': 'DETECTED', 'limits': 'Actual count/selected label snapshots measure ternary outcomes. Line execution alone would not distinguish same-line ternary paths.'},
    {'id': 'MANUS-05-BR-C01', 'function_id': 'MANUS-05-FN-C', 'source_lines': [40,41,42], 'condition': 'history is None', 'measured_outcomes': [True,False], 'evidence': evidence_for_condition('closure',40), 'outcome': 'NOT_DETECTED (scoped)', 'limits': 'Historical records are local synthetic dicts, not acquired repository history.'},
    {'id': 'MANUS-05-BR-C02', 'function_id': 'MANUS-05-FN-C', 'source_lines': [42,43,44], 'condition': 'rec[admissible] is None', 'measured_outcomes': [True,False], 'evidence': evidence_for_condition('closure',42), 'outcome': 'UNRESOLVED', 'limits': 'No-anchor outputs intentionally NOT_COMPARABLE; empty-region ambiguity recorded separately.'},
    {'id': 'MANUS-05-BR-C03', 'function_id': 'MANUS-05-FN-C', 'source_lines': [44,45,46,47,48,49,50], 'condition': 'projected history in admissible projection set', 'measured_outcomes': [True,False], 'evidence': evidence_for_condition('closure',45), 'outcome': 'DETECTED', 'limits': 'Acceptance does not check unresolved coordinate domains.'},
    {'id': 'MANUS-05-BR-C04', 'function_id': 'MANUS-05-FN-C', 'source_lines': [48,50], 'condition': 'difference comprehension: equal / unequal coordinates, empty / nonempty admissible list', 'measured_outcomes': ['equal coordinate omitted','unequal coordinate retained','zero diffs for empty region','one diff per admissible projection'], 'evidence': [{'case_id':cid,'raw':ref(cid,'/closures'),'differences':[item['actual'].get('differences') for item in native['closures'] if item['actual']['closure']=='CLOSURE_DISCREPANCY']} for cid,native in raw_by_case.items() if any(item['actual']['closure']=='CLOSURE_DISCREPANCY' for item in native['closures'])], 'outcome':'NOT_DETECTED (scoped)', 'limits':'Only constrained-coordinate discrepancy preservation is measured; full-state unresolved diffs are absent by design.'},
]
functions = []
for fid,name,start,end in [('MANUS-05-FN-R','reconstruct',24,37),('MANUS-05-FN-C','closure',39,50)]:
    functions.append({'id':fid,'file':'experimental/anchor-provenance/reconstruct.py','function':name,'source_start':start,'source_end':end,
                      'measured_executed_lines':[line for (fn,line),count in sorted(line_counts.items()) if fn==name],
                      'measured_line_counts':[{'line':line,'count':count} for (fn,line),count in sorted(line_counts.items()) if fn==name],
                      'raw_references':[ref(cid,'/trace') for cid in raw_by_case],
                      'limitations':'Function/line execution and selected measured branch outcomes, not exhaustive semantic coverage.'})
for kind,lines in [('R-cvars',[26]),('R-unresolved',[27]),('R-domain-product',[32]),('R-all-predicates',[34]),('R-constraint-names',[37]),('C-history-projection',[44]),('C-differences',[48]),('C-admissible-copy',[50])]:
    functions.append({'id':'MANUS-05-FN-COMP-'+kind,'file':'experimental/anchor-provenance/reconstruct.py','function':'generated comprehension/generator','source_lines':lines,
                      'measured_line_counts':[{'code_name':fn,'line':line,'count':count} for (fn,line),count in sorted(line_counts.items()) if line in lines and fn.startswith('<')],
                      'limits':'Generated code names are not unique across source lines. Persisted source location disambiguates; no complete comprehension-branch claim.'})
untested = [
    {'id':'MANUS-05-UT01','source_lines':[32,35],'region':'Empty constrained-variable domain gives zero search iterations','outcome':'NOT_TESTED','reason':'Bounded fixtures include empty unresolved/no-anchor domains, but not this branch.'},
    {'id':'MANUS-05-UT02','source_lines':[25,26,32,34,37],'region':'Missing declared read variables, malformed constraints, iterator/generator constraint containers, inaccurate reads metadata','outcome':'NOT_TESTED','reason':'Outside honest, correctly declared finite-system contract used in Section 9 cases.'},
    {'id':'MANUS-05-UT03','source_lines':[32,34,35],'region':'Interrupts, timeouts, resource exhaustion, very large domains, predicate exceptions/stateful predicates','outcome':'NOT_TESTED','reason':'Small exhaustive searches completed naturally. No claim that interruption becomes impossibility; Section 16 belongs to separate area.'},
    {'id':'MANUS-05-UT04','source_lines':[25,32,33,35],'region':'Infinite/continuous domains or numerical approximate predicates','outcome':'NOT_TESTED','reason':'Implementation declares finite domains; unrestricted integer regions in C09/C10 are mathematically derived, not searched.'},
    {'id':'MANUS-05-UT05','source_lines':[40,42,44,45,48],'region':'Malformed historical records, missing-vs-None collisions, extra coordinate semantics and custom equality','outcome':'NOT_TESTED','reason':'Closure histories are ordinary complete scalar dicts or None. A None unresolved value appears only in the empty-domain counterexample.'},
    {'id':'MANUS-05-UT06','source_lines':[24,39],'region':'Python 3.8 compatibility','outcome':'NOT_TESTED','reason':'Python 3.8 not installed; current runtime is Python 3.12.3. No dependencies installed.'},
    {'id':'MANUS-05-UT07','source_lines':[39,50],'region':'Real historical removal/restoration cycle and Phase2 reconciliation','outcome':'NOT_TESTED','reason':'Not Section 9 and Phase2 is prohibited. Synthetic closure checks do not establish actual historical closure.'},
]
write_json('COVERAGE_REGISTER.json', {'investigator':'MANUS-05','frozen_sha':SHA,'source_sha256':hashlib.sha256(SOURCE.read_bytes()).hexdigest(),'measured_at_utc':now,'functions':functions,'branches':branches,
                                    'actual_arcs':[{'function':fn,'from':frm,'to':to,'count':count} for (fn,frm,to),count in sorted(arcs.items())],
                                    'untested_regions':untested,'coverage_claim':'Both source-defined functions executed; all non-definition body lines observed. Listed branch evidence only. No aggregate line/branch percentage or semantic-correctness claim.'})

findings=[]
def finding(fid,title,category,function,lines,cases,contract,expected,actual,basis,validity,outcome,conditions,assumptions,limits,next_step):
    findings.append({'id':fid,'frozen_sha':SHA,'title':title,'classification':category,
                     'file':'experimental/anchor-provenance/reconstruct.py','function':function,'source_location':{'lines':lines},
                     'applicable_contract':contract,'reproduction_procedure':{'command':'PYTHONDONTWRITEBYTECODE=1 python3 probes/run_cases.py '+' '.join(cases),'cwd':str(ROOT),'native_commands':[by_id[cid]['native_command'] for cid in cases],'case_ids':cases},
                     'independent_expected':expected,'observed_actual':actual,
                     'raw_reference':[ref(cid,'/actual_reconstruct' if function=='reconstruct' else '/closures') for cid in cases],
                     'comparison_reference':[str(Path(by_id[cid]['raw_directory'])/'comparison.json') for cid in cases],
                     'operating_conditions':conditions,'assumptions':assumptions,'detection_limits':limits,
                     'next_investigation':next_step,'evidence_basis':basis,'measurement_validity':validity,'outcome':outcome})

finding('MANUS-05-F01','Full-state underdetermination reported as UNIQUE when only a projection is unique','CONFIRMED_DEFECT_UNDER_DECLARED_FULL_STATE_CONTRACT','reconstruct',[7,8,9,12,15,26,27,32,33,35,36,37],['M05-C05','M05-C15','M05-C19'],
        'WORK_ORDER Section 9: preserve all admissible states, do not convert UNDERDETERMINED into UNIQUE; source lines 7-12 define state over declared variables and all admissible states.',
        'C05/C19 have x=1 and y in {10,20,30}, giving three full states. C15 True over x in {0,1} gives two. Full-state determination is UNDERDETERMINED.',
        'C05/C19: admissible=[{x:1}], determination=UNIQUE, unresolved_region=[y]. C15: admissible=[{}], determination=UNIQUE, unresolved_region=[x].',
        'OBSERVED','VALID','DETECTED','Python 3.12.3; finite nonempty duplicate-free scalar domains; honest pure predicates; isolated immutable copies.',
        ['The literal declared full-state contract applies to determination.','A constrained-projection-only interpretation is assessed separately.'],
        ['The unresolved variable names are retained. All full states can be recovered if original domains are retained and the projected result is expanded. This is NOT evidence that all uncertainty was silently deleted.','No downstream consumer misuse measured.'],
        'Specify cardinality scope explicitly (full state versus constrained projection) and whether outputs must retain domains; test downstream consumers before any closure decision.')
finding('MANUS-05-F02','Empty declared domains can be classified UNCONSTRAINED or UNIQUE despite a zero-state region','CONDITIONAL_DEFECT_EMPTY_DOMAIN_INPUT_CONTRACT','reconstruct',[28,29,30,32,35,36,37],['M05-C13','M05-C14'],
        'WORK_ORDER Section 9: distinguish INCONSISTENT from UNCONSTRAINED; Cartesian-product cardinality of any empty coordinate domain is zero. Source does not declare nonempty domains as a precondition.',
        'C13 x=[] with no anchors has zero full assignments. C14 x in {0,1}, y=[], x=1 also has zero full assignments. Both are INCONSISTENT in the declared full finite domain.',
        'C13 returns admissible=None and UNCONSTRAINED. C14 returns [{x:1}], UNIQUE, unresolved_region=[y]. External domain expansion correctly returns [] but labels do not reflect it.',
        'OBSERVED','CONDITIONAL','DETECTED','Empty finite list domains explicitly supplied; no execution exception; no implementation modification.',
        ['Empty finite domains are permitted unless a separately declared input contract excludes them.'],
        ['If domains are contractually required nonempty, these are invalid-input behavior rather than valid-domain defects. No such precondition was found in reconstruct.py.','No empty CONSTRAINED-domain loop branch was tested.'],
        'Resolve whether empty domains are accepted, rejected, or classified separately; add pre-run discriminating cases without rewriting these original expectations.')
finding('MANUS-05-F03','Closure reports consistency after discarding out-of-domain unresolved coordinates','CONFIRMED_DEFECT_UNDER_FULL_STATE_MEMBERSHIP_CONTRACT','closure',[17,18,44,45,46,47],['M05-C05','M05-C14','M05-C15'],
        'Source lines 16-19: historical record is one admissible state; WORK_ORDER Section 9: preserve declared-domain state distinctions. Full-state membership requires all coordinates within their domains.',
        'C05 history {x:1,y:999} is outside y domain {10,20,30}; C15 {x:7} is outside {0,1}; C14 has no full state at all. Full-state closure is discrepant.',
        'All three records return CLOSURE_CONSISTENT because only constrained_vars are projected; C15 projects every supplied history to {}. Histories and reconstruction are unchanged, but acceptance is weaker than full-state admissibility.',
        'OBSERVED','VALID','DETECTED','Complete scalar historical dicts; same declared domain as reconstruction; includes empty unresolved-domain conditional extension C14.',
        ['Closure consistency means membership in declared full-state region, as stated in source lines 7-19.','If closure intentionally means constrained-coordinate consistency only, the result must be read as that weaker claim.'],
        ['The implementation API does not retain domains in rec, preventing validation of unresolved coordinates without additional information.','No conclusion about validity/authenticity of actual historical evidence.'],
        'Declare full-state vs projected closure semantics; evaluate a domain-carrying result or qualified consistency status in a separate future change, not this record.')
finding('MANUS-05-F04','Duplicate domain values inflate distinct-state count and produce UNDERDETERMINED','OPEN_INPUT_CONTRACT_WITH_CONDITIONAL_DEFECT','reconstruct',[32,33,34,35],['M05-C17'],
        'A mathematical domain is a set and two identical assignments are not two distinct admissible states; duplicate-free input requirement is unspecified.',
        'Under set semantics domain [1,1] denotes {1}; x=1 has one distinct state and is UNIQUE.',
        'Raw admissible list is [{x:1},{x:1}] and determination=UNDERDETERMINED. Both entries equal; distinct-state count is one.',
        'OBSERVED','CONDITIONAL','UNRESOLVED','Ordinary list with repeated integer; x==1 pure predicate; reference explicitly uses set semantics.',
        ['Domains have mathematical set semantics, or instrument is responsible for deduplicating values.'],
        ['If duplicate-free domains are a required caller precondition, result is out-of-contract input behavior.','This does not remove a solution; it miscounts representation multiplicity as state multiplicity.'],
        'Resolve duplicate-domain input contract, then reassess with duplicate-free controls and repeated representational values.')
finding('MANUS-05-F05','Finite UNIQUE and INCONSISTENT results do not establish unrestricted uniqueness or impossibility','BEHAVIOR_AND_SCOPE_LIMITATION','reconstruct',[7,24,32,35,36,37],['M05-C09','M05-C10','M05-C11','M05-C12'],
        'WORK_ORDER Section 9: distinguish finite-domain uniqueness from unrestricted uniqueness and natural search exhaustion from proof of impossibility; source line 7 explicitly declares finite domains.',
        'C09 x^2=1 has one solution in {0,1,2} but two over integers. C10 x=3 has none in [-2,2] but exactly one over integers. Expanded C11/C12 must restore omitted states.',
        'C09 UNIQUE [{x:1}], C10 INCONSISTENT []; expanded C11 UNDERDETERMINED [{x:-1},{x:1}], C12 UNIQUE [{x:3}]. No unrestricted proof claim is returned or stated in the source.',
        'OBSERVED','VALID','NOT_DETECTED (scoped)','Naturally completed finite searches, exact integers, mathematically solved unrestricted controls.',
        ['The declared finite-domain qualifier remains attached when interpreting results.'],
        ['Native result does not itself carry domains/completeness metadata. Detached labels can lose their scope; no downstream misuse was executed.','Interrupted/resource-exhausted searches were not tested.'],
        'Investigate whether callers retain the enumeration domain and distinguish complete finite searches from incomplete acquisition or interruption.')
finding('MANUS-05-F06','Complete regions retained under explicit projection-plus-original-domain interpretation in tested systems','SCOPED_BEHAVIOR_NOT_GENERAL_CORRECTNESS','reconstruct',[26,27,29,30,32,33,34,36,37],list(by_id),
        'WORK_ORDER Section 9: compare independently enumerated complete regions and do not substitute a chosen representative.',
        'For honest read metadata, pure predicates and retained input domains, each constrained projection expands to all unresolved coordinate combinations; this must match the full reference region.',
        'All 20 tested regions matched the independent full reference after separately documented expansion using original domains. C02 retains both roots; C08 retains all five implication states; C18 returns all 100 full states literally. C04 native None is a symbolic no-anchor form, not a literal full-state list.',
        'OBSERVED','CONDITIONAL','NOT_DETECTED (scoped)','20 exact bounded systems; full reference regions and complete expanded regions retained; original native results preserved separately.',
        ['Original domains remain available and are used only to interpret unresolved coordinates.','No undeclared predicate reads; no mutable or nondeterministic predicates.','Expansion comparison deduplicates equal state representations; duplicate status defect remains separate.'],
        ['The native output alone is not a self-contained full-state region because it omits domain values.','This preservation result does not validate native determination labels or full-state closure.','No general proof for arbitrary domains/predicates or claim of independence of foundational assumptions.'],
        'Test self-contained serialization and downstream consumer interpretation in a separate investigation; preserve these native/projection/full-region layers unchanged.')
write_json('FINDINGS_REGISTER.json', {'investigator':'MANUS-05','frozen_sha':SHA,'findings':findings,'separation_note':'Two defects are confirmed relative to the explicit full-state contract. Empty/duplicate-domain behavior has conditional/open input contracts. Scoped region retention and finite-bound behavior are not an aggregate pass.'})

assessment_cases=[]
for item in results['cases']:
    fixture=fixture_by_id[item['case_id']]
    assessment_cases.append(dict(item, independent_derivation=fixture['independent_derivation'], assumptions=fixture['assumptions'],
                                 finding_ids=[finding['id'] for finding in findings if item['case_id'] in finding['reproduction_procedure']['case_ids']],
                                 outcome='DETECTED' if item['case_id'] in ('M05-C05','M05-C13','M05-C14','M05-C15','M05-C19') else ('UNRESOLVED' if item['case_id']=='M05-C17' else 'NOT_DETECTED (scoped)'),
                                 measurement_validity='CONDITIONAL' if item['case_id'] in ('M05-C13','M05-C14','M05-C17') else 'VALID'))
write_json('ASSESSMENT.json', {'investigator':'MANUS-05','assignment':'WORK_ORDER.md Section 9 reconstruction completeness','phase':1,'hold_merge':True,'frozen_sha':SHA,'starting_sha':START,'created_at_utc':now,
                              'expectations_freeze':freeze,'executed_case_count':results['executed_case_count'],'primary_requested_cases_executed':10,
                              'cases':assessment_cases,'raw_results_path':str(results_path),
                              'complete_admissible_region_policy':'Each finite full reference region and expanded native region is preserved explicitly in own RESULTS.json and this assessment; raw native projected states untouched.',
                              'case_readings':original['contract_readings'],'findings':[finding['id'] for finding in findings],
                              'not_tested':untested,'aggregate_pass':None,'aggregate_pass_note':'Not assigned; no aggregate correctness designation.'})

provenance={
    'investigator':'MANUS-05','phase':1,'frozen_sha':SHA,'parent_commits':[PARENT],'starting_sha':START,
    'repository_acquisition':'Parent supplied offline full clone, source-only view and history bundle. Investigator did not reacquire from network.',
    'independently_verified':{'head':git_meta[0]['stdout'].strip(),'parents':git_meta[1]['stdout'].strip(),'git_is_shallow':git_meta[2]['stdout'].strip(),'available_all_commits':int(git_meta[3]['stdout']),
                            'target_commits_since_start':int(git_meta[4]['stdout']),'parent_commits_since_start':int(git_meta[5]['stdout']),
                            'target_changes':statuses(6),'parent_changes':statuses(7),'REVIEW_ORDER_2_numstat':git_meta[8]['stdout'].strip(),
                            'interpretation':'Reported two commits/32 added/one modified corresponds to parent d7009efa, not frozen dbb7fbf4, which has three commits/38 added/one modified. Modified review-order metadata shows two additions/no deletions; not a byte-preservation claim.'},
    'environment':{'python':sys.version,'python_executable':sys.executable,'platform':platform.platform(),'git':shutil.which('git'),'python3_8':shutil.which('python3.8'),'dont_write_bytecode':sys.dont_write_bytecode},
    'execution_capabilities':['Python stdlib','local Git metadata','subprocess','unique local scratch copies','line/opcode trace','small exhaustive finite-domain reference enumeration'],
    'dependencies':{'subject':'itertools (stdlib), successfully imported','new_probes':'stdlib only','installed_or_repaired':False,'missing_runtime':'Python 3.8 unavailable'},
    'subject_sha256':hashlib.sha256(SOURCE.read_bytes()).hexdigest(),
    'preflight_source_matches_frozen_git_blob':True,'preflight_reference':str(ROOT/'raw/preflight.txt'),
    'expectation_freeze':freeze,'exposure':original['pre_freeze_source_exposures'],
    'prior_exposure':original['independence'],
    'forbidden_material_access':{'reviewer_reports':False,'reviewer_raw_results':False,'official_ar_expected_fixtures':False,'other_investigator_results':False,'reviewer_git_blob_contents':False,'note':'Permitted contract/anchor source contains embedded reviewer-authored statuses/observations; exact lines are disclosed. Git filename and numstat metadata only.'},
    'network':'No repository acquisition/network during synthetic tests. Native worker configures Python socket replacement and audit hook. No OS network namespace isolation is claimed.',
    'isolation':{'write_root':str(ROOT),'scratch_root':results['scratch_root'],'per_case_unique_copy':True,'subject_modified':False,'repository_or_baselines_modified':False,'publication_or_commit':False},
    'raw_native_commands_exit_environment':str(results_path),'git_metadata_commands_stdout_stderr_exit':str(ROOT/'raw/git_metadata.json'),
    'harness_failures':[],'expectation_corrections':[],'phase2_performed':False,
    'source_inspected':['WORK_ORDER.md full','INDEPENDENCE_PLAN.md full','FROZEN_TARGET.json full','reconstruct.py full','anchor_register.json full','contracts/register.json full'],
    'attestation':{'acquired':'Supplied frozen repository/source view metadata and reconstruction source; no new network acquisition.',
                   'inspected':'Declared reconstruction contract, both functions, supplied work orders, contracts/anchor source and read-only Git metadata.',
                   'executed':'20 bounded synthetic systems, all ten required categories; 41 synthetic closure calls; independent reference enumeration before subject import.',
                   'derived':'Cartesian regions, x^2=1 integer roots, x=3 outside-bound solution and conditional shared-premise truth table.',
                   'inaccessible_or_withheld':'Python 3.8 unavailable; reviewer reports/raw logs/official expectations intentionally withheld and not read.',
                   'reported_findings_reproduced_or_contradicted':'NOT_ASSESSED: reviewer findings were not read; source contract mismatch is not reviewer reconciliation.',
                   'instruments_with_demonstrated_failures':'reconstruct full-state determination and closure membership; conditional empty/duplicate-domain behavior.',
                   'unresolved_assumptions':'Full versus projected-state interpretation; nonempty and duplicate-free domain preconditions; original-domain retention in consumers.',
                   'operations_surviving_history_loss':'Synthetic reconstruction/closure ran on source-only copies without Git objects or network. No actual historical-loss cycle asserted.',
                   'underdetermined_reconstructions':'C02,C04,C05,C08,C09 over integers,C11,C15,C18,C19; no-anchor C04 remains four states despite UNCONSTRAINED label.',
                   'historical_return_discrepancies':'NOT_TESTED: only synthetic historical dict closure checks; no real restoration cycle.',
                   'closure_needs':'Contract/domain-scope clarification, downstream consumer checks, remaining runtime branches, authorized Phase2 after Phase1 preservation.'},
    'limits':['Not fully blind or statistically independent; source exposure explicitly recorded.','Finite synthetic formulas do not prove PR50 correspondence.','Measured function/branch evidence does not establish untested semantics.','No real historical-return cycle or Phase2.'],
    'created_at_utc':now
}
# Derive actual closure call count rather than assuming it.
provenance['attestation']['executed']=f"20 bounded synthetic systems, all ten required categories; {sum(len(item['closures']) for item in raw_by_case.values())} synthetic closure calls; independent reference enumeration before subject import."
write_json('PROVENANCE.json',provenance)

# Report is concise but includes every requested category and separate findings.
rows=[]
for case in assessment_cases:
    rec=case['actual_reconstruct']
    count=case['comparison']['native_raw_admissible_list_length']
    rows.append(f"| {case['case_id']} | {case['category']} | {case['expected']['full_state_count']} | {rec['determination']} | {'None' if count is None else count} |")
report=f'''# MANUS-05 — Reconstruction completeness, Phase 1

**HOLD MERGE.** Frozen target `{SHA}`; starting revision `{START}`. This is a bounded instrument investigation, not Phase2 reconciliation and not an aggregate pass.

## Scope and demonstrated result

Both functions in `experimental/anchor-provenance/reconstruct.py` were statically inspected and executed from immutable per-case copies. An independently written recursive enumerator traversed **all declared variables**, with exact scalar predicates and finite domains. Its complete expectations were recorded before any subject import. Twenty systems cover all ten Section 9 categories plus ten discriminating controls/extensions. All native processes exited 0; this is execution evidence, not a correctness designation. {sum(len(item['closures']) for item in raw_by_case.values())} synthetic closure calls were preserved.

The principal result is a distinction between **full-state cardinality** and **constrained-projection cardinality**. The source defines a state over declared variables (lines 7–9) and promises all admissible states (line 12), but enumerates only variables named in constraints (lines 26, 32–33). A single constrained projection is labeled `UNIQUE` even when unresolved variables have multiple admissible values. The unresolved names are retained: this is not evidence that all uncertainty was silently deleted. Expanding the projections with the original input domains recovers the complete region in every tested fixture, but that requires information the result does not contain.

## Frozen expectations and independence limits

Expectations were frozen at `{freeze['frozen_at_utc']}`. `EXPECTATIONS_ORIGINAL.json` SHA-256 is `{freeze['original_sha256']}`. The first native run began after this freeze; the original, fixture and reference hashes were checked before every native import. No expectation correction was required, and the original record was not overwritten.

This was **not fully blind or statistically independent**. The full user work order already exposed comparison counts, correction IDs and the zero corrected-mismatch statement. Source `reconstruct.py` lines 3–20 and 24–50 exposed declared expectations and actual logic. `anchor_register.json` lines 2–3 and the six anchor blocks (6–35, 38–64, 67–99, 102–131, 134–158, 161–189) exposed author claims and embedded outcomes. Permitted contract source `contracts/register.json` lines 5, 27–38, 69–71, 101–103 and 133–135 includes expected-per-reading fields, observations and errata. These incidental source exposures are recorded, not used as independent runtime evidence. No reviewer report, reviewer raw log, official `ar_expected` fixture/correction, or another investigator output was read. No Phase2 was performed.

## Cases and complete regions

`ASSESSMENT.json`, frozen expectations and own raw results retain every complete reference region, every untouched native result and the separately expanded native region. The table counts full reference states versus native projected entries, not a pass score.

| Case | Required category / discriminating extension | Full reference states | Native determination | Native projected entries |
|---|---|---:|---|---:|
{chr(10).join(rows)}

The ten requested categories are C01–C10. In C08 a single unestablished premise `p` is shared by two implications: `p=False` leaves four states, `p=True` leaves one, giving five states. C20 explicitly asserts `p=True` and narrows to one state; two conditional anchors do not independently establish that premise. C06/C19 demonstrate that redundant anchors do not add information. C07 and C16 remain inconsistent rather than unconstrained. C02 retains both admissible roots, and C18 retains all 100 full states, not a representative.

## Findings: behavior, defects, contracts and limits

**MANUS-05-F01 — Full-state underdetermination becomes `UNIQUE` (detected).** In C05 and redundant C19, `x=1` with `y∈{{10,20,30}}` gives three full states. Native output is `admissible=[{{x:1}}]`, `UNIQUE`, `unresolved_region=[y]`. C15's tautology over `x∈{{0,1}}` gives two full states but native output `[{{}}]`, `UNIQUE`. This is a confirmed mismatch under the explicit full-state contract; it is a correctly counted single projection under a weaker, separately stated reading. The output needs scope qualification or a clarified contract before full-state uniqueness may be inferred.

**MANUS-05-F02 — Empty domains produce zero full states but `UNCONSTRAINED`/`UNIQUE` (conditional detected).** C13 (`x=[]`, no anchors) returns `None`, `UNCONSTRAINED`; C14 (`x∈{{0,1}}, y=[]`, `x=1`) returns `[{{x:1}}]`, `UNIQUE`. The mathematical region is empty in both. Validity is conditional on accepting empty finite domains; a nonempty-domain precondition was not found in this source and must not be silently assumed. The separately expanded regions are correctly empty.

**MANUS-05-F03 — Closure acceptance is projected, not full-state membership (detected).** C05 history `{{x:1,y:999}}` is outside the declared `y` domain but returns `CLOSURE_CONSISTENT`. C15 history `{{x:7}}` is outside its declared domain but also returns consistent, because every history projects to `{{}}`. C14 likewise accepts a history even though no full state exists. Source lines 44–47 compare only constrained coordinates. This is a confirmed mismatch under the declared full-state membership contract; projected consistency is a weaker reading. Both input histories and reconstruction results remained unchanged. Discrepancy lists against every admissible projection were retained when a constrained coordinate failed.

**MANUS-05-F04 — Duplicate domain representation inflates cardinality (unresolved contract).** C17 `x=[1,1]`, `x=1` returns two identical entries and `UNDERDETERMINED`. Under mathematical set semantics there is one distinct state. This is conditional on whether the caller must supply duplicate-free domains; it is not evidence of a missing solution. The input contract remains open.

**MANUS-05-F05 — Finite bounds qualify labels (scoped behavior, not an unrestricted defect).** C09 `x²=1` in `{{0,1,2}}` returns `UNIQUE`, while the unrestricted integer region contains both ±1. Expanded C11 restores both. C10 `x=3` in `[-2,2]` returns `INCONSISTENT`; expanded C12 restores `x=3`. Source line 7 explicitly declares finite domains, and the instrument does not expressly claim unrestricted impossibility. Natural finite search exhaustion was observed; interrupted searches were not tested. A detached label without retained domain bounds is insufficient for unrestricted claims.

**MANUS-05-F06 — Region preservation is conditional on retaining domains (scoped behavior).** Each tested complete region matched a separately documented projection-plus-original-domain expansion. This is not literal complete-list output in partial/no-anchor cases and does not validate native cardinality or closure labels. `UNCONSTRAINED` with `None` can be understood symbolically only with external domains. No omitted admissible region was detected under the stated honest-metadata/pure-predicate assumptions.

Every finding's command, source lines, contract, independent expected result, actual result, raw references, conditions, assumptions, detection limits and next investigation are in `FINDINGS_REGISTER.json`. Evidence basis, measurement validity and outcome fields remain separate.

## Runtime, measured coverage and limits

Python `{platform.python_version()}` on `{platform.platform()}`; standard-library-only probes. Native workers configure socket/audit-hook network denial and make no network calls. Each case uses a unique copy under this investigation's scratch tree, `PYTHONDONTWRITEBYTECODE=1`, `sys.dont_write_bytecode=True`, a 10-second CPU limit, 512-MiB address-space limit and 15-second subprocess timeout. No subject repair, dependency installation, baseline modification or publication occurred.

`COVERAGE_REGISTER.json` provides persistent function and branch IDs, source lines, line counts, actual arcs, predicate outcomes, condition snapshots and references to opcode traces. Both source-defined functions and all non-definition body lines were observed. Same-line ternary outcomes were measured from actual admissible counts/selected labels rather than inferred from line execution. The registered branch outcomes are bounded evidence, not exhaustive semantic coverage.

Explicit **NOT_TESTED** regions include zero iterations from an empty constrained domain; malformed/missing references; generator constraint inputs; inaccurate reads metadata; stateful/nondeterministic/raising predicates; interrupted/resource-exhausted searches; continuous/infinite domains; malformed histories and missing-versus-None identity; Python 3.8; and an actual historical removal/restoration cycle. No operation is treated as Python 3.8-compatible because Python 3.12 ran it. No synthetic closure discrepancy establishes historical causation or actual historical disagreement.

## Provenance and final attestation

The supplied offline full repository and source view were acquired by the parent; this investigator performed no network acquisition. Local Git metadata independently confirms frozen HEAD `{SHA}`, parent `{PARENT}`, non-shallow history and 157 available commits. The source-view `reconstruct.py` hash matches the frozen Git blob: `95841844009445800c5e59e5d3b48c6a5596d2e75b2f1d4f972faa00e973494d`. The supplied two-commit/32-added/one-modified observation corresponds to the frozen target's **parent**; the target itself is three commits beyond the starting SHA with 38 added, one modified, no deleted files. Modified review-order metadata records two additions/no deletions; this is not an audit of reviewer-byte preservation.

Independently inspected: complete supplied work order/independence/frozen metadata, reconstruction source and relevant contract/anchor source. Independently executed: the 20 systems and synthetic closures in source-only copies with no Git-history dependency. Independently derived: all finite regions, unrestricted integer roots/out-of-bound solution, and shared-premise truth-table regions. Python 3.8 remained unavailable; reviewer reports/logs/official expectations remained deliberately withheld. Reported reviewer findings were neither reproduced nor contradicted because they were not read. Instrument failures are scoped to full-state determination/closure and conditional empty/duplicate-domain behavior. Actual historical loss/return and Phase2 remain not tested.

Full-state underdetermination remains in C02, C04, C05, C08, C11, C15, C18 and C19, and in C09's unrestricted integer interpretation. Needed before closure: resolve full/projection and domain input contracts, assess downstream retention/interpretation of domains, execute missing runtime regions where relevant, and perform separately authorized Phase2 after preserving Phase1. **No aggregate pass and no merge recommendation.**

## Reproduction and artifacts

Run from this directory: `PYTHONDONTWRITEBYTECODE=1 python3 probes/run_cases.py` (all cases), or append case IDs, e.g. `M05-C05 M05-C15`. Reruns create new unique raw/scratch directories and do not replace the original evidence. Do not rerun `freeze_expectations.py` over original records; exclusive creation intentionally fails.

- `EXPECTATIONS_ORIGINAL.json`, `EXPECTATIONS_FREEZE.json`, `EXPECTATIONS_CORRECTIONS.json`: preserved pre-run oracle, hash/timestamp, empty correction register.
- `probes/reference.py`: independent full-domain recursive enumerator; `probes/native_worker.py`: native isolated execution/tracing; `probes/run_cases.py`: bounded execution/comparison.
- `fixtures/cases.json`: all exact independently solvable systems.
- `raw/runner.stdout`, `raw/runner.stderr`, `raw/runner.exit`: runner record. Per-case native command/environment/exits are in `exit.json`, stdout in `stdout.json`, stderr in `stderr.txt`, and separate comparison in `comparison.json` under `{results['raw_root']}`.
- `ASSESSMENT.json`, `FINDINGS_REGISTER.json`, `COVERAGE_REGISTER.json`, `PROVENANCE.json`: structured audit and limits; `SHA256SUMS`: package integrity manifest.
'''
with (ROOT/'REPORT.md').open('x') as handle:
    handle.write(report)
print(json.dumps({'report_path':str(ROOT/'REPORT.md'),'finding_count':len(findings),'case_count':len(assessment_cases),'closure_count':sum(len(item['closures']) for item in raw_by_case.values()),'freeze_sha256':freeze['original_sha256']}))
