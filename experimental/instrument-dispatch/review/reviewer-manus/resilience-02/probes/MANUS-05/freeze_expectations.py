#!/usr/bin/env python3
import sys
sys.dont_write_bytecode = True
import datetime
import hashlib
import json
from pathlib import Path
from reference import enumerate_reference, expected_closure

ROOT = Path(__file__).resolve().parents[1]
SHA = 'dbb7fbf4e576b0556e215f27c0a57ca7a714f050'

def equal(name, variable, value):
    return {'name': name, 'reads': [variable], 'relation': 'equal', 'variable': variable, 'value': value}

def square(name, variable, value):
    return {'name': name, 'reads': [variable], 'relation': 'square_equal', 'variable': variable, 'value': value}

def constant(name, value, reads=None):
    return {'name': name, 'reads': reads or [], 'relation': 'constant', 'value': value}

def implication(name, variable):
    return {'name': name, 'reads': ['p', variable], 'relation': 'implies_equal', 'premise': 'p', 'variable': variable, 'value': 1}

def case(cid, category, domains, anchors, derivation, histories, assumptions=None, unrestricted=None):
    return {'id': cid, 'category': category, 'domains': domains, 'anchors': anchors,
            'independent_derivation': derivation, 'histories': histories,
            'assumptions': assumptions or ['Finite domains are exhaustive for the finite claim.', 'Predicates are pure and reads metadata is accurate.', 'Values are compared with Python scalar equality.'],
            'unrestricted_mathematical_region': unrestricted}

