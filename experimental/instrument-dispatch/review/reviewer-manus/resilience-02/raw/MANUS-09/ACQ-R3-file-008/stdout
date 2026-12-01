#!/usr/bin/env python3
"""
reconstruct -- reconstruction from surviving anchors, and closure against history (section 8).

Status: PROPOSED, experimental, Perplexity RESILIENCE-01, 2026-12-01. CC0. Stdlib only.

A state is a dict over declared variables with finite domains. Each surviving anchor is a
constraint: (name, variables it reads, predicate). Reconstruction keeps every state that
satisfies all surviving constraints. Nothing is chosen among admissible states.

reconstruct() reports:
  admissible          list of admissible states (all of them; none is preferred)
  determination       UNIQUE | UNDERDETERMINED | INCONSISTENT | UNCONSTRAINED
  constrained_vars    variables read by at least one surviving constraint
  unresolved_region   variables no surviving constraint reads (recorded, not filled)
closure() compares a surviving historical record with the admissible set:
  CLOSURE_CONSISTENT   the record is one admissible state (that is not proof it is the original)
  CLOSURE_DISCREPANCY  the record is not admissible; per-variable differences against every
                       admissible state are kept, and both sides are preserved unchanged
  NO_HISTORY           no surviving record to compare
"""
import itertools

def reconstruct(domains, constraints):
    names = sorted(domains)
    cvars = sorted({v for _, vs, _ in constraints for v in vs})
    unresolved = [v for v in names if v not in cvars]
    if not constraints:
        return {"admissible": None, "determination": "UNCONSTRAINED",
                "constrained_vars": [], "unresolved_region": names, "constraints": []}
    adm = []
    for vals in itertools.product(*(domains[v] for v in cvars)):
        s = dict(zip(cvars, vals))
        if all(p(s) for _, _, p in constraints): adm.append(s)
    det = "INCONSISTENT" if not adm else ("UNIQUE" if len(adm) == 1 else "UNDERDETERMINED")
    return {"admissible": adm, "determination": det, "constrained_vars": cvars,
            "unresolved_region": unresolved, "constraints": [n for n, _, _ in constraints]}

def closure(rec, history):
    if history is None:
        return {"closure": "NO_HISTORY", "history": None}
    if rec["admissible"] is None:
        return {"closure": "NOT_COMPARABLE_UNCONSTRAINED", "history": dict(history)}
    h = {v: history.get(v) for v in rec["constrained_vars"]}
    if h in rec["admissible"]:
        return {"closure": "CLOSURE_CONSISTENT", "history": dict(history),
                "note": "consistent is not identical: the record is one of %d admissible states" % len(rec["admissible"])}
    diffs = [{v: (h[v], s[v]) for v in rec["constrained_vars"] if h[v] != s[v]} for s in rec["admissible"]]
    return {"closure": "CLOSURE_DISCREPANCY", "history": dict(history),
            "admissible": [dict(s) for s in rec["admissible"]], "differences": diffs}
