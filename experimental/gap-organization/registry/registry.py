#!/usr/bin/env python3
"""
registry -- an OSF-style holding registry, beside the library, until posting is worked out.

Status: v0, co-authored (Claude Opus 5.5 with JinnZ2), 2026-11-30. Two record types:
PREREG_POINTER (a pre-registration that lives elsewhere, pinned by commit + sha256, nothing
copied) and GAP_REPORT (a gap found in someone else's study, drafted to give back to its
authors). Implemented: validate, verify a pointer's hash against a local clone, selftest.
NOT established: that anything here has been registered on OSF or sent to anyone. The tool
never sends and never sets outbound.state to SENT; a person does, when the route is chosen.

outbound.state   HELD (default: not to be sent yet) · DRAFT_READY (reviewed, route not chosen)
                 · SENT (a person sent it; route + date + where filled) · NOT_SENDING (decided
                 not to, with a reason)
routes (open)    OSF comment on the authors' project · OSF registration of our own follow-up
                 study · journal comment / correspondence · email to corresponding author ·
                 public review platform — the choice is the operator's
stdlib only.   python3 registry.py check   ·   python3 registry.py verify REPO_ROOT   ·   selftest
"""
import hashlib, json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
REG = os.path.join(HERE, "registry.jsonl")
STATES = ("HELD", "DRAFT_READY", "SENT", "NOT_SENDING")
REQ = {
    "PREREG_POINTER": ["reg_id", "title", "repo", "path", "commit", "sha256", "outbound"],
    "GAP_REPORT": ["reg_id", "target", "gap", "evidence", "our_basis", "outbound", "drafted"],
}
GAP_FIELDS = {
    "target": "the study: doi / url, title, authors as listed, version read",
    "gap": "what the study leaves open, in one statement, scoped to what it claimed",
    "evidence": "{quote, location, read_depth} -- the passage the gap rests on, verbatim",
    "our_basis": "which register row / audit / run found it (fill_key, path, commit)",
    "suggested_measurand": "what measurement would close it (optional)",
    "tone": "a gap is offered as a lead, not a verdict on the work",
}

def load(path=REG):
    if not os.path.exists(path): return []
    return [json.loads(l) for l in open(path, encoding="utf-8") if l.strip()]

def check(recs):
    errs, seen = [], set()
    for i, r in enumerate(recs, 1):
        t = r.get("type")
        if t not in REQ: errs.append((i, "type must be one of %s" % list(REQ))); continue
        for k in REQ[t]:
            if r.get(k) in (None, "", [], {}): errs.append((i, "missing " + k))
        if r.get("reg_id") in seen: errs.append((i, "duplicate reg_id"))
        seen.add(r.get("reg_id"))
        ob = r.get("outbound") or {}
        if ob.get("state") not in STATES: errs.append((i, "outbound.state must be one of %s" % (STATES,)))
        if ob.get("state") == "SENT" and not (ob.get("route") and ob.get("date") and ob.get("by")):
            errs.append((i, "SENT needs route, date and by (a person's act)"))
        if ob.get("state") == "NOT_SENDING" and not ob.get("reason"):
            errs.append((i, "NOT_SENDING needs a reason"))
        if t == "GAP_REPORT" and not (r.get("evidence") or {}).get("quote"):
            errs.append((i, "a gap report needs the verbatim quote it rests on"))
    return errs

def verify(recs, repo_root):
    out = []
    for r in recs:
        if r.get("type") != "PREREG_POINTER": continue
        p = os.path.join(repo_root, r["path"])
        if not os.path.exists(p): out.append((r["reg_id"], "NOT_CHECKED (file not in this clone)")); continue
        h = hashlib.sha256(open(p, "rb").read()).hexdigest()
        out.append((r["reg_id"], "MATCH" if h == r["sha256"] else "MISMATCH (the pre-registration changed)"))
    return out

def selftest():
    good = [{"type": "PREREG_POINTER", "reg_id": "R1", "title": "t", "repo": "o/r", "path": "p.md",
             "commit": "abc", "sha256": hashlib.sha256(b"x").hexdigest(), "outbound": {"state": "HELD"}},
            {"type": "GAP_REPORT", "reg_id": "G1", "target": {"doi": "10.1/x"}, "gap": "g",
             "evidence": {"quote": "q", "location": "p2", "read_depth": "ABSTRACT"}, "our_basis": {"fill_key": "K"},
             "outbound": {"state": "HELD"}, "drafted": {"by": "model", "date": "2026-11-30"}}]
    checks = [(check(good), [])]
    sent = dict(good[1], reg_id="G2", outbound={"state": "SENT"})
    checks.append((bool(check([sent])), True))                         # SENT without route/date/by refused
    noq = dict(good[1], reg_id="G3", evidence={"location": "p2"})
    checks.append((bool(check([noq])), True))                          # gap report without quote refused
    checks.append((bool(check([good[0], good[0]])), True))             # duplicate id refused
    import tempfile
    d = tempfile.mkdtemp(); open(os.path.join(d, "p.md"), "wb").write(b"x")
    checks.append((verify(good, d), [("R1", "MATCH")]))
    open(os.path.join(d, "p.md"), "wb").write(b"y")
    checks.append((verify(good, d)[0][1].startswith("MISMATCH"), True))
    checks.append((check(load()), []))                                  # the shipped registry validates
    bad = [(i, g, w) for i, (g, w) in enumerate(checks) if g != w]
    print(f"selftest: {len(checks)} checks, {len(bad)} failed" + (f" {bad}" if bad else ""))
    return 1 if bad else 0

if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "check"
    if cmd == "selftest": sys.exit(selftest())
    if cmd == "verify":
        for rid, st in verify(load(), sys.argv[2]): print(f"{rid:32} {st}")
        sys.exit(0)
    e = check(load())
    print("registry: %d records, %d problems" % (len(load()), len(e)))
    for i, why in e: print("  line %d: %s" % (i, why))
    sys.exit(1 if e else 0)
