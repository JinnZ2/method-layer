#!/usr/bin/env python3
"""Unmodified copied provenance.py execution; stdout/stderr remain subject output.
Only Python stdlib. Reads one investigator-owned request. Records line/opcode
edges without claiming those imply semantic correctness. No remote commands.
Attempt01 adapter retained as run_subject_attempt01.py. The only correction
pre-enables opcode tracing before sys.settrace, independently self-checked.
"""
import dis
import importlib.util
import json
import pathlib
import resource
import runpy
import sys
from collections import Counter
sys.dont_write_bytecode = True
request = json.loads(pathlib.Path(sys.argv[1]).read_text())
target = str(pathlib.Path(request['source']).resolve())
trace_path = pathlib.Path(request['trace_path'])
resource.setrlimit(resource.RLIMIT_CPU, (15, 15))
resource.setrlimit(resource.RLIMIT_AS, (512 * 1024 * 1024, 512 * 1024 * 1024))
resource.setrlimit(resource.RLIMIT_FSIZE, (32 * 1024 * 1024, 32 * 1024 * 1024))
audit_events = []
def audit(event, args):
    if event.startswith('socket.') or event.startswith('urllib.'):
        audit_events.append({'event':event,'denied':True})
        raise RuntimeError('network disabled by MANUS-02 execution adapter')
    if event == 'subprocess.Popen':
        argv = args[1]
        allowed = isinstance(argv, (list, tuple)) and len(argv) >= 5 and argv[0] == 'git' and argv[1] == '-C' and argv[3] in ('cat-file', 'rev-parse', 'ls-tree')
        audit_events.append({'event':event,'argv':list(argv),'allowed_local_git':allowed})
        if not allowed:
            raise RuntimeError('only local Git object read commands allowed')
sys.addaudithook(audit)
lines = Counter()
line_arcs = Counter()
opcode_arcs = Counter()
functions = Counter()
last_line = {}
last_opcode = {}
code_by_key = {}
def trace(frame, event, arg):
    if frame.f_code.co_filename != target:
        return None
    code = frame.f_code
    key = '%s@%s' % (code.co_name, code.co_firstlineno)
    code_by_key[key] = code
    fid = id(frame)
    if event == 'call':
        functions[key] += 1
        frame.f_trace_opcodes = True
        last_line[fid] = -code.co_firstlineno
        last_opcode[fid] = -1
    elif event == 'line':
        line = frame.f_lineno
        lines[(key, line)] += 1
        line_arcs[(key, last_line.get(fid, -code.co_firstlineno), line)] += 1
        last_line[fid] = line
    elif event == 'opcode':
        off = frame.f_lasti
        opcode_arcs[(key, last_opcode.get(fid, -1), off)] += 1
        last_opcode[fid] = off
    elif event == 'return':
        line_arcs[(key, last_line.pop(fid, -code.co_firstlineno), -code.co_firstlineno)] += 1
        last_opcode.pop(fid, None)
    return trace
# Available CPython 3.12 emitted no opcode events with only per-call enabling.
# Both control arms now emit opcode events (raw/tracer_selfcheck.stdout).
sys._getframe().f_trace_opcodes = True
sys.settrace(trace)
try:
    if request['mode'] == 'cli':
        sys.argv = [target] + request['cli_args']
        runpy.run_path(target, run_name='__main__')
    else:
        spec = importlib.util.spec_from_file_location('manus02_isolated_provenance', target)
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        result = module.assess(**request['api_args'])
        print(json.dumps(result, indent=1, sort_keys=True))
finally:
    sys.settrace(None)
    branches = []
    for key, code in sorted(code_by_key.items()):
        instructions = list(dis.get_instructions(code))
        line = code.co_firstlineno
        for index, ins in enumerate(instructions):
            line = ins.positions.lineno or ins.starts_line or line
            conditional = ins.opname == 'FOR_ITER' or ('JUMP' in ins.opname and ('IF' in ins.opname))
            if conditional and index + 1 < len(instructions):
                fall = instructions[index + 1].offset
                jump = ins.argval
                branches.append({'function':key,'line':line,'offset':ins.offset,'opcode':ins.opname,'fallthrough':fall,'jump_target':jump,'fallthrough_hits':opcode_arcs[(key,ins.offset,fall)],'jump_hits':opcode_arcs[(key,ins.offset,jump)]})
    trace_path.write_text(json.dumps({'source':target,'functions':dict(functions),'lines':[{'function':k,'line':l,'hits':n} for (k,l),n in sorted(lines.items())],'line_arcs':[{'function':k,'from':a,'to':b,'hits':n} for (k,a,b),n in sorted(line_arcs.items())],'opcode_branches':branches,'opcode_arcs':[{'function':k,'from':a,'to':b,'hits':n} for (k,a,b),n in sorted(opcode_arcs.items())],'audit_events':audit_events,'limits':{'cpu_seconds':15,'address_space_bytes':512*1024*1024,'file_size_bytes':32*1024*1024}},indent=2)+'\n')
