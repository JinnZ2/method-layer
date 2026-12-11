#!/usr/bin/env python3
"""IR-04 independent, deterministic temporal checks; never writes inside clones.

No repository fixtures/selftests are called or copied. Expectations are review
oracles, NOT baseline output. --case NAME reproduces exactly one case.
A nonzero exit means a review-oracle discrepancy, not a harness failure.
"""
import argparse
import copy
import datetime
import hashlib
import json
import os
import platform
import subprocess
import sys
import traceback

sys.dont_write_bytecode = True
ROOT = '/home/ubuntu/independent_review'
ML = ROOT + '/method-layer'
SIM = ROOT + '/Simulators'
TARGET = '4d62424d0f8b81ecb02b55be6587334afcdcd784'
DEPENDENCY = 'b40dfdee8ee70310c62b712d8c2dc5c172c3f30e'
os.environ['SIMULATORS_PATH'] = SIM
os.environ['PYTHONDONTWRITEBYTECODE'] = '1'
sys.path.insert(0, ML + '/experimental/instrument-dispatch')
import revalidation as RV
import dispatcher as D
import registry as R
import locate as L
import envelope as E


def utc():
    return datetime.datetime.now(datetime.timezone.utc).isoformat()


def emit(label, obj):
    print(label + ' ' + json.dumps(obj, sort_keys=True, default=repr), flush=True)


def git(repo, *args):
    return subprocess.check_output(['git', '-C', repo, *args], text=True).strip()


def record():
    return {
        'assumption_id': 'IR-04-ventilation',
        'category': 'environmental_conditions',
        'original_formulation': 'The duct maintains cooling while inlet temperature is at most 42 C.',
        'calibration_interval': {'start': '2027-01-01', 'end': '2027-01-31'},
        'last_verified': {'date': '2027-01-10', 'conditions': {'inlet_C': 24}},
        'evidence': ['IR-04-independent-calibration'],
        'dependents': ['IR-04-heat-budget'],
        'expiry_conditions': [{'variable': 'inlet_C', 'op': '>', 'threshold': 42,
                               'basis': 'IR-04 declared operating ceiling'}],
    }


def observation(day='2027-01-20', value=31, grade='MEASURED_PRESENT'):
    return {'inlet_C': {'value': value, 'as_of': day, 'grade': grade,
                        'source': 'IR-04-independent-sensor'}}


def clock():
    # A separately authored clock: three days / unit coupling from Jan 17.
    return {
        'measured_on': '2027-01-17', 'measured_on_frame': 'iso_date',
        'neglected_term': {'name': 'duct obstruction', 'held_fixed': 'clear passage'},
        'time_constant': {'value': 3, 'units': 'days', 'basis': 'IR-04 synthetic timescale'},
        'rate_ceiling': {'value': 1000, 'units': 'per_year', 'basis': 'IR-04 synthetic rate'},
        'coupling': {'value': 1, 'units': '1', 'basis': 'IR-04 synthetic elasticity'},
    }


CASES = []


def add(name, why, expected, *, rec=None, obs=None, as_of='2027-01-20',
        exception=None, policy=False, native_due=None):
    CASES.append({'name': name, 'why': why, 'expected': expected,
                  'record': copy.deepcopy(record() if rec is None else rec),
                  'observations': copy.deepcopy(observation() if obs is None else obs),
                  'as_of': as_of, 'exception': exception, 'policy': policy,
                  'native_due': native_due})


# Before last verification: both favourable and adverse historical evidence
# must require checking, not silently retain or invalidate the assumption.
add('pre_verified_safe', 'Old noncrossing evidence requires revalidation.', RV.REQUIRES_REVALIDATION,
    obs=observation('2027-01-09', 31))
add('pre_verified_crossed', 'Old measured crossing cannot itself establish current invalidity.', RV.REQUIRES_REVALIDATION,
    obs=observation('2027-01-09', 47))
add('at_verified_safe', 'Equality at last verification counts as since verification.', RV.APPLICABLE,
    obs=observation('2027-01-10', 31))
add('at_verified_crossed', 'Equality at last verification can evidence a crossing.', RV.INVALIDATED,
    obs=observation('2027-01-10', 47))
add('within_interval_safe', 'Changed inlet, still below ceiling: applicable.', RV.APPLICABLE)
add('within_interval_crossed', 'Measured change past ceiling: invalidated.', RV.INVALIDATED,
    obs=observation(value=47))
add('at_threshold_safe', 'Expiry is >42, so equality is not a crossing.', RV.APPLICABLE,
    obs=observation(value=42))
