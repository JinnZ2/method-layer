#!/usr/bin/env python3
"""Equivalent to the original inline diagnostic preserved in raw/trace_diagnostic.stdout.
No subject implementation is imported or probed by this diagnostic.
"""
import sys
sys.dont_write_bytecode=True
import collections
c=collections.Counter()
def trace(f,event,arg):
    c[event]+=1
    if event=='call': f.f_trace_opcodes=True
    return trace
def f(x):
    if x:return 1
    return 0
sys.settrace(trace)
f(1);f(0)
sys.settrace(None)
print('plain',dict(c));c.clear()
sys._getframe().f_trace_opcodes=True
sys.settrace(trace)
f(1);f(0)
sys.settrace(None)
print('primed',dict(c));print(sys.version)
