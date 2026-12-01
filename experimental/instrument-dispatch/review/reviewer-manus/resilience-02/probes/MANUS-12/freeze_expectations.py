#!/usr/bin/env python3
"""Static preparation only: never imports subject implementation."""
import ast, datetime, hashlib, json, pathlib, platform, shutil, subprocess, sys
sys.dont_write_bytecode = True
BASE = pathlib.Path('/home/ubuntu/method-layer-resilience-02/phase1/MANUS-12')
SRC = pathlib.Path('/home/ubuntu/method-layer-resilience-02/phase1-source/experimental/anchor-provenance')
SHA = 'dbb7fbf4e576b0556e215f27c0a57ca7a714f050'
TARGETS = ['anchors','check_entry','deps','mutation_check','pr50_probes','provenance','reconstruct','resilience_tests']
cases=[]
def add(target, action, category, expected, basis='DECLARED_CONTRACT', conditional=False):
    cases.append(dict(id='M12-%03d' % (len(cases)+1), target=target, action=action, category=category, expected=expected, expectation_basis=basis, measurement_validity='CONDITIONAL' if conditional else 'VALID'))
for t in TARGETS:
    add(t, 'native_control', 'control', {'policy':'Execute native entrypoint in independent synthetic acquisition; preserve stdout/stderr/exit. This is an execution control, not endorsement of built-in expected values.'}, 'EXECUTION_CONTROL')
    add(t, 'no_args', 'missing_required_fields', {'policy':'If entrypoint requires arguments, reject missing arguments; library-only entrypoints may be no-ops. Do not infer completed investigation from exit zero.'}, 'CONDITIONAL_CLI_ASSUMPTION', True)
    add(t, 'missing_dependency', 'missing_dependencies', {'policy':'Report or propagate missing dependency; never produce a normal completed investigation. For stdlib-only targets injection is an artificial absent-interpreter-component condition.'}, 'CONDITIONAL_FAILURE_POLICY', True)
    add(t, 'interrupt', 'interrupted_execution', {'policy':'SIGINT delivered after a target source-line checkpoint must terminate nonzero or explicitly report incomplete; no completed result. Native early interruption only; not every phase.'}, 'PROCESS_SIGNAL_SEMANTICS')
    if t in ['anchors','reconstruct']:
        add(t, 'api_control', 'control', {'result': ['UNSOUND', {'q':1}] if t=='anchors' else {'admissible':[{'q':1}], 'determination':'UNIQUE','constrained_vars':['q'],'unresolved_region':[], 'constraints':['one']}}, 'MATHEMATICAL_DERIVATION')
        add(t, 'empty', 'empty_inputs', {'result':['SOUND',None] if t=='anchors' else {'admissible':None,'determination':'UNCONSTRAINED','constrained_vars':[],'unresolved_region':[], 'constraints':[]}}, 'MATHEMATICAL_DERIVATION' if t=='anchors' else 'DECLARED_CONTRACT')
        add(t, 'invalid_reference', 'invalid_references', {'policy':'Undeclared variable accessed by predicate/constraint must not yield a valid completed mathematical result; exception or explicit input rejection.'}, 'CONDITIONAL_INPUT_POLICY', True)
        add(t, 'unexpected_exception', 'unexpected_exceptions', {'policy':'Predicate RuntimeError must not be converted to SOUND/UNIQUE or completed success; inspect partial preservation.'}, 'CONDITIONAL_FAILURE_POLICY', True)
        add(t, 'partial', 'partial_results', {'policy':'Independent iterator/predicate admits first item then raises; distinguish partial results from complete enumeration. Exception propagation is allowed; structured incomplete output is preferable but not declared.'}, 'CONDITIONAL_FAILURE_POLICY', True)
        add(t, 'nonzero', 'nonzero_exit_codes', {'policy':'A propagated predicate RuntimeError yields nonzero worker termination; anchors CLI mismatch injection must yield exit 1.'}, 'PROCESS_EXIT_SEMANTICS')
    elif t in ['check_entry','deps','provenance','resilience_tests']:
        for a,cat in [('malformed','malformed_json'),('missing_fields','missing_required_fields'),('empty','empty_inputs'),('invalid_reference','invalid_references'),('partial','partial_results'),('unexpected_exception','unexpected_exceptions')]:
            add(t,a,cat,{'policy':'Inspect rejection/classification/exception using independent fixture. Invalid or incomplete acquisition is not a positive integrity/completeness proof; distinguish controlled failure from uncaught exception and zero exit with explicit statuses.'},'CONDITIONAL_FAILURE_POLICY',True)
        add(t,'nonzero','nonzero_exit_codes',{'policy':'Native nonzero dependency/status is preserved or explicitly classified; absence of required navigation artifact must make check_entry exit 1. deps has no declared failure exit convention.'},'DECLARED_CONTRACT' if t=='check_entry' else 'CONDITIONAL_EXIT_POLICY',t!='check_entry')
    else:
        for a,cat in [('malformed','malformed_json'),('missing_fields','missing_required_fields'),('empty','empty_inputs'),('invalid_reference','invalid_references'),('partial','partial_results'),('unexpected_exception','unexpected_exceptions')]:
            add(t,a,cat,{'policy':'Independent downstream acquisition/manifest/result fault must not silently imply successful evidence verification. Preserve stage of failure, previous stdout, subprocess statuses and propagation.'},'CONDITIONAL_FAILURE_POLICY',True)
        add(t,'nonzero','nonzero_exit_codes',{'policy':'All baseline subprocesses forced to exit 23: preserve printed rc, inspect parent exit. No all-comparison success may be inferred from exit zero; exact parent exit policy is open.'} if t=='pr50_probes' else {'policy':'Unavailable Git must not create a trustworthy full pin or positive history; inspect diagnostic and native nonzero.'},'CONDITIONAL_EXIT_POLICY',True)
    if t in ['provenance','resilience_tests','mutation_check','pr50_probes']:
        for a in ['subprocess_oserror','subprocess_timeout','subprocess_rc128','subprocess_partial']:
            add(t,a,'subprocess_failures',{'policy':'OSError/timeout/nonzero/truncated successful stdout from dependency must not create historical agreement. Controlled unavailable status or exception are distinguishable; do not conflate child exit with tool success.'},'DECLARED_CONTRACT' if t=='provenance' else 'CONDITIONAL_FAILURE_POLICY',t!='provenance')
