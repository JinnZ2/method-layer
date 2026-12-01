#!/usr/bin/env python3
"""Independent reference, based on declared Boolean logic, not subject observations.
No subject import or execution occurs here. Bit-mask Cartesian enumeration is
intentionally separate from subject itertools.product enumeration.
"""
import sys
sys.dont_write_bytecode = True
import json
import hashlib
import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BOOL = [False, True]
DOMAINS = {
 'CA-01': dict(performed=BOOL, sensitive=BOOL, negative=BOOL, present=BOOL, sep_absence=BOOL),
 'CA-02': dict(same_label=BOOL, same_origin=BOOL, established_shared=BOOL),
 'CA-03': dict(v=[0,1,2,3], a=[0,1,2,3], offset=[0]),
 'CA-04': dict(up_measured=BOOL, up_record=BOOL, down_failed=BOOL),
 'CA-05': dict(out=['bad','expected','other','none']),
 'CA-06': dict(declared=BOOL, exists=BOOL, retrieved=BOOL, scope_match=BOOL, applicable=BOOL, criteria_met=BOOL, sufficient=BOOL),
}

def cartesian(dom):
    keys = sorted(dom)
    size = 1
    for k in keys: size *= len(dom[k])
    for number in range(size):
        n = number
        w = {}
        for k in reversed(keys):
            w[k] = dom[k][n % len(dom[k])]
            n //= len(dom[k])
        yield {k:w[k] for k in keys}

# Derived forbidden combinations / truth tables; no call to subject axioms.
def admissible(cid, w):
    if cid == 'CA-01':
        forbidden = (w['negative'] and not w['performed']) or (w['performed'] and w['sensitive'] and w['present'] and w['negative']) or (w['sep_absence'] and w['present'])
        return not forbidden
    if cid == 'CA-02': return not (w['established_shared'] and not w['same_origin'])
    if cid == 'CA-03': return w['v'] <= w['a']
    if cid == 'CA-04': return not (w['up_record'] and not w['up_measured'])
    if cid == 'CA-05': return True
    if cid == 'CA-06':
        if w['retrieved'] and not w['exists']: return False
        app = {(False,False):False,(False,True):False,(True,False):False,(True,True):True}[(w['exists'],w['scope_match'])]
        suff = {(False,False):False,(False,True):False,(True,False):False,(True,True):True}[(app,w['criteria_met'])]
        return w['applicable'] == app and w['sufficient'] == suff
    raise ValueError(cid)

FIXTURES = {
 'CA-01': [('unperformed_absence', lambda w:not w['performed'],lambda w:not w['present']),('negative_unknown_sensitivity',lambda w:w['performed'] and w['negative'],lambda w:not w['present']),('perfect_sensitive_negative',lambda w:w['performed'] and w['sensitive'] and w['negative'],lambda w:not w['present']),('separate_truthful_absence',lambda w:w['sep_absence'],lambda w:not w['present'])],
 'CA-02': [('equal_label_origin',lambda w:w['same_label'],lambda w:w['same_origin']),('unequal_label_origin',lambda w:not w['same_label'],lambda w:not w['same_origin']),('truthful_shared_origin',lambda w:w['established_shared'],lambda w:w['same_origin'])],
 'CA-03': [('future_2_1',lambda w:(w['v'],w['a'])==(2,1),None),('equal_1_1',lambda w:(w['v'],w['a'])==(1,1),None),('earlier_0_3',lambda w:(w['v'],w['a'])==(0,3),None)],
 'CA-04': [('downstream_failure_no_measurement',lambda w:w['down_failed'],lambda w:not w['up_measured']),('failure_truthful_upstream_record',lambda w:w['down_failed'] and w['up_record'],lambda w:w['up_measured'])],
 'CA-05': [('not_bad_expected',lambda w:w['out']!='bad',lambda w:w['out']=='expected'),('expected_identity',lambda w:w['out']=='expected',lambda w:w['out']=='expected')],
 'CA-06': [('declaration_existence',lambda w:w['declared'],lambda w:w['exists']),('declaration_sufficiency',lambda w:w['declared'],lambda w:w['sufficient']),('retrieval_existence',lambda w:w['retrieved'],lambda w:w['exists']),('retrieval_applicability',lambda w:w['retrieved'],lambda w:w['applicable']),('retrieval_scope_criteria_sufficiency',lambda w:w['retrieved'] and w['scope_match'] and w['criteria_met'],lambda w:w['sufficient'])],
}
CONTROLS = {
 'CA-01':lambda w:not w['performed'] and not w['present'],
 'CA-02':lambda w:w['same_label'] and w['same_origin'],
 'CA-03':lambda w:w['v']<w['a'],
 'CA-04':lambda w:w['down_failed'] and not w['up_measured'],
 'CA-05':lambda w:w['out']=='expected',
 'CA-06':lambda w:w['declared'] and w['sufficient'],
}

