#!/usr/bin/env python3
import sys
sys.dont_write_bytecode = True
import resource
import runpy
from trace_support import Recorder, deny_network

source, fixture, trace_path = sys.argv[1:4]
resource.setrlimit(resource.RLIMIT_CPU,(10,10))
resource.setrlimit(resource.RLIMIT_AS,(512*1024*1024,512*1024*1024))
resource.setrlimit(resource.RLIMIT_FSIZE,(16*1024*1024,16*1024*1024))
sys.addaudithook(deny_network)
recorder = Recorder(source)
sys.argv = [source,fixture]
sys.settrace(recorder.hook)
try:
    runpy.run_path(source, run_name='__main__')
finally:
    sys.settrace(None)
    recorder.save(trace_path)
