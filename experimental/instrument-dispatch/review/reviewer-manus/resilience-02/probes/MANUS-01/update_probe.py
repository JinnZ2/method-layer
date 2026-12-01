#!/usr/bin/env python3
import sys
sys.dont_write_bytecode = True
from pathlib import Path
import json
import hashlib
root = Path(__file__).resolve().parents[1]
p = root/'probes'/'audit_preservation.py'
s = p.read_text()
replacements = [
    ("GIT_ALLOWED = {'rev-parse', 'rev-list', 'ls-tree', 'cat-file', 'diff', 'status', 'bundle', 'init', 'add', 'write-tree', 'commit-tree', 'update-ref', 'hash-object'}", "GIT_ALLOWED = {'rev-parse', 'rev-list', 'ls-tree', 'cat-file', 'diff', 'status', 'bundle', 'init', 'add', 'write-tree', 'commit-tree', 'update-ref', 'hash-object', '--version'}"),
    ("'platform':platform.platform(),'uname':list(platform.uname())", "'platform':sys.platform,'uname':list(os.uname())"),
    ("'git_version':NATIVE_RUN(['git','--version'],capture_output=True,text=True).stdout.strip()", "'git_version':git(REPO,'--version').decode().strip()"),
    ("copy = ROOT/'fixtures'/'provenance_frozen.py'", "copy = ROOT/'fixtures'/RUN_ID/'provenance_frozen.py'\n    copy.parent.mkdir(exist_ok=True)"),
    ("dump(ROOT/'fixtures'/'synthetic_specification.json'", "dump(ROOT/'fixtures'/RUN_ID/'synthetic_specification.json'")
]
for old,new in replacements:
    assert s.count(old)==1, (old,s.count(old))
    s=s.replace(old,new)
p.write_text(s)
print(json.dumps({'updated_file':str(p),'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'changes':'Git-only allowlist now allows version command; environment uses os.uname to avoid platform subprocess; fixtures run-unique; original expectations unchanged'}))