def reference_rule(ws,p,c):
    witnesses = [w for w in ws if p(w)]
    if c is None: return ('ADMITTED' if witnesses else 'EXCLUDED'), witnesses
    countermodels = [w for w in witnesses if not c(w)]
    return ('UNSOUND' if countermodels else 'SOUND'), countermodels

DETAILS = {
 'CA-01': {
  'relationship':'Not performed does not entail absent; negative implies absent only with a perfectly non-missing run or separately truthful absence evidence.',
  'premises':['No negative result without execution.','Perfect sensitivity excludes false negatives for the modeled target.','Separate absence evidence is truthful.'],
  'derivation':'A world with performed=False,negative=False,present=True,sensitive=False,sep_absence=False is admissible. Perfect-sensitive negative and present would violate the second axiom, so absence follows by contradiction.',
  'boundary':'The sensitivity variable encodes zero false negatives, not a measured probability or detection floor. Absence with no run remains possible.',
  'known_answer':{'performed':False,'negative':False,'present':True,'sensitive':False,'sep_absence':False},
  'invalidation':'Adding not-performed => absent removes the countermodels by assumption. It is not evidence that a closed world applies.',
  'limits':['Boolean target; no intensity or probability.','False-negative runs and forged separate evidence are excluded by axioms.','Cannot establish target presence or real-world sensitivity.'],
  'dependence_on_subject':'Reference theorem needs no PR50 import; PR50 mapping depends on C-03/C-04 and truthful records.'},
 'CA-02': {
  'relationship':'Equal labels do not entail equal origins in a label scheme allowing reuse; unequal labels do not entail unequal origins if aliasing is possible.',
  'premises':['Established shared origin is truthful.','No linkage between label equality and origin equality in base model.'],
  'derivation':'same_label=True,same_origin=False,established_shared=False is a countermodel. Conversely label inequality and origin equality is admissible.',
  'boundary':'Injectivity forbids equal labels across distinct origins, but does not forbid different labels for the same origin. Source invalidation equality is stronger than injectivity alone.',
  'known_answer':{'same_label':True,'same_origin':False,'established_shared':False},
  'invalidation':'An injective origin-to-label identity condition same_label => same_origin suffices for the first rule. Source biconditional additionally removes aliasing.',
  'limits':['No registry collision, hashing, or provenance operation is executed.','Origin truthfulness is assumed, not verified.'],
  'dependence_on_subject':'Reuse/aliasing in PR50 and origin interpretation remain C-05 questions.'},
 'CA-03': {
  'relationship':'For exact comparable timestamps with verified-before-assessment requirement, v <= a; future v is incompatible.',
  'premises':['Exact timestamps on a common clock.','Claim already completed imposes v <= a.'],
  'derivation':'For each a in 0..3 admissible v are 0..a. (2,1) violates ordering; (1,1) is boundary equality; (0,3) is earlier. This is a consistency test of an assumed order, not derivation of the physical premise.',
  'boundary':'Equality only concerns exact instants; date intervals may overlap without identifying order. Offset d permits compatibility iff v+d<=a for some allowed d.',
  'known_answer':{'v':2,'a':1,'offset':0},
  'invalidation':'Offsets {-1,0,1} admit (2,1) with -1; they still exclude (3,0). Unknown bounded offsets do not erase all temporal constraints.',
  'limits':['No time parsing, calibration, causality measurement or timezone validation.','Future times are excluded by the axiom being checked.','Tick range is finite; unrestricted order follows from declared inequality, not enumeration.'],
  'dependence_on_subject':'Clock comparability and C-08 remain open; no PR50 timestamp correspondence established.'},
 'CA-04': {
  'relationship':'Downstream failure does not imply an upstream measurement never occurred.',
  'premises':['Retrieved upstream record truthfully implies measured.','Base model does not link downstream failure and upstream measurement.'],
  'derivation':'down_failed=True,up_measured=True,up_record=False is an admissible countermodel. Truthful record entails measured even with failure. A failure with no measurement remains possible in base model.',
  'boundary':'A pipeline allowing failure only after measurement strengthens evidence for measurement, so cannot invalidate failure does not entail not measured.',
  'known_answer':{'down_failed':True,'up_measured':True,'up_record':False},
  'invalidation':'The source proposed failure=>measured changes to the opposite conclusion. It leaves failure=>not measured UNSOUND and therefore does NOT invalidate the stated non-inference. Failure=>not measured would invalidate it, if nonvacuously supported.',
  'limits':['No pipeline execution or record loss simulation.','Record authenticity and CA-06 support assumed.'],
  'dependence_on_subject':'C-03 meanings, real dependency paths and record integrity are unestablished.'},
 'CA-05': {
  'relationship':'Elimination of bad output does not imply the expected output when other or no-output states are possible.',
  'premises':['Output categories bad and expected are distinct.','At least one alternative outside bad and expected is admissible.'],
  'derivation':'out=other and out=none satisfy not-bad but not-expected. If only bad/expected remain, the non-bad set is exactly {expected}.',
  'boundary':'A third distinct admissible category suffices; identity of observed expected output is tautological. If no outputs are admissible, logical implication is vacuous.',
  'known_answer':{'out':'none'},
  'invalidation':'Restrict admissible output space to {bad,expected}.',
  'limits':['Correctness of expected category is assumed, not established.','No comparator, regression or NOT_EXECUTED mapping is tested.'],
  'dependence_on_subject':'C-02 and independent correctness specification are required for PR50 application.'},
 'CA-06': {
  'relationship':'Declaration alone entails neither existence, applicability nor sufficiency; verified retrieval entails existence, with scope/criteria additionally required by model definitions.',
  'premises':['Retrieved is interpreted as genuinely retrieved and verified.','Applicable is defined as exists AND scope_match.','Sufficient is defined as applicable AND criteria_met.','Declaration does not constrain truth.'],
  'derivation':'declared=True with exists=False/retrieved=False/applicable=False/sufficient=False is admissible. Also exists=True,retrieved=True,scope_match=False yields not-applicable/not-sufficient. Truth table substitution proves retrieved+scope+criteria=>sufficient.',
  'boundary':'Audited declarations imply existence only; even declared+retrieved+exists may have no scope match or criteria. Applicability/sufficiency biconditionals assert completeness of criteria rather than merely necessary conditions.',
  'known_answer':{'declared':True,'exists':False,'retrieved':False,'scope_match':False,'applicable':False,'criteria_met':False,'sufficient':False},
  'invalidation':'declared=>retrieved makes declared=>exists SOUND, but declared=>applicable and declared=>sufficient remain UNSOUND.',
  'limits':['No bytes, hashes, signatures, custody, scope judgments or sufficiency criteria are evaluated.','Forged retrieval/truth assertions are excluded semantically.','C-12 does not establish actual sufficiency.'],
  'dependence_on_subject':'No PR50 evidence grounding; C-12 and validated record semantics are unresolved.'},
}