# Discriminating controls beyond generic malformed/error matrix.
add('provenance','valid_pin','control',{'local_agreement':'AGREE','historical_continuity':'ESTABLISHED','per_file':{'e.txt':{'local':'AGREE','history':'MATCH'}}},'INDEPENDENT_GIT_FIXTURE')
add('provenance','no_manifest','missing_dependencies',{'navigation':'NOT_FOUND','local_agreement':'NOT_ASSESSED','historical_continuity':'NOT_ASSESSED_NO_MANIFEST'},'DECLARED_CONTRACT')
add('provenance','missing_copy','partial_results',{'local_agreement':'FILE_MISSING','historical_continuity':'INCOMPLETE'},'DECLARED_CONTRACT')
add('provenance','wrong_pin','invalid_references',{'historical_continuity':'HISTORY_UNAVAILABLE'},'INDEPENDENT_GIT_FIXTURE')
add('deps','missing_node','invalid_references',{'footing':'UNRESOLVED','unresolved':['absent']},'DECLARED_CONTRACT')
add('resilience_tests','compare_partial','partial_results',{'result':[1, 'MISMATCH']},'INDEPENDENT_COMPARATOR_CONTROL')
add('resilience_tests','empty_compare','empty_inputs',{'policy':'Zero compared fields is vacuous agreement, not completeness; preserve count and main exit for an empty own expectation fixture.'},'CONDITIONAL_EXPECTATION_COMPLETENESS',True)
add('resilience_tests','empty_history','empty_inputs',{'policy':'Explicit history_state={} should be preserved rather than replaced if explicit empty mapping is valid; otherwise reject. Contract on empty argument is not explicit.'},'CONDITIONAL_ARGUMENT_PRESERVATION',True)
not_tested=[]
for t in TARGETS:
    not_tested.append({'target':t,'category':'Python3.8_runtime','outcome':'NOT_TESTED','reason':'No genuinely executable python3.8 found; no installation authorized. AST feature-version parsing is not runtime validation.'})
