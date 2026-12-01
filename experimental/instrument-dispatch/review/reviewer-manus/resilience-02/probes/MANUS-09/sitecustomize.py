"""Investigator instrumentation: deny network and trace subject source, including children."""
import atexit
import json
import os
import pathlib
import socket
import sys

sys.dont_write_bytecode = True
BASE = pathlib.Path('/home/ubuntu/method-layer-resilience-02/phase1/MANUS-09')
if os.environ.get('MANUS09_GUARD') == '1':
    def deny(*args, **kwargs):
        raise PermissionError('MANUS-09: network operation denied by investigator guard')
    socket.socket = deny
    socket.create_connection = deny
    socket.getaddrinfo = deny

prefix = os.environ.get('MANUS09_TRACE_PREFIX')
counts = {}
arcs = {}
previous = {}
def trace(frame, event, arg):
    fn = frame.f_code.co_filename
    markers = ('experimental/anchor-provenance/', 'experimental/instrument-dispatch/', 'premise-traceability/')
    match = next((m for m in markers if m in fn), None)
    if match and str(BASE) in fn and fn.endswith('.py'):
        rel = fn[fn.index(match):]
        if event == 'line':
            key = '%s:%d' % (rel, frame.f_lineno)
            counts[key] = counts.get(key, 0) + 1
            old = previous.get(id(frame))
            if old is not None:
                k = '%s:%d>%d' % (rel, old, frame.f_lineno)
                arcs[k] = arcs.get(k, 0) + 1
            previous[id(frame)] = frame.f_lineno
        elif event == 'return':
            previous.pop(id(frame), None)
        return trace
    return None
if prefix:
    sys.settrace(trace)
    def save():
        sys.settrace(None)
        p = pathlib.Path('%s.%d.json' % (prefix, os.getpid()))
        p.write_text(json.dumps({'pid': os.getpid(), 'argv': sys.argv, 'line_counts': counts, 'arcs': arcs}, sort_keys=True) + '\n')
    atexit.register(save)