EXTENSIONS = [
 {'id':'CA01-FALSE-NEGATIVE','anchor':'CA-01','expected':'ADMITTED','description':'Remove perfect sensitivity axiom; performed+sensitive+negative+present countermodel becomes admitted.'},
 {'id':'CA01-UNTRUTHFUL-SEPARATE','anchor':'CA-01','expected':'ADMITTED','description':'Remove truthful separate absence axiom; sep_absence+present becomes admitted.'},
 {'id':'CA02-INJECTIVITY-ONLY','anchor':'CA-02','expected':'SOUND','description':'Add same_label=>same_origin only. Equal-label rule sound but unequal labels with same origin remain admissible.'},
 {'id':'CA03-BOUNDED-OFFSET','anchor':'CA-03','expected':'EXCLUDED','description':'Offsets {-1,0,1} cannot admit v=3,a=0.'},
 {'id':'CA03-DATE-INTERVAL','anchor':'CA-03','expected':'UNRESOLVED','description':'Equal date interval [0,1] permits v=.75,a=.25 and v=.25,a=.75; observed date equality does not identify instant ordering.'},
 {'id':'CA04-INVALIDATION-ORIGINAL-RULE','anchor':'CA-04','expected':'UNSOUND','description':'With source failure=>measured axiom, failure=>not measured remains UNSOUND.'},
 {'id':'CA04-GENUINE-INVALIDATION','anchor':'CA-04','expected':'SOUND','description':'Alternative axiom failure=>not measured makes original forbidden inference SOUND with nonempty premise.'},
 {'id':'CA06-AUDITED-APPLICABILITY','anchor':'CA-06','expected':'UNSOUND','description':'Audited declarations still do not establish scope applicability.'},
 {'id':'CA06-AUDITED-SUFFICIENCY','anchor':'CA-06','expected':'UNSOUND','description':'Audited declarations still do not establish sufficiency.'},
 {'id':'CA06-NECESSARY-NOT-SUFFICIENT','anchor':'CA-06','expected':'UNSOUND','description':'If existence/scope and applicability/criteria are necessary, not complete definitions, retrieved+scope+criteria need not entail sufficient.'},
]
CORE = [
 {'id':'CORE-EMPTY-DOMAIN','expected':['SOUND',False],'description':'No worlds when one variable has empty domain: rule sound vacuously, consistency false; not empirical support.'},
 {'id':'CORE-EMPTY-VOCABULARY','expected':['UNSOUND',True],'description':'Empty vocabulary yields one world {}, allowing true=>false counterexample.'},
 {'id':'CORE-INCONSISTENT-AXIOMS','expected':['SOUND',False],'description':'Contradictory axioms yield no worlds: logical soundness vacuous.'},
 {'id':'RUN-QUIET','expected':0,'description':'Nonmutated native fixtures agree conditionally with independent truth tables.'},
 {'id':'RUN-FIXTURE-FAILURE','expected':1,'description':'Isolated synthetic injected fixture True=>False with expectation SOUND makes run report not derived.'},
 {'id':'RUN-CONTROL-FAILURE','expected':1,'description':'Isolated impossible must-accept control makes run report not derived.'},
 {'id':'RUN-INVALIDATION-FAILURE','expected':1,'description':'Isolated replacement of CA-05 invalidation by unchanged four-state domain makes run report not derived.'},
 {'id':'NATIVE-CLI','expected':0,'description':'Unmodified anchor CLI exits zero when its finite fixture checks match.'},
]

