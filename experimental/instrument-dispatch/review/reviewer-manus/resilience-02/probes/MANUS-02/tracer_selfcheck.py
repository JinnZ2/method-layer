#!/usr/bin/env python3
import json
import sys
from collections import Counter
sys.dont_write_bytecode=True

def control(flag):
    if flag:
        return 1
    return 2

results=[]
for preenable in (False,True):
    counts=Counter()
    def trace(frame,event,arg):
        if frame.f_code is control.__code__:
            counts[event]+=1
            frame.f_trace_opcodes=True
            return trace
        return None
    if preenable:
        sys._getframe().f_trace_opcodes=True
    sys.settrace(trace)
    returned=[control(True),control(False)]
    sys.settrace(None)
    results.append({'preenable_current_frame_before_settrace':preenable,'event_counts':dict(counts),'returned':returned,'independent_expected_return':[1,2],'independent_expected_opcode_count':'>0','opcode_measurement_usable':counts['opcode']>0})
print(json.dumps({'python':sys.version,'results':results},indent=2))