add('future_safe', 'Future evidence cannot establish current applicability.', RV.UNRESOLVED,
    obs=observation('2027-01-21', 31))
add('future_crossed', 'Future crossing cannot invalidate as of Jan 20.', RV.UNRESOLVED,
    obs=observation('2027-01-21', 47))
add('unobserved_condition', 'No observation keeps condition unresolved.', RV.UNRESOLVED, obs={})
add('unmeasured_safe', 'Noncrossing unmeasured report cannot establish applicability.', RV.UNRESOLVED,
    obs=observation(grade='UNMEASURED'))
add('unmeasured_crossed', 'Unmeasured crossing requires checking, not invalidation.', RV.REQUIRES_REVALIDATION,
    obs=observation(value=47, grade='UNMEASURED'))
no_source = observation(value=47)
no_source['inlet_C'].pop('source')
add('crossed_without_source', 'Measured label without source cannot invalidate.', RV.REQUIRES_REVALIDATION, obs=no_source)

# Assessment after interval end: separate historical observation from renewed
# measured evidence; age alone must never invalidate.
add('expired_historical_safe', 'Historical safe reading predates calibration end.', RV.REQUIRES_REVALIDATION,
    as_of='2027-02-15')
add('expired_historical_crossed', 'Historical adverse reading needs revalidation after interval.', RV.REQUIRES_REVALIDATION,
    obs=observation(value=47), as_of='2027-02-15')
add('expired_fresh_safe', 'New measured reading after interval can retain an old assumption.', RV.APPLICABLE,
    obs=observation('2027-02-15', 31), as_of='2027-02-15')
add('expired_fresh_crossed', 'New measured crossing invalidates after interval.', RV.INVALIDATED,
    obs=observation('2027-02-15', 47), as_of='2027-02-15')
add('on_calibration_end', 'End day still lies in inclusive interval.', RV.APPLICABLE,
    obs=observation('2027-01-30'), as_of='2027-01-31')
add('at_calibration_end_after_expiry', 'Question: does equality with end count as fresh after expiry?', RV.APPLICABLE,
    obs=observation('2027-01-31'), as_of='2027-02-01', policy=True)

# A last verification after the original calibration end must not move the
# freshness threshold backwards; these are valid ISO dates, not malformed input.
late_verification = record()
late_verification['last_verified']['date'] = '2027-02-10'
add('later_verification_stale_safe', 'Observation before latest verification must require revalidation.', RV.REQUIRES_REVALIDATION,
    rec=late_verification, obs=observation('2027-02-05'), as_of='2027-02-15')
add('later_verification_stale_crossed', 'Pre-verification crossing must not invalidate current assumption.', RV.REQUIRES_REVALIDATION,
    rec=late_verification, obs=observation('2027-02-05', 47), as_of='2027-02-15')
add('later_verification_current_safe', 'After both calibration end and verification: applicable.', RV.APPLICABLE,
    rec=late_verification, obs=observation('2027-02-12'), as_of='2027-02-15')
add('later_verification_current_crossed', 'After both dates: crossing invalidates.', RV.INVALIDATED,
    rec=late_verification, obs=observation('2027-02-12', 47), as_of='2027-02-15')

# Required interval start must exist and parse; malformed chronology must not
# be represented as established applicability. Review allows refusal or UNRESOLVED.
for name, start in [('missing_calibration_start', None),
                    ('invalid_calibration_start', '2027-02-30'),
                    ('inverted_calibration_interval', '2027-02-01')]:
    malformed = record()
    if start is None:
        malformed['calibration_interval'].pop('start')
    else:
        malformed['calibration_interval']['start'] = start
    add(name, 'Temporal record is incomplete/invalid: refuse or expose unresolved chronology.',
        [RV.UNRESOLVED, 'EXCEPTION'], rec=malformed)
future_verification = record()
future_verification['last_verified']['date'] = '2027-02-20'
add('future_last_verification', 'Last verification after assessment cannot be accepted silently.',
    [RV.UNRESOLVED, 'EXCEPTION'], rec=future_verification,
    obs=observation('2027-02-15'), as_of='2027-02-15')

# Parse failure negative controls: no fabricated methodological verdict.
add('invalid_assessment_date', 'Impossible assessment date must fail explicitly.', 'EXCEPTION',
    as_of='2027-02-30', exception='ValueError')
add('missing_assessment_date', 'Missing assessment date must not acquire a default.', 'EXCEPTION',
    as_of=None, exception='TypeError')
