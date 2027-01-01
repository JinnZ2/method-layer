#!/usr/bin/env python3
"""
deps -- backward dependency tracing for candidate anchors (work-order section 7).

Status: PROPOSED, experimental, Perplexity RESILIENCE-01, 2026-12-01. CC0. Stdlib only.

Graph: {"nodes": {id: {"type": T, "statement": str, "requires": [ids], "support_paths": [[ids], ...]}}}
  requires       all must hold (AND)
  support_paths  alternative ways the node is claimed to be established (OR); optional

Node types (terminal unless they have requires):
  AXIOM  DERIVATION  PHYSICAL  OBSERVATION     footing that does not come from the subject
  CONTRACT                                      an operational contract; status in "contract_status"
  ASSUMPTION                                    unresolved by declaration
  SUBJECT                                       the system under investigation
  ANCHOR                                        a candidate anchor (never terminal footing by itself)

Per anchor, the trace reports separately (not one score):
  terminals         every terminal reached, by type
  cycle             the first dependency cycle found, or None
  reaches_subject   True if any path ends in SUBJECT
  unresolved        ASSUMPTION terminals + CONTRACT terminals whose status is not SETTLED
  footing           CIRCULAR | DEPENDS_ON_SUBJECT | UNRESOLVED | CONTRACT_DEPENDENT | GROUNDED
                    (first that applies, in that order; the flags above stay visible)
  independent_paths number of support_paths left after merging paths that share any
                    non-AXIOM node (PROPOSED rule: shared declared axioms are exposed but do not
                    merge paths; any other shared node does)

shared(graph) lists every node reached by two or more anchors.
"""
import json

FOOT = ("AXIOM", "DERIVATION", "PHYSICAL", "OBSERVATION")

def _reach(g, start):
    """Return (set of reached ids, cycle list or None) following requires and all support paths."""
    seen, cycle = set(), None
    def kids(n):
        d = g["nodes"].get(n, {})
        out = list(d.get("requires", []))
        for p in d.get("support_paths", []): out += p
        return out
    stack, onpath = [(start, iter(kids(start)))], [start]
    while stack:
        n, it = stack[-1]
        nxt = next(it, None)
        if nxt is None:
            stack.pop(); onpath.pop(); seen.add(n); continue
        if nxt in onpath:
            if cycle is None: cycle = onpath[onpath.index(nxt):] + [nxt]
            continue
        if nxt in seen: continue
        stack.append((nxt, iter(kids(nxt)))); onpath.append(nxt)
    seen.discard(start)
    return seen, cycle

def _terminal(g, n):
    d = g["nodes"].get(n)
    return d is None or not (d.get("requires") or d.get("support_paths"))

def trace(g, a):
    reached, cycle = _reach(g, a)
    terms = {}
    for n in sorted(reached):
        if _terminal(g, n):
            t = g["nodes"].get(n, {}).get("type", "MISSING_NODE")
            terms.setdefault(t, []).append(n)
    unresolved = list(terms.get("ASSUMPTION", [])) + list(terms.get("MISSING_NODE", []))
    unresolved += [n for n in terms.get("CONTRACT", []) if g["nodes"][n].get("contract_status") != "SETTLED"]
    subj = bool(terms.get("SUBJECT"))
    if cycle: foot = "CIRCULAR"
    elif subj: foot = "DEPENDS_ON_SUBJECT"
    elif unresolved: foot = "UNRESOLVED"
    elif terms.get("CONTRACT"): foot = "CONTRACT_DEPENDENT"
    elif set(terms) <= set(FOOT) and terms: foot = "GROUNDED"
    else: foot = "UNRESOLVED"
    paths = g["nodes"][a].get("support_paths", [])
    groups = []
    for p in paths:
        r = set(p)
        for x in p: r |= _reach(g, x)[0]
        r = {x for x in r if g["nodes"].get(x, {}).get("type") != "AXIOM"}
        hit = [k for k in groups if k & r]
        for k in hit: groups.remove(k); r |= k
        groups.append(r)
    return {"anchor": a, "terminals": terms, "cycle": cycle, "reaches_subject": subj,
            "unresolved": sorted(unresolved), "footing": foot,
            "support_paths": len(paths), "independent_paths": len(groups)}

def shared(g, anchors=None):
    anchors = anchors or [n for n, d in g["nodes"].items() if d.get("type") == "ANCHOR"]
    by = {}
    for a in anchors:
        for n in _reach(g, a)[0]: by.setdefault(n, []).append(a)
    return {n: sorted(v) for n, v in sorted(by.items()) if len(v) > 1}

if __name__ == "__main__":
    import sys
    g = json.load(open(sys.argv[1], encoding="utf-8"))
    anchors = [n for n, d in g["nodes"].items() if d.get("type") == "ANCHOR"]
    for a in sorted(anchors): print(json.dumps(trace(g, a), sort_keys=True))
    print(json.dumps({"shared": shared(g, anchors)}, sort_keys=True))
