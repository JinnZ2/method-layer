"""
locate -- where the canonical implementations live, and what version they are.

Status: v0, co-authored (Claude Opus 5.5 with Kavik), 2026-11-30. CC0. Stdlib only.

Instruments are NOT copied into this folder. Each is imported from its own
repository at call time, and every reference is pinned by the sha256 of the
file it names. Three version states are reported, never merged:

  VERSION_MATCH   the file is present and its hash equals the pin
  VERSION_DRIFT   the file is present and its hash differs from the pin
  NOT_PRESENT     the repository or file is not reachable from here

A missing sibling repository is a reportable state, not an error: method-layer
CI does not clone Simulators, so every Simulators-backed instrument reads
NOT_PRESENT there and the dispatcher reports it as applicable-but-unexecuted.

Simulators is looked for at $SIMULATORS_PATH, then at sibling directories named
simulators / Simulators beside this repository, then ../jz/Simulators.
"""
import hashlib
import importlib.util
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
METHOD_LAYER = os.path.dirname(os.path.dirname(HERE))

VERSION_MATCH = "VERSION_MATCH"
VERSION_DRIFT = "VERSION_DRIFT"
NOT_PRESENT = "NOT_PRESENT"


def simulators_root():
    cands = []
    env = os.environ.get("SIMULATORS_PATH")
    if env:
        cands.append(env)
    parent = os.path.dirname(METHOD_LAYER)
    cands += [os.path.join(parent, n) for n in ("simulators", "Simulators")]
    cands.append(os.path.join(parent, "jz", "Simulators"))
    for c in cands:
        if os.path.isdir(os.path.join(c, "TOOL_FINDER")):
            return c
    return None


def repo_root(repo):
    if repo == "method-layer":
        return METHOD_LAYER
    if repo == "Simulators":
        return simulators_root()
    return None


def resolve(repo, path):
    root = repo_root(repo)
    if root is None:
        return None
    p = os.path.join(root, path)
    return p if os.path.isfile(p) else None


def sha256_file(p):
    with open(p, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


def version_state(repo, path, pin):
    p = resolve(repo, path)
    if p is None:
        return {"state": NOT_PRESENT, "observed": None, "pin": pin}
    h = sha256_file(p)
    return {"state": VERSION_MATCH if h == pin else VERSION_DRIFT,
            "observed": h, "pin": pin}


def load_module(repo, path, name):
    """Import one canonical file by path. Returns the module or None.
    The file's own directory goes on sys.path first, since several
    instruments import siblings by bare name."""
    p = resolve(repo, path)
    if p is None:
        return None
    d = os.path.dirname(p)
    if d not in sys.path:
        sys.path.insert(0, d)
    spec = importlib.util.spec_from_file_location(name, p)
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod        # dataclasses resolve their module by name
    cwd = os.getcwd()
    try:
        os.chdir(d)          # some instruments resolve data relative to cwd
        spec.loader.exec_module(mod)
    finally:
        os.chdir(cwd)
    return mod