for t in ['anchors','reconstruct']:
    not_tested.append({'target':t,'category':'malformed_json','outcome':'NOT_TESTED','reason':'No native JSON input parser exists; callable malformed domain/reference tests substitute, not JSON coverage.'})
for t in ['anchors','reconstruct','check_entry','deps']:
    not_tested.append({'target':t,'category':'subprocess_failures','outcome':'NOT_TESTED','reason':'Target has no subprocess operation; missing stdlib/module and native nonzero/interrupt cases exercised instead.'})
exposures=[
 {'file':'WORK_ORDER.md','lines':'1-496','description':'Complete work order including comparison counts, correction IDs AR-01/03/11b/12 and zero corrected-mismatch claim.'},
 {'file':'experimental/anchor-provenance/anchors.py','lines':'10-19,48-126,128-165','description':'All built-in mathematical expectations, controls, invalidations and exit logic.'},
 {'file':'experimental/anchor-provenance/provenance.py','lines':'21-29','description':'Source-embedded correction narrative and AR-01 characterization.'},
 {'file':'experimental/anchor-provenance/mutation_check.py','lines':'6-9,22-36','description':'Native AR-02 mutation expected outcomes.'},
 {'file':'experimental/anchor-provenance/resilience_tests.py','lines':'9-20,29-32,71-76,109-128,141-226','description':'Built-in domain/constraints, cases, correction loader and comparison logic, not official fixture bytes.'},
 {'file':'experimental/anchor-provenance/pr50_probes.py','lines':'3-10,16-18,37-59','description':'Source-embedded historical-pin provenance claim and AR case labels/tamper mechanism.'},
 {'file':'experimental/anchor-provenance/anchor_register.json','lines':'35,64,99,131,158,189','description':'Compatibility grep exposed derivation_status strings claiming anchors.py rc0; not used as oracle.'},
 {'file':'experimental/instrument-dispatch/README.md','lines':'1,17-48,74-126,132','description':'Permitted implementation README embeds historical summaries, counts, correction descriptions and expected behavior; further limits blindness.'},
 {'file':'experimental/instrument-dispatch/contracts/register.json','lines':'5,8-39,41-270','description':'Permitted contract source embeds readings/expected_per_reading/chosen basis (C-01) and open statuses/questions for C-02..16.'},
 {'file':'experimental/instrument-dispatch/baseline_check.py','lines':'9-29,53-83','description':'Permitted dependency source exposes expected baseline/fix classifications and controls.'}
]
original={'investigator':'MANUS-12','frozen_sha':SHA,'created_at':datetime.datetime.now(datetime.timezone.utc).isoformat(),'independence':'Procedurally independent fixtures only; not blind, not statistically independent. No reviewer report/raw log/official AR fixture read. Expectations from declared contracts/math or clearly conditional policies, never observed outputs.','exposures':exposures,'cases':cases,'not_tested':not_tested,'limits':{'wall_seconds_per_case':12,'interrupt_checkpoint_seconds':2,'no_network':True,'stdlib_only_new_probes':True,'subject_repairs':False}}
p=BASE/'EXPECTATIONS_ORIGINAL.json'
with p.open('x') as f: json.dump(original,f,indent=2); f.write('\n')
h=hashlib.sha256(p.read_bytes()).hexdigest()
with (BASE/'EXPECTATIONS_FREEZE.json').open('x') as f: json.dump({'investigator':'MANUS-12','frozen_at':datetime.datetime.now(datetime.timezone.utc).isoformat(),'expectations_path':str(p),'sha256':h,'before_any_implementation_import_or_probe':True},f,indent=2); f.write('\n')
with (BASE/'EXPECTATIONS_CORRECTIONS.json').open('x') as f: json.dump({'corrections':[]},f,indent=2); f.write('\n')
syntax={}
for t in TARGETS:
    text=(SRC/(t+'.py')).read_text()
    try: ast.parse(text,filename=t+'.py',feature_version=(3,8)); syntax[t]='AST_PARSE_ACCEPTED_3_8_GRAMMAR_ONLY'
    except SyntaxError as e: syntax[t]=str(e)
(BASE/'raw/static_compatibility.json').write_text(json.dumps(syntax,indent=2)+'\n')
print(json.dumps({'freeze_sha256':h,'case_count':len(cases),'not_tested_count':len(not_tested)},indent=2))