CASES = [
    case('M05-C01', 'Unique solution', {'x': [0, 1, 2]}, [equal('x-is-one', 'x', 1)],
         'x=1 leaves exactly one declared state.', [None, {'x': 1}, {'x': 2}]),
    case('M05-C02', 'Multiple admissible solutions', {'x': [-1, 0, 1, 2]}, [square('unit-square', 'x', 1)],
         '(x-1)(x+1)=0; the declared integer domain contains both -1 and 1.', [{'x': -1}, {'x': 1}, {'x': 0}]),
    case('M05-C03', 'No admissible solution', {'x': [0, 1]}, [equal('outside-finite-domain', 'x', 2)],
         'No element of {0,1} equals 2. This is only finite-domain inconsistency.', [{'x': 0}]),
    case('M05-C04', 'Unconstrained variables', {'x': [0, 1], 'y': ['a', 'b']}, [],
         'The empty conjunction is true, leaving all four Cartesian states. UNCONSTRAINED denotes no anchors, not evidence of a unique state.', [None, {'x': 1, 'y': 'b'}, {'x': 9, 'y': 'b'}]),
    case('M05-C05', 'Partially constrained variables', {'x': [0, 1, 2], 'y': [10, 20, 30]}, [equal('x-is-one', 'x', 1)],
         'x=1, y arbitrary in {10,20,30}; three full states, one constrained projection. Full-state UNDERDETERMINED, not UNIQUE.', [{'x': 1, 'y': 10}, {'x': 1, 'y': 999}, {'x': 2, 'y': 20}]),
    case('M05-C06', 'Redundant anchors', {'x': [0, 1, 2], 'y': [0, 1]}, [equal('x-is-one-A', 'x', 1), equal('x-is-one-B', 'x', 1), equal('y-is-zero', 'y', 0)],
         'Repeating x=1 adds no constraint; conjunction leaves (x,y)=(1,0).', [{'x': 1, 'y': 0}, {'x': 1, 'y': 1}]),
    case('M05-C07', 'Contradictory anchors', {'x': [0, 1]}, [equal('x-is-zero', 'x', 0), equal('x-is-one', 'x', 1)],
         'x cannot equal both 0 and 1; contradiction is unconditional over integer or Boolean-valued x.', [{'x': 0}, {'x': 1}]),
    case('M05-C08', 'Shared assumptions', {'p': [False, True], 'x': [0, 1], 'y': [0, 1]}, [implication('p-implies-x-one', 'x'), implication('p-implies-y-one', 'y')],
         'For p=False both implications are vacuous, giving four (x,y) choices. For p=True, x=y=1. Five states; two anchors do not independently establish p.', [{'p': False, 'x': 0, 'y': 0}, {'p': True, 'x': 1, 'y': 1}, {'p': True, 'x': 0, 'y': 1}]),
    case('M05-C09', 'Incomplete search domains', {'x': [0, 1, 2]}, [square('unit-square', 'x', 1)],
         'The declared search finds x=1 only. Over integers x=-1 is also a solution, so finite UNIQUE is not unrestricted UNIQUE.', [{'x': 1}, {'x': -1}],
         assumptions=['Declared nonnegative bounds intentionally omit a mathematical solution.', 'Predicate is exact integer square equality.'], unrestricted={'domain': 'integers', 'complete_states': [{'x': -1}, {'x': 1}], 'determination': 'UNDERDETERMINED'}),
    case('M05-C10', 'Solutions outside declared enumeration bounds', {'x': [-2, -1, 0, 1, 2]}, [equal('x-is-three', 'x', 3)],
         'Search exhausts [-2,2] with no solution. The integer equation x=3 has exactly one solution outside these bounds; not proof of impossibility.', [{'x': 3}, {'x': 0}],
         assumptions=['Declared finite search bounds are not the entire integer domain.', 'Predicate is exact integer equality.'], unrestricted={'domain': 'integers', 'complete_states': [{'x': 3}], 'determination': 'UNIQUE'}),
    case('M05-C11', 'Expanded-domain control for C09', {'x': [-1, 0, 1, 2]}, [square('unit-square', 'x', 1)],
         'Adding -1 to the finite bounds restores both integer roots.', [{'x': -1}, {'x': 1}]),
    case('M05-C12', 'Expanded-domain control for C10', {'x': [-2, -1, 0, 1, 2, 3]}, [equal('x-is-three', 'x', 3)],
         'Adding 3 restores the unique solution to x=3.', [{'x': 3}]),
    case('M05-C13', 'Empty unconstrained domain with no anchors', {'x': []}, [],
         'An empty variable domain has no full assignments even when the conjunction has no anchors. Mathematical cardinality is zero: INCONSISTENT, not a nonempty unconstrained region.', [{'x': 0}],
         assumptions=['A finite domain may be empty; nonempty-domain precondition is not declared in reconstruct.py.']),
    case('M05-C14', 'Empty unresolved domain with active anchor', {'x': [0, 1], 'y': []}, [equal('x-is-one', 'x', 1)],
         'No y is available, so there is no full state even though the x projection equals 1.', [{'x': 1, 'y': None}],
         assumptions=['A finite domain may be empty; nonempty-domain precondition is not declared in reconstruct.py.']),
    case('M05-C15', 'Zero-read tautological anchor', {'x': [0, 1]}, [constant('truth', True)],
         'True reads no variable and excludes nothing. Both x states remain; adding a tautology must not turn full-state underdetermination into uniqueness.', [{'x': 0}, {'x': 7}]),
    case('M05-C16', 'Zero-read contradictory anchor', {'x': [0, 1]}, [constant('falsehood', False)],
         'False has no admissible state; INCONSISTENT even though no variable is read.', [{'x': 0}]),
    case('M05-C17', 'Domain duplicate representation', {'x': [1, 1]}, [equal('x-is-one', 'x', 1)],
         'A finite domain interpreted as a set contains only 1. Duplicate representation does not add a distinct state; mathematical uniqueness is conditional on set semantics.', [{'x': 1}],
         assumptions=['Finite domain has set semantics; whether callers must supply duplicate-free values is an open input contract.']),
    case('M05-C18', 'All-admissible-region retention', {'x': list(range(10)), 'y': list(range(10))}, [constant('tautology-reading-both', True, ['x', 'y'])],
         'A true relation leaves 10*10=100 full states. No selected representative may replace the full region.', [{'x': 9, 'y': 9}, {'x': 10, 'y': 0}]),
    case('M05-C19', 'Redundancy with partial constraint', {'x': [0, 1, 2], 'y': [10, 20, 30]}, [equal('x-is-one-A', 'x', 1), equal('x-is-one-B', 'x', 1)],
         'Redundant x anchors leave the same three full states as C05; repeated anchors do not constrain y.', [{'x': 1, 'y': 30}]),
    case('M05-C20', 'Shared assumption asserted control', {'p': [False, True], 'x': [0, 1], 'y': [0, 1]}, [implication('p-implies-x-one', 'x'), implication('p-implies-y-one', 'y'), equal('p-established', 'p', True)],
         'Explicitly adding p=True removes the four vacuous states, leaving (True,1,1). This demonstrates conditional narrowing, not independent support for p.', [{'p': True, 'x': 1, 'y': 1}, {'p': False, 'x': 0, 'y': 0}]),
]

expectations = []
for item in CASES:
    expected = enumerate_reference(item)
    expectations.append({'case_id': item['id'], 'category': item['category'],
                         'independent_derivation': item['independent_derivation'], 'assumptions': item['assumptions'],
                         'expected': expected,
                         'closure_expectations': [expected_closure(expected, history) for history in item['histories']],
                         'unrestricted_mathematical_region': item['unrestricted_mathematical_region']})

def create_once(path, value):
    with path.open('x', encoding='utf-8') as handle:
        json.dump(value, handle, indent=2, sort_keys=True)
        handle.write('\n')

