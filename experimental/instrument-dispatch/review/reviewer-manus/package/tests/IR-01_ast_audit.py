#!/usr/bin/env python3
"""Inspect corrective fixture structure without displaying prose or fixture strings."""
import ast
import hashlib
import json
from pathlib import Path

P = Path('/home/ubuntu/independent_review/method-layer/experimental/instrument-dispatch/corrective_cases.py')
raw = P.read_bytes()
tree = ast.parse(raw, filename=str(P))
print(json.dumps({'file': str(P), 'sha256': hashlib.sha256(raw).hexdigest(), 'bytes': len(raw)}))
for n in ast.walk(tree):
    if isinstance(n, (ast.Import, ast.ImportFrom)):
        print(json.dumps({'line': n.lineno, 'import_module': getattr(n, 'module', None), 'names': [a.name for a in n.names]}))
    elif isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef)):
        print(json.dumps({'line': n.lineno, 'function': n.name, 'arguments': [a.arg for a in n.args.args]}))
# Display syntax, never original non-operational strings. No eval or execution.
SAFE = {'DEFECT', 'CLEAN', 'SKIPPED', 'verdict', 'observed', '--root'}
class Redact(ast.NodeTransformer):
    def visit_Constant(self, node):
        if isinstance(node.value, str) and node.value not in SAFE:
            return ast.copy_location(ast.Constant(value='<redacted-string>'), node)
        return node
    def visit_JoinedStr(self, node):
        return ast.copy_location(ast.Constant(value='<redacted-fstring>'), node)
print('=== RATIONALE-BLIND AST (all other string constants redacted) ===')
print(ast.unparse(Redact().visit(tree)))
