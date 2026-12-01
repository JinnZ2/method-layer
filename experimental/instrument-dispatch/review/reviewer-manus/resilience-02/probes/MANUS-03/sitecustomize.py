"""Audit-only Python startup instrumentation; subject source remains unchanged."""
import atexit
import json
import os
import resource
import sys
import time
sys.dont_write_bytecode = True
resource.setrlimit(resource.RLIMIT_CPU, (10, 10))
resource.setrlimit(resource.RLIMIT_AS, (512 * 1024 * 1024, 512 * 1024 * 1024))
network_attempts = []
def deny_network(event, args):
    if event.startswith('socket.') or event in ('urllib.Request', 'http.client.connect'):
        network_attempts.append(event)
        raise PermissionError('MANUS-03 synthetic probes prohibit network')
sys.addaudithook(deny_network)
target = os.environ.get('MANUS_TRACE_TARGET')
trace_path = os.environ.get('MANUS_TRACE_OUTPUT')
lines = set()
arcs = set()
previous = {}
started = time.time()
def trace(frame, event, arg):
    if target and frame.f_code.co_filename == target:
        key = id(frame)
        if event == 'call':
            previous[key] = -1
        elif event == 'line':
            line = frame.f_lineno
            lines.add(line)
            arcs.add((previous.get(key, -1), line))
            previous[key] = line
        elif event == 'return':
            arcs.add((previous.get(key, -1), -1))
            previous.pop(key, None)
    return trace
if trace_path:
    sys.settrace(trace)
    @atexit.register
    def finish():
        sys.settrace(None)
        with open(trace_path, 'w') as f:
            json.dump({'target':target,'lines':sorted(lines),'arcs':[list(a) for a in sorted(arcs)],'network_attempts_denied':network_attempts,'elapsed_seconds':time.time()-started,'sys_dont_write_bytecode':sys.dont_write_bytecode,'limits':{'cpu_seconds':10,'address_space_bytes':512*1024*1024}},f,indent=2)
            f.write('\n')