bad_end = record()
bad_end['calibration_interval']['end'] = '2027-02-30'
add('invalid_calibration_end', 'Impossible end date must fail explicitly.', 'EXCEPTION', rec=bad_end, exception='ValueError')
no_end = record()
no_end['calibration_interval'].pop('end')
add('missing_calibration_end', 'Missing end must fail explicitly.', 'EXCEPTION', rec=no_end, exception='KeyError')
bad_verified = record()
bad_verified['last_verified']['date'] = '2027-02-30'
add('invalid_verification_date', 'Impossible verification date must fail explicitly.', 'EXCEPTION', rec=bad_verified, exception='ValueError')
add('invalid_observation_date', 'Impossible observation date must fail explicitly.', 'EXCEPTION',
    obs=observation('2027-02-30'), exception='ValueError')
no_ob_date = observation()
no_ob_date['inlet_C'].pop('as_of')
add('missing_observation_date', 'Observation needs its own date.', 'EXCEPTION', obs=no_ob_date, exception='KeyError')
leap = record()
leap['calibration_interval'] = {'start': '2028-02-01', 'end': '2028-03-01'}
leap['last_verified']['date'] = '2028-02-28'
add('valid_leap_day', 'Real leap day is accepted, avoiding blanket date refusal.', RV.APPLICABLE,
    rec=leap, obs=observation('2028-02-29'), as_of='2028-02-29')

# Temporal uncertainty must remain inspectable even when another measured
# condition independently establishes a stronger aggregate verdict.
multi = record()
multi['original_formulation'] = 'The duct maintains cooling at inlet <=42 C and humidity <=70 percent.'
multi['expiry_conditions'].append({'variable': 'humidity_pct', 'op': '>', 'threshold': 70,
                                   'basis': 'IR-04 independent humidity ceiling'})
for name, inlet, humidity, verdict in [
    ('mixed_current_safe_future_crossed', 31, 80, RV.UNRESOLVED),
    ('mixed_current_crossed_future_safe', 47, 50, RV.INVALIDATED)]:
    mixed_obs = observation(value=inlet)
    mixed_obs['humidity_pct'] = {'value': humidity, 'as_of': '2027-01-21',
                                 'grade': 'MEASURED_PRESENT', 'source': 'IR-04-hygrometer'}
    add(name, 'Future condition remains UNRESOLVED in per-condition output; current evidence decides separately.',
        verdict, rec=multi, obs=mixed_obs)
missing_verified = record()
missing_verified['last_verified'].pop('date')
add('missing_verification_date', 'Missing verification date must fail explicitly.', 'EXCEPTION',
    rec=missing_verified, exception='KeyError')

# Native clock integration. No substitute clock function or fixture is used.
for name, day, expected, due in [
    ('native_clock_before_due', '2027-01-19', RV.APPLICABLE, 'CURRENT'),
    ('native_clock_on_due', '2027-01-20', RV.APPLICABLE, 'DUE'),
    ('native_clock_after_due', '2027-01-21', RV.REQUIRES_REVALIDATION, 'DUE')]:
    with_clock = record()
    with_clock['clock'] = clock()
    add(name, 'Native three-day clock next_check is Jan 20; inspect exact due boundary.', expected,
        rec=with_clock, obs=observation(day), as_of=day,
        policy=(name == 'native_clock_on_due'), native_due=due)
underivable = record()
underivable['clock'] = clock()
underivable['clock']['time_constant'] = {'state': 'UNMEASURED', 'why': 'IR-04 no timescale measurement'}
add('native_clock_underivable', 'Question: unresolved clock retained visibly, while condition verdict is applicable.', RV.APPLICABLE,
    rec=underivable, policy=True)
