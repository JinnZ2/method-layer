#!/usr/bin/env python3
import importlib.util
import json
import pathlib
import socket
import sys
sys.dont_write_bytecode = True
mode = sys.argv[1]
if mode == 'network_control':
    out = {}
    for name, op in [('socket_creation', lambda: socket.socket()), ('dns_entry', lambda: socket.getaddrinfo('offline.invalid', 443))]:
        try:
            op()
            out[name] = 'UNEXPECTEDLY_ALLOWED'
        except PermissionError as e:
            out[name] = {'denied': True, 'type': type(e).__name__, 'message': str(e)}
    print(json.dumps(out, sort_keys=True))
    sys.exit(0 if all(isinstance(x, dict) and x['denied'] for x in out.values()) else 1)
root = pathlib.Path(sys.argv[2])
p = root / 'experimental/anchor-provenance/reconstruct.py'
spec = importlib.util.spec_from_file_location('manus09_subject_reconstruct', p)
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)
rec = m.reconstruct({'x': [0, 1, 2], 'y': [0, 1, 2]}, [('sum_two', ['x', 'y'], lambda s: s['x'] + s['y'] == 2)])
print(json.dumps({'reconstruction': rec, 'closure': m.closure(rec, None)}, sort_keys=True))
