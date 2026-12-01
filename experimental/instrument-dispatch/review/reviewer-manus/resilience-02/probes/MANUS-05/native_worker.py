#!/usr/bin/env python3
import sys
sys.dont_write_bytecode = True
import collections
import copy
import datetime
import dis
import hashlib
import importlib.util
import json
import os
from pathlib import Path
import platform
import resource
import socket

ROOT = Path(__file__).resolve().parents[1]

def denied(*args, **kwargs):
    raise RuntimeError('MANUS-05 synthetic-test network access denied')

socket.socket = denied
socket.create_connection = denied
socket.getaddrinfo = denied

def deny_audit(event, args):
    if event.startswith('socket.'):
        raise RuntimeError('MANUS-05 network audit denial: ' + event)

sys.addaudithook(deny_audit)
resource.setrlimit(resource.RLIMIT_CPU, (10, 10))
resource.setrlimit(resource.RLIMIT_AS, (512 * 1024 * 1024, 512 * 1024 * 1024))

cid = sys.argv[1]
subject_path = Path(sys.argv[2]).resolve()
cases = json.loads((ROOT / 'fixtures/cases.json').read_text())['cases']
case = next(item for item in cases if item['id'] == cid)
freeze = json.loads((ROOT / 'EXPECTATIONS_FREEZE.json').read_text())
original_hash = hashlib.sha256((ROOT / 'EXPECTATIONS_ORIGINAL.json').read_bytes()).hexdigest()
if original_hash != freeze['original_sha256']:
    raise RuntimeError('Frozen expectations hash mismatch')
if hashlib.sha256((ROOT / 'fixtures/cases.json').read_bytes()).hexdigest() != freeze['fixture_sha256']:
    raise RuntimeError('Frozen fixture hash mismatch')

# Subject adaptation has no import or call to the reference oracle.
def native_predicate(anchor):
    kind = anchor['relation']
    if kind == 'equal':
        key, target = anchor['variable'], anchor['value']
        return lambda state: state[key] == target
    if kind == 'square_equal':
        key, target = anchor['variable'], anchor['value']
        return lambda state: state[key] ** 2 == target
    if kind == 'implies_equal':
        premise, key, target = anchor['premise'], anchor['variable'], anchor['value']
        return lambda state: state[key] == target if state[premise] else True
    if kind == 'constant':
        target = bool(anchor['value'])
        return lambda state: target
    raise ValueError('Unknown native predicate kind')

predicate_calls = []
constraints = []
for anchor in case['anchors']:
    predicate = native_predicate(anchor)
    def wrapped(state, predicate=predicate, name=anchor['name']):
        result = predicate(state)
        predicate_calls.append({'anchor': name, 'state': dict(state), 'result': result})
        return result
    constraints.append((anchor['name'], anchor['reads'], wrapped))

line_counts = collections.Counter()
arcs = collections.Counter()
last_line = {}
snapshots = []
opcodes = collections.Counter()
instructions = {}

def trace(frame, event, arg):
    if frame.f_code.co_filename != str(subject_path):
        return trace
    key = id(frame)
    name = frame.f_code.co_name
    if event == 'call':
        frame.f_trace_opcodes = True
        last_line[key] = 'ENTRY'
    elif event == 'line':
        line = frame.f_lineno
        line_counts[(name, line)] += 1
        arcs[(name, str(last_line.get(key, 'ENTRY')), str(line))] += 1
        last_line[key] = line
        local = frame.f_locals
        if name == 'reconstruct' and line == 28:
            snapshots.append({'function': name, 'line': line, 'condition': 'not constraints', 'value': not local['constraints']})
        elif name == 'reconstruct' and line == 35:
            snapshots.append({'function': name, 'line': line, 'admissible_projection_count': len(local['adm'])})
        elif name == 'reconstruct' and line == 36:
            snapshots.append({'function': name, 'line': line, 'determination': local['det'], 'unresolved_region': local['unresolved']})
        elif name == 'closure' and line in (40, 42, 45):
            if line == 40:
                condition, value = 'history is None', local['history'] is None
            elif line == 42:
                condition, value = 'rec[admissible] is None', local['rec']['admissible'] is None
            else:
                condition, value = 'h in rec[admissible]', local['h'] in local['rec']['admissible']
            snapshots.append({'function': name, 'line': line, 'condition': condition, 'value': value})
    elif event == 'opcode':
        code = frame.f_code
        if code not in instructions:
            instructions[code] = {item.offset: item for item in dis.get_instructions(code)}
        instruction = instructions[code].get(frame.f_lasti)
        if instruction:
            opcodes[(name, frame.f_lineno, instruction.offset, instruction.opname)] += 1
    elif event == 'return':
        arcs[(name, str(last_line.get(key, 'ENTRY')), 'EXIT')] += 1
        last_line.pop(key, None)
    elif event == 'exception':
        snapshots.append({'function': name, 'line': frame.f_lineno, 'exception_type': arg[0].__name__, 'exception': str(arg[1])})
    return trace

start = datetime.datetime.now(datetime.timezone.utc).isoformat()
spec = importlib.util.spec_from_file_location('manus05_isolated_reconstruct', subject_path)
module = importlib.util.module_from_spec(spec)
sys.settrace(trace)
spec.loader.exec_module(module)
domains = copy.deepcopy(case['domains'])
input_before = copy.deepcopy(domains)
rec = module.reconstruct(domains, constraints)
rec_before = copy.deepcopy(rec)
closures = []
for index, history in enumerate(case['histories']):
    supplied = copy.deepcopy(history)
    before = copy.deepcopy(supplied)
    returned = module.closure(rec, supplied)
    closures.append({'index': index, 'history_supplied': history, 'actual': returned,
                     'history_unchanged': supplied == before,
                     'reconstruction_unchanged': rec == rec_before})
sys.settrace(None)
result = {
    'case_id': cid, 'started_at_utc': start,
    'finished_at_utc': datetime.datetime.now(datetime.timezone.utc).isoformat(),
    'subject_path': str(subject_path),
    'subject_sha256': hashlib.sha256(subject_path.read_bytes()).hexdigest(),
    'original_expectation_sha256': original_hash,
    'actual_reconstruct': rec, 'closures': closures,
    'domains_unchanged': domains == input_before,
    'predicate_calls': predicate_calls,
    'trace': {
        'line_counts': [{'function': key[0], 'line': key[1], 'count': value} for key, value in sorted(line_counts.items())],
        'arcs': [{'function': key[0], 'from': key[1], 'to': key[2], 'count': value} for key, value in sorted(arcs.items())],
        'condition_snapshots': snapshots,
        'opcode_counts': [{'function': key[0], 'line': key[1], 'offset': key[2], 'opname': key[3], 'count': value} for key, value in sorted(opcodes.items())],
        'scope_note': 'Python line arcs/opcode counts and actual condition snapshots are measured; they are not an exhaustive proof of semantic or arbitrary-input correctness.'
    },
    'environment': {'python': sys.version, 'python_executable': sys.executable,
                    'platform': platform.platform(), 'cwd': os.getcwd(),
                    'dont_write_bytecode': sys.dont_write_bytecode,
                    'PYTHONDONTWRITEBYTECODE': os.environ.get('PYTHONDONTWRITEBYTECODE'),
                    'network': 'Python socket replacement plus audit hook denies network; no synthetic probe network calls.',
                    'limits': {'CPU_seconds': 10, 'address_space_bytes': 512 * 1024 * 1024}}
}
print(json.dumps(result, indent=2, sort_keys=True))