def freeze():
    anchors = []
    for cid, dom in DOMAINS.items():
        all_worlds = list(cartesian(dom))
        ws = [w for w in all_worlds if admissible(cid,w)]
        fixtures = []
        for i,(name,p,c) in enumerate(FIXTURES[cid],1):
            expected, evidence = reference_rule(ws,p,c)
            fixtures.append(dict(id=f'{cid}-FIX-{i:02d}',name=name,expected=expected,reference_evidence=evidence,premise_world_count=sum(bool(p(w)) for w in ws)))
        ctrl = [w for w in ws if CONTROLS[cid](w)]
        anchors.append(dict(id=cid,domains=dom,cartesian_count=len(all_worlds),admissible_count=len(ws),admissible_worlds=ws,fixtures=fixtures,must_accept=dict(expected=bool(ctrl),witnesses=ctrl),source_invalidation_expected='ADMITTED' if cid=='CA-03' else 'SOUND',**DETAILS[cid]))
    original = dict(investigator='MANUS-04',phase=1,frozen_sha='dbb7fbf4e576b0556e215f27c0a57ca7a714f050',created_at=datetime.datetime.now(datetime.timezone.utc).isoformat(),method='Independent mixed-radix truth table + forbidden combinations, from declared contracts/math; no subject runtime used. Source fixtures exposed before freeze; not blind.',anchors=anchors,extension_cases=EXTENSIONS,core_cases=CORE,full_domain_tests='Compare entire world sets; test consistency and true=>false singleton premise for EVERY Cartesian world. This covers the finite vocabulary, not unrestricted semantics.',untested=['PR50 runtime correspondence','Real evidence authenticity/sufficiency','Physical clocks, stochastic detection and actual provenance','Python 3.8 unavailable','Phase2 reconciliation prohibited'],exposures=[{'file':'WORK_ORDER.md','lines':'1-496','detail':'All supplied comparison counts, correction IDs and zero-corrected-mismatch claim.'},{'file':'INDEPENDENCE_PLAN.md','lines':'1-25','detail':'Prior exposure and phase boundaries.'},{'file':'FROZEN_TARGET.json','lines':'1-1700','detail':'Metadata and withheld filenames/counts, not file content.'},{'file':'experimental/anchor-provenance/anchors.py','lines':'10-19,48-126,132-165','detail':'All embedded fixture expected classifications, controls, invalidation expected statuses, and derivation logic.'},{'file':'experimental/anchor-provenance/anchor_register.json','lines':'2-3,24-35,54-64,88-99,121-131,148-158,179-189','detail':'Declared grounding and derivation claims embedded in allowed source register; not treated as evidence.'},{'file':'experimental/instrument-dispatch/contracts/register.json','lines':'5,8-39,57-71,89-103,121-135,138-150,198-210','detail':'Allowed contract source includes reviewer identifiers and embedded settlement/errata claims at 35-38,70,102,134. These were exposed incidentally and are not used as probe or finding authority.'},{'file':'experimental/instrument-dispatch/WORK_ORDER.md','lines':'1-165','detail':'Original PR50 requirements; no six-anchor section in this source work order.'}])
    dest=ROOT/'EXPECTATIONS_ORIGINAL.json'
    with dest.open('x') as f: json.dump(original,f,indent=2); f.write('\n')
    digest=hashlib.sha256(dest.read_bytes()).hexdigest()
    record=dict(investigator='MANUS-04',frozen_at=datetime.datetime.now(datetime.timezone.utc).isoformat(),expectations_path=str(dest),sha256=digest,subject_import_or_runtime_before_freeze=False,original_must_not_be_overwritten=True)
    with (ROOT/'EXPECTATIONS_FREEZE.json').open('x') as f: json.dump(record,f,indent=2); f.write('\n')
    with (ROOT/'EXPECTATIONS_CORRECTIONS.json').open('x') as f: json.dump({'corrections':[],'note':'No post-runtime expectation correction; originals retained.'},f,indent=2); f.write('\n')
    print(json.dumps(dict(freeze=record,admissible_counts={a['id']:a['admissible_count'] for a in anchors},fixture_count=sum(len(a['fixtures']) for a in anchors)),indent=2))

if __name__=='__main__': freeze()
