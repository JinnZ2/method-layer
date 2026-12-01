#!/usr/bin/env python3
"""Independent oracle: recursive Cartesian traversal over ALL declared variables.
No subject import, itertools, network, third-party packages, or observed-output oracle.
Relations are fixed mathematical fixture relations; domains have set semantics.
"""
import sys
sys.dont_write_bytecode = True


def relation_holds(anchor, state):
    kind = anchor['relation']
    if kind == 'equal':
        return state[anchor['variable']] == anchor['value']
    if kind == 'square_equal':
        value = state[anchor['variable']]
        return value * value == anchor['value']
    if kind == 'implies_equal':
        return (not state[anchor['premise']]) or state[anchor['variable']] == anchor['value']
    if kind == 'constant':
        return anchor['value']
    raise ValueError('Unknown fixture relation: ' + kind)


def unique_values(values):
    result = []
    for value in values:
        if value not in result:
            result.append(value)
    return result


def enumerate_reference(case):
    variables = sorted(case['domains'])
    result = []
    visited_leaves = 0

    def visit(index, state):
        nonlocal visited_leaves
        if index == len(variables):
            visited_leaves += 1
            accepted = True
            # Deliberately evaluate each relation, not the subject's all(generator).
            for anchor in case['anchors']:
                if not relation_holds(anchor, state):
                    accepted = False
            if accepted:
                result.append(dict(state))
            return
        variable = variables[index]
        for value in unique_values(case['domains'][variable]):
            state[variable] = value
            visit(index + 1, state)
        state.pop(variable, None)

    visit(0, {})
    if not result:
        determination = 'INCONSISTENT'
    elif not case['anchors']:
        determination = 'UNCONSTRAINED'
    elif len(result) == 1:
        determination = 'UNIQUE'
    else:
        determination = 'UNDERDETERMINED'
    constrained = sorted({variable for anchor in case['anchors'] for variable in anchor['reads']})
    return {
        'complete_admissible_states': result,
        'full_state_count': len(result),
        'determination_full_declared_domain': determination,
        'constrained_vars': constrained,
        'unresolved_region': [variable for variable in variables if variable not in constrained],
        'visited_leaves': visited_leaves,
        'scope': 'finite declared domain; not a claim about omitted states or all integers',
    }


def expected_closure(expected, history):
    if history is None:
        return {'status_full_state_membership': 'NO_HISTORY'}
    states = expected['complete_admissible_states']
    accepted = history in states
    return {
        'status_full_state_membership': 'CLOSURE_CONSISTENT' if accepted else 'CLOSURE_DISCREPANCY',
        'history': history,
        'is_complete_admissible_state': accepted,
        'differences_full_states': [
            {variable: [history.get(variable), state[variable]]
             for variable in state if history.get(variable) != state[variable]}
            for state in states
        ] if not accepted else [],
        'conditional_note': 'For no anchors, native NOT_COMPARABLE_UNCONSTRAINED is separately assessed, not forcibly treated as a failed membership comparison.'
    }
