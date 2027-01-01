#!/usr/bin/env python3
"""
find -- the finder's posted gap "a query tool over this index", built on the
same routing infrastructure (work order 6).

Status: v0, co-authored (Claude Opus 5.5 with Kavik), 2026-11-30. CC0. Stdlib only.

Reads the canonical index (Simulators/TOOL_FINDER/finder.json) in place; edits
nothing there. Two modes:

  python3 find.py WORD [WORD...]   finder entries whose name, aliases, need,
                                   measures or breaks_when contain every word
  python3 find.py --event EV.json  instruments whose activation clauses hold
                                   for that event -- APPLICABLE ONLY, nothing is
                                   run. Discoverability is not activation.

Word matching is substring over lowercased text, stated here rather than at the
bottom: a paraphrase steps around it, and a hit is a pointer, not a verdict.
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import dispatcher as D      # noqa: E402
import locate as L          # noqa: E402

FIELDS = ("name", "need", "measures", "breaks_when")


def finder_entries():
    root = L.simulators_root()
    if root is None:
        return None
    return json.load(open(os.path.join(root, "TOOL_FINDER", "finder.json"),
                          encoding="utf-8"))["entries"]


def search(words, entries):
    ws = [w.lower() for w in words]
    hits = []
    for e in entries:
        hay = " ".join([str(e.get(f, "")) for f in FIELDS] + list(e.get("aliases", []))).lower()
        if all(w in hay for w in ws):
            hits.append(e)
    return hits


def applicable_for(event):
    out = []
    for inst in D.R.INSTRUMENTS:
        ok, rat = D.applicability(event, inst)
        if ok:
            out.append({"instrument_id": inst["id"], "ri": inst["ri"],
                        "where": "%s/%s" % (inst["repo"], inst["path"]),
                        "requires": inst["requires"]})
    return out


def main(argv):
    if not argv or argv[0] == "--selftest":
        print(__doc__)
        return 2
    if argv[0] == "--event":
        ev = json.load(open(argv[1], encoding="utf-8"))
        print("APPLICABLE (not executed; discoverability is not activation):")
        for a in applicable_for(ev):
            print("  %-30s %s  %s  requires %s" % (a["instrument_id"], a["ri"], a["where"], a["requires"]))
        return 0
    ents = finder_entries()
    if ents is None:
        print("finder index NOT_PRESENT (Simulators not reachable; set SIMULATORS_PATH)")
        return 1
    hits = search(argv, ents)
    print("%d finder entries match %s" % (len(hits), argv))
    for e in hits:
        print("  %-30s %s/%s  [%s]" % (e["name"], e["repo"], e["path"], e.get("need")))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