created = datetime.datetime.now(datetime.timezone.utc).isoformat()
create_once(ROOT / 'fixtures/cases.json', {'cases': CASES})
original = {
    'investigator': 'MANUS-05', 'phase': 1, 'frozen_sha': SHA,
    'created_at_utc': created, 'before_any_subject_import_or_probe': True,
    'basis': ['WORK_ORDER.md section 9, lines 209-235', 'reconstruct.py declared full-state contract, lines 7-15', 'Cartesian-product mathematics, implication truth table and polynomial factorization'],
    'independence': 'Procedurally separate expectations, not blind/statistically independent. Full work order, frozen metadata, source, anchor register, and contract register already read. No reviewer report/raw result/official ar_expected fixture read.',
    'contract_readings': {
        'full_state': 'State means a dict over ALL declared variables (source lines 7-9). admissible means ALL satisfying full states (source lines 12). determination refers to cardinality of that region.',
        'projected_state': 'If admissible instead denotes constrained-variable projections, UNIQUE can mean a single projection with unresolved variables. Evaluate this conditional reading separately; full region then requires retained input domains.',
        'unconstrained': 'No anchors may be symbolically reported UNCONSTRAINED with admissible=None, provided this does not imply a nonempty region when a declared domain is empty.',
        'closure': 'Full-state membership requires checking all declared-domain coordinates; constrained projection consistency is weaker and must be distinguished.',
        'empty_domains': 'Empty finite domains are mathematically meaningful; rejecting them could be a separate input contract, not silently assumed.',
        'duplicate_domains': 'Reference treats domains as sets. Duplicate-free caller precondition is not specified; duplicated-input uniqueness is conditional.'
    },
    'pre_freeze_source_exposures': [
        {'file': 'experimental/anchor-provenance/reconstruct.py', 'lines': '3-20', 'exposure': 'Declared reconstruction/closure expectations and experimental status.'},
        {'file': 'experimental/anchor-provenance/reconstruct.py', 'lines': '24-50', 'exposure': 'Actual projection-based enumeration, UNCONSTRAINED special case, determination and closure classification logic inspected statically.'},
        {'file': 'experimental/anchor-provenance/anchor_register.json', 'lines': '2-3, 6-35, 38-64, 67-99, 102-131, 134-158, 161-189', 'exposure': 'Embedded reviewer-authored derivation statuses, grounding claims, invalidation outcomes/limitations and reconstructs/cannot_reconstruct claims. No official expectation fixture or reviewer result file opened.'},
        {'file': 'experimental/instrument-dispatch/contracts/register.json', 'lines': '5, 27-38, 69-71, 101-103, 133-135', 'exposure': 'Contract navigation source contains embedded expected-per-reading fields and reported observations/errata. Incidental source exposure declared; not independent runtime evidence and not used as oracle.'},
        {'file': 'WORK_ORDER.md', 'lines': '35-41, 261-274', 'exposure': 'Supplied comparison claim, correction IDs and zero corrected-mismatch statement already known.'},
        {'file': 'FROZEN_TARGET.json', 'lines': '1-1700', 'exposure': 'Frozen/acquisition metadata, withheld filenames, Git status/line-count metadata; no bytes of withheld files read.'}
    ],
    'cases': expectations,
    'limits': ['Only exact small finite scalar domains.', 'No unrestricted search execution; integer regions independently derived.', 'No assumptions about PR50 semantics established by these synthetic formulas.', 'No baseline execution or Phase2 reconciliation.']
}
create_once(ROOT / 'EXPECTATIONS_ORIGINAL.json', original)
digest = hashlib.sha256((ROOT / 'EXPECTATIONS_ORIGINAL.json').read_bytes()).hexdigest()
create_once(ROOT / 'EXPECTATIONS_FREEZE.json', {
    'investigator': 'MANUS-05', 'frozen_target_sha': SHA,
    'frozen_at_utc': datetime.datetime.now(datetime.timezone.utc).isoformat(),
    'original_path': str(ROOT / 'EXPECTATIONS_ORIGINAL.json'),
    'original_sha256': digest, 'subject_import_executed': False,
    'method': 'Exclusive file creation after independent reference enumeration; before all subject imports and runtime probes.',
    'fixture_sha256': hashlib.sha256((ROOT / 'fixtures/cases.json').read_bytes()).hexdigest(),
    'reference_sha256': hashlib.sha256((ROOT / 'probes/reference.py').read_bytes()).hexdigest()
})
create_once(ROOT / 'EXPECTATIONS_CORRECTIONS.json', {'investigator': 'MANUS-05', 'corrections': [], 'note': 'Original expectations never overwritten; conditional contract readings are already in the original record.'})
print(json.dumps({'freeze_sha256': digest, 'frozen_at_utc': created, 'case_count': len(CASES), 'subject_imports': 0}))