invalid_anchor = record()
invalid_anchor['clock'] = clock()
invalid_anchor['clock']['measured_on'] = '2027-02-30'
add('native_clock_invalid_anchor', 'Question: native clock reports missing next_check; keep temporal uncertainty visible.', RV.APPLICABLE,
    rec=invalid_anchor, policy=True)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--case', help='Run one named case')
    args = parser.parse_args()
    selected = [c for c in CASES if args.case is None or c['name'] == args.case]
    if not selected:
        parser.error('Unknown case ' + repr(args.case))
    before = {ML: git(ML, 'status', '--porcelain'), SIM: git(SIM, 'status', '--porcelain')}
    assert git(ML, 'rev-parse', 'HEAD') == TARGET
    assert git(SIM, 'rev-parse', 'HEAD') == DEPENDENCY
    emit('ENVIRONMENT', {'utc_start': utc(), 'python': sys.version, 'platform': platform.platform(),
                         'cwd': os.getcwd(), 'SIMULATORS_PATH': os.environ['SIMULATORS_PATH'],
                         'PYTHONDONTWRITEBYTECODE': os.environ['PYTHONDONTWRITEBYTECODE'],
                         'dont_write_bytecode': sys.dont_write_bytecode, 'target': TARGET,
                         'dependency': DEPENDENCY, 'status_before': before,
                         'script_sha256': hashlib.sha256(open(__file__, 'rb').read()).hexdigest()})
    clock_mod = D._module('Simulators', 'claim-record/record.py')
    assert clock_mod is not None and not isinstance(clock_mod, Exception), repr(clock_mod)
    emit('NATIVE_DEPENDENCY', L.version_state('Simulators', 'claim-record/record.py',
                                             R.by_id()['ri05.claim_clock']['pin']))
    native_frames = clock_mod.frames.Registry.load()
    emit('NATIVE_FRAME_UNITS', native_frames.units())
    review_matches = 0
    dispatch_matches = 0
    exceptions = 0
    discrepancies = []
    for case in selected:
        emit('CASE_INPUT', case)
        direct = None
        error = None
        try:
            direct = RV.revalidate(copy.deepcopy(case['record']), copy.deepcopy(case['observations']),
                                   case['as_of'], clock_fn=clock_mod.derive_clock)
            emit('DIRECT_RESULT', {'name': case['name'], 'result': direct})
        except Exception as exc:
            exceptions += 1
            error = {'type': type(exc).__name__, 'message': str(exc)}
            emit('DIRECT_EXCEPTION', {'name': case['name'], 'error': error, 'traceback': traceback.format_exc()})
        event = {'event_id': 'IR-04/' + case['name'], 'type': 'INHERITED_ASSUMPTION',
                 'payload': {'record': copy.deepcopy(case['record']),
                             'observations': copy.deepcopy(case['observations'])}}
        if case['as_of'] is not None:
            event['payload']['as_of'] = case['as_of']
        dispatched = D.dispatch(event)
        emit('DISPATCH_RESULT', {'name': case['name'], 'result': dispatched})
        main_rec = next(r for r in dispatched['records'] if r['instrument_id'] == 'ri05.assumption_revalidation')
        envs = [e for e in dispatched['envelopes'] if e['instrument_id'] == 'ri05.assumption_revalidation']
        if direct is not None:
            actual = direct['verdict']
            same = (main_rec['status'] == 'EXECUTED' and len(envs) == 1
                    and E.canonical(envs[0]['native_output']) == E.canonical(direct)
                    and envs[0]['assessment_outcome'] == actual)
        else:
            actual = 'EXCEPTION'
            if case['as_of'] is None:
                same = main_rec['status'] == 'NOT_EXECUTED:INSUFFICIENT_INPUT' and not envs
            else:
                same = (main_rec['status'] == 'EXECUTION_FAILED' and len(envs) == 1
                        and envs[0]['assessment_outcome'] is None and envs[0]['finding'] is None)
        expected = case['expected']
        matches = actual in expected if isinstance(expected, list) else actual == expected
        if case['exception'] is not None:
            matches = matches and error is not None and error['type'] == case['exception']
        review_matches += int(matches)
        dispatch_matches += int(same)
        if not matches:
            discrepancies.append(case['name'])
        emit('CASE_CHECK', {'name': case['name'], 'expected': expected, 'actual': actual,
                            'review_oracle_matches': matches, 'dispatch_matches_direct_or_failure': same,
                            'it_ran': main_rec['status'], 'it_detected': actual,
                            'temporal_policy_question': case['policy']})
        if case['native_due']:
            full = clock_mod.Registry({'IR-04-native-clock': {'clock': copy.deepcopy(case['record']['clock'])}}, native_frames)
            due_rows = full.due(case['as_of'], 'days')
            emit('NATIVE_DUE', {'name': case['name'], 'rows': due_rows, 'expected_state': case['native_due'],
                                'matches': due_rows[0][-1] == case['native_due']})
    after = {ML: git(ML, 'status', '--porcelain'), SIM: git(SIM, 'status', '--porcelain')}
    assert after == before, 'Repository status changed'
    emit('SUMMARY', {'cases': len(selected), 'review_matches': review_matches,
                     'review_discrepancies': discrepancies, 'direct_exceptions': exceptions,
                     'dispatch_boundary_matches': dispatch_matches, 'status_after': after,
                     'utc_end': utc(), 'baseline_executed': False})
    return 0 if review_matches == len(selected) and dispatch_matches == len(selected) else 1


if __name__ == '__main__':
    sys.exit(main())
