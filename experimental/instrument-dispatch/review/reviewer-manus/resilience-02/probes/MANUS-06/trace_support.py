import sys
sys.dont_write_bytecode = True
import collections
import dis
import json
import pathlib
import types

class Recorder:
    def __init__(self, source):
        self.source = str(pathlib.Path(source).resolve())
        self.lines = collections.Counter()
        self.line_arcs = collections.Counter()
        self.calls = collections.Counter()
        self.branch_outcomes = collections.Counter()
        self.specs = {}
        self.last_line = {}
        self.pending = {}
        code = compile(pathlib.Path(source).read_text(), self.source, 'exec')
        self.catalog(code)
    def catalog(self, code):
        instructions = list(dis.get_instructions(code))
        for i, ins in enumerate(instructions):
            if ins.opname.startswith(('POP_JUMP','JUMP_IF')) or ins.opname == 'FOR_ITER':
                bid = f'MANUS-06:deps:{code.co_qualname}:B{ins.positions.lineno}@{ins.offset}'
                self.specs[(code.co_qualname, ins.offset)] = {'id':bid,'function':code.co_qualname,'source_line':ins.positions.lineno,'offset':ins.offset,'opcode':ins.opname,'target_offset':ins.argval,'fallthrough_offset':instructions[i+1].offset,'evidence':'Actual interpreter opcode successor; not inferred merely from line execution'}
        for const in code.co_consts:
            if isinstance(const, types.CodeType): self.catalog(const)
    def hook(self, frame, event, arg):
        if frame.f_code.co_filename != self.source: return None
        key = id(frame)
        name = frame.f_code.co_qualname
        if event == 'call':
            self.calls[name] += 1
            frame.f_trace_opcodes = True
        elif event == 'line':
            line = frame.f_lineno
            self.lines[(name,line)] += 1
            if key in self.last_line: self.line_arcs[(name,self.last_line[key],line)] += 1
            self.last_line[key] = line
        elif event == 'opcode':
            current = frame.f_lasti
            if key in self.pending:
                spec = self.pending.pop(key)
                successor = 'target' if current == spec['target_offset'] else 'fallthrough' if current == spec['fallthrough_offset'] else 'other'
                self.branch_outcomes[(spec['id'],successor,current)] += 1
            spec = self.specs.get((name,current))
            if spec: self.pending[key] = spec
        elif event in ('return',):
            self.last_line.pop(key,None); self.pending.pop(key,None)
        return self.hook
    def save(self,path):
        output = {'source_path':self.source,'function_calls':dict(self.calls),'line_execution':[{'function':n,'line':l,'count':c} for (n,l),c in sorted(self.lines.items())],'line_arcs':[{'function':n,'from':a,'to':b,'count':c} for (n,a,b),c in sorted(self.line_arcs.items())],'branches':[dict(s,observations=[{'outcome':o,'successor_offset':off,'count':c} for (bid,o,off),c in sorted(self.branch_outcomes.items()) if bid==s['id']]) for s in self.specs.values()],'limits':'Only conditional-jump and FOR_ITER opcode successors measured. Does not establish semantic correctness, arbitrary input coverage, full truth-table/MC/DC, or exception branch coverage.'}
        pathlib.Path(path).write_text(json.dumps(output,indent=2,sort_keys=True)+'\n')

def deny_network(event,args):
    if event.startswith('socket.'):
        raise PermissionError('MANUS-06 synthetic tests deny all socket audit events')
