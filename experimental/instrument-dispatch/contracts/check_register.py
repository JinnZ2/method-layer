#!/usr/bin/env python3
"""
check_register -- structural gate for the PX-2 contract register.

Status: v0 skeleton, co-authored (Claude Opus 5.5 with Kavik), 2026-12-01. CC0. Stdlib only.

Statuses (separate axis from any run status):
  OPEN       question stated, not yet settled; void fields allowed
  BRANCHED   evidence cannot pick a reading; >=2 readings kept as alternatives,
             each must carry its own expected outcome on the fixture
  SETTLED    one reading chosen; requires a quoted obligation, a discriminating
             fixture, an expected outcome per reading written before the run,
             a basis for the choice, and an expiry condition
Void fields stay void (null), never dropped. A SETTLED entry with any required
field null is refused. "majority" in a basis is refused.

    python3 check_register.py            validate; exit 1 on any refusal
    python3 check_register.py --summary  count by status
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
STATUSES = ("OPEN", "BRANCHED", "SETTLED")
FIELDS = ("id", "reviewer_ids", "question", "obligation_quote", "obligation_source",
          "readings", "discriminating_fixture", "expected_per_reading", "status",
          "chosen_reading", "basis_for_choice", "expiry_condition", "notes")


def check(reg):
    errs = []
    ids = [e.get("id") for e in reg["entries"]]
    if len(ids) != len(set(ids)):
        errs.append("duplicate entry id")
    for e in reg["entries"]:
        cid = e.get("id")
        miss = [f for f in FIELDS if f not in e]
        if miss:
            errs.append("%s: fields dropped %s (void stays null, never removed)" % (cid, miss))
            continue
        st = e["status"]
        if st not in STATUSES:
            errs.append("%s: status %r not in %s" % (cid, st, STATUSES))
            continue
        rids = [r.get("id") for r in e["readings"]]
        if st in ("BRANCHED", "SETTLED"):
            if len(rids) < 2:
                errs.append("%s: %s needs >=2 readings" % (cid, st))
            if not e["discriminating_fixture"]:
                errs.append("%s: %s needs a discriminating fixture" % (cid, st))
            exp = e["expected_per_reading"] or {}
            if sorted(exp) != sorted(rids):
                errs.append("%s: expected outcome missing for readings %s"
                            % (cid, sorted(set(rids) - set(exp))))
            elif len(set(map(json.dumps, exp.values()))) < 2:
                errs.append("%s: fixture does not discriminate (same expected outcome for every reading)" % cid)
        if st == "SETTLED":
            for f in ("obligation_quote", "obligation_source", "chosen_reading",
                      "basis_for_choice", "expiry_condition"):
                if not e[f]:
                    errs.append("%s: SETTLED with %s void" % (cid, f))
            if e["chosen_reading"] and e["chosen_reading"] not in rids:
                errs.append("%s: chosen reading not among readings" % cid)
            if "majority" in str(e["basis_for_choice"]).lower():
                errs.append("%s: settled by reviewer majority (refused)" % cid)
    return errs


def load(path=None):
    return json.load(open(path or os.path.join(HERE, "register.json"), encoding="utf-8"))


def main(argv):
    if argv and argv[0] == "--selftest":
        print("checks live in contracts/selftest_register.py")
        return 2
    reg = load()
    errs = check(reg)
    for x in errs:
        print("REFUSED  " + x)
    counts = {s: sum(e.get("status") == s for e in reg["entries"]) for s in STATUSES}
    print("entries: %d   %s   refused: %d" % (len(reg["entries"]),
          "   ".join("%s %d" % kv for kv in counts.items()), len(errs)))
    return 1 if errs else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
