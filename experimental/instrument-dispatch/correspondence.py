#!/usr/bin/env python3
"""
correspondence -- deliverable 1: the TESTED instrument correspondence matrix.

Status: v0, co-authored (Claude Opus 5.5 with Kavik), 2026-11-30. CC0. Stdlib only.

The seven proposed instruments (RI-01..RI-07) are split into OPERATIONS taken
from their stated definitions, and each operation is tested against the
existing instrument that the preliminary inventory named, on a synthetic
input whose answer is fixed in advance.

Two results per test, recorded apart (work order 7):
  exec_ok     the existing instrument ran on the input without error
  detect_ok   its output separated the known-positive from the known-negative

Status per operation:
  COVERED            exec_ok and detect_ok on both arms
  PARTIALLY_COVERED  the instrument runs and detects only part of the operation
                     (the uncovered part is named)
  NOT_COVERED        no instrument in the TESTED SET carries the operation; this is
                     relative to the candidate set named in the row, not a
                     claim that nothing anywhere does it
  UNRESOLVED         ran, and the result does not settle coverage
  NOT_TESTED         the instrument is not reachable from here (its repository
                     is absent), so nothing is claimed

    python3 correspondence.py          print the matrix
    python3 correspondence.py --json   machine-readable matrix
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import dispatcher as D      # noqa: E402
import fixtures as F        # noqa: E402

COVERED = "COVERED"
PARTIAL = "PARTIALLY_COVERED"
NOT_COVERED = "NOT_COVERED"
UNRESOLVED = "UNRESOLVED"
NOT_TESTED = "NOT_TESTED"
STATUSES = (COVERED, PARTIAL, NOT_COVERED, UNRESOLVED, NOT_TESTED)


def _mod(repo, path):
    m = D._module(repo, path)
    return None if m is None or isinstance(m, Exception) else m


def _two_arm(fn_pos, fn_neg):
    """Run a positive and a negative arm. Returns (exec_ok, detect_ok, note)."""
    try:
        pos, neg = fn_pos(), fn_neg()
    except Exception as exc:
        return False, False, "%s: %s" % (type(exc).__name__, exc)
    return True, bool(pos) and not bool(neg), "pos=%s neg=%s" % (pos, neg)


# ------------------------------------------------------------- operations

def op_ri01_collapse():
    m = _mod("Simulators", "effective-redundancy-audit/effective_redundancy.py")
    if m is None:
        return None
    def n(shared):
        ch = [m.Channel("s%d" % i, not s) for i, s in enumerate(shared)]
        return m.Case("x", "x", "held", set(), ch).n_eff
    return _two_arm(lambda: n([True, True, False]) < 3, lambda: n([False, False, False]) < 3)


def op_ri01_derive_from_records():
    m = _mod("Simulators", "effective-redundancy-audit/effective_redundancy.py")
    if m is None:
        return None
    # The operation: decide shared origin FROM citation records. Channel takes
    # a coder's boolean and has no field for a record; test that no such input exists.
    fields = set(m.Channel.__dataclass_fields__)
    return True, False, "Channel fields %s carry no citation-record input" % sorted(fields)


def op_ri02_asof():
    m = _mod("Simulators", "labor-instrument/vintage_store.py")
    if m is None:
        return None
    s = m.VintageStore()
    s.add("S", "p", "2025-02-01", 100)
    s.add("S", "p", "2026-02-01", 92)
    return _two_arm(lambda: s.as_of("S", "p", "2025-06-01").value == 100
                    and s.as_of("S", "p", "2026-06-01").value == 92,
                    lambda: s.as_of("S", "p", "2025-01-01") is not None)


def op_ri02_mixed_vintage_in_calc():
    m = _mod("Simulators", "labor-instrument/vintage_store.py")
    if m is None:
        return None
    # VintageStore holds versions; it has no method taking a CALCULATION and
    # flagging operands from different releases. The dispatcher adapter adds it.
    meths = sorted(k for k in dir(m.VintageStore) if not k.startswith("_"))
    return True, False, "methods %s: none takes a set of operands" % meths


def op_ri02_claim_expiry():
    m = _mod("Simulators", "claim-record/record.py")
    if m is None:
        return None
    def clock(coup):
        return {"time_constant": {"value": 3, "units": "years", "basis": "syn"},
                "rate_ceiling": {"state": "UNMEASURED", "why": "syn"},
                "coupling": {"value": coup, "units": "1", "basis": "syn"},
                "measured_on": "2020-01-01", "measured_on_frame": "iso_date"}
    return _two_arm(lambda: m.derive_clock({"clock": clock(0.5)})["next_check"] is not None,
                    lambda: m.derive_clock({"clock": clock(0.0)})["next_check"] is not None)


def op_ri03_frame():
    m = _mod("Simulators", "declared-frame/v2/check_frame.py")
    if m is None:
        return None
    return _two_arm(lambda: m.compare(F.FRAME_A, F.FRAME_B)[0] == "NOT DIRECTLY COMPARABLE",
                    lambda: m.compare(F.FRAME_A, dict(F.FRAME_A))[0] != "DIRECTLY COMPARABLE")


def op_ri03_measurand_range():
    m = _mod("method-layer", "premise-traceability/register_map.py")
    if m is None:
        return None
    a = m.load_layer(F.layer("yield", "MEASURED_PRESENT"))
    b = m.load_layer(F.layer("yield", "MEASURED_PRESENT", range="site B 2026"))
    c = m.load_layer(F.layer("yield", "MEASURED_PRESENT"))
    return _two_arm(lambda: m.can_join(a, b).verdict.value != "COMMENSURABLE",
                    lambda: m.can_join(a, c).verdict.value != "COMMENSURABLE")


def op_ri03_split_crosswalk():
    # Quantity split across a reclassified boundary (e.g. a code crosswalk with
    # an ambiguous split). Candidate located: labor-instrument/decompose.py.
    # No adapter written and not run here.
    return "UNTESTED_CANDIDATE"


def op_ri04_referent_drift():
    m = _mod("Simulators", "term-drift-citation/citation.py")
    if m is None:
        return None
    return _two_arm(lambda: m.Citation(**F.CITATION_DRIFT).transfers()["verdict"] == "DOES_NOT_TRANSFER",
                    lambda: m.Citation(**F.CITATION_HELD).transfers()["verdict"] == "DOES_NOT_TRANSFER")


def op_ri04_consolidation():
    # Distinct concepts merged under one term: category-weld/weld.py is the
    # candidate. Its unit is a curated weld file, not an event; not run here.
    return "UNTESTED_CANDIDATE"


def op_ri05_time_expiry():
    return op_ri02_claim_expiry()


def op_ri05_condition_expiry():
    m = _mod("Simulators", "claim-record/record.py")
    if m is None:
        return None
    # Same clock twice, once with a measured condition inside its bound and once
    # crossed. Covered only if the output follows the condition (register C-14;
    # before 2026-12-28 this searched the source text for three words).
    def clock(value):
        return m.derive_clock({
            "clock": {"time_constant": {"value": 3, "units": "years", "basis": "syn"},
                      "rate_ceiling": {"state": "UNMEASURED", "why": "syn"},
                      "coupling": {"value": 1.0, "units": "1", "basis": "syn"},
                      "measured_on": "2020-01-01", "measured_on_frame": "iso_date"},
            "expiry_conditions": F.ASSUMPTION["expiry_conditions"],
            "observations": {"rail_cars": F.obs(value, "2025-03-01")["rail_cars"],
                             "v": {"value": value}}})
    crossed, within = clock(180), clock(300)
    moved = (crossed.get("state"), crossed.get("next_check")) != \
        (within.get("state"), within.get("next_check"))
    return True, moved, "output follows a crossed condition: %s" % moved


def op_ri05_purchasing_separation():
    # Monetary authority vs physical procurement vs functional completion as
    # separate assumption axes: no tested candidate carries assumptions at all.
    return "NO_CANDIDATE"


def op_ri06_absence_grade():
    m = _mod("method-layer", "premise-traceability/register_map.py")
    if m is None:
        return None
    return _two_arm(lambda: m.load_layer(F.layer("x", "UNMEASURED")).grade.value != "MEASURED_ABSENT",
                    lambda: m.load_layer(F.layer("x", "MEASURED_ABSENT")).grade.value != "MEASURED_ABSENT")


def op_ri06_blank_states():
    m = _mod("method-layer", "premise-traceability/register_map.py")
    if m is None:
        return None
    L = m.load_layer(F.layer("x", "MEASURED_PRESENT",
                             cells={"0,0": "NODATA", "0,1": "NOTFOUND"}))
    vals = {str(getattr(v, "value", v)) for v in L.cells.values()}
    return _two_arm(lambda: vals == {"NODATA", "NOTFOUND"}, lambda: len(vals) < 2)


def op_ri06_documentation_to_capability():
    # The operation names an INFERENCE (documentation availability -> physical
    # capability). register_map holds the grade; nothing reads a claim of
    # capability and checks it against the grade. The dispatcher adapter does.
    m = _mod("method-layer", "premise-traceability/register_map.py")
    if m is None:
        return None
    return True, False, "register_map has no claim input; adapter ri06 adds the comparison"


def op_ri07_unlicensed_join():
    m = _mod("method-layer", "premise-traceability/register_map.py")
    if m is None:
        return None
    a = m.load_layer(F.layer("rainfall", "MEASURED_PRESENT"))
    b = m.load_layer(F.layer("crop yield", "MEASURED_PRESENT"))
    c = m.load_layer(F.layer("rainfall", "MEASURED_PRESENT"))
    return _two_arm(lambda: m.can_join(a, b).verdict.value == "UNJOINED",
                    lambda: m.can_join(a, c).verdict.value == "UNJOINED")


def op_ri07_unsourced_value():
    m = _mod("Simulators", "tools/sourced.py")
    if m is None:
        return None
    loc = m.Locator("d", 1)
    good = m.Sourced("42", "yield 42 t", loc, span=(6, 8))
    bad = m.Sourced("43", "yield 42 t", loc, span=(6, 8))
    return _two_arm(lambda: m.gate(bad) is not bad, lambda: m.gate(good) is not good)


def op_ri07_status_promotion():
    # An exploratory question or PROPOSED relation becoming an input. Tags
    # OBSERVED/DERIVED/PROPOSED exist as prose convention; no tested instrument
    # reads a status tag and refuses its use as a premise.
    return "NO_CANDIDATE"


OPERATIONS = [
    ("RI-01", "collapse sources sharing an origin to one effective source", "effective-redundancy-audit Case.n_eff", op_ri01_collapse),
    ("RI-01", "derive shared origin from citation/provenance records", "effective-redundancy-audit Channel", op_ri01_derive_from_records),
    ("RI-02", "retrieve the value current as of a date across revisions", "labor-instrument VintageStore.as_of", op_ri02_asof),
    ("RI-02", "flag operands from different vintages inside one calculation", "labor-instrument VintageStore", op_ri02_mixed_vintage_in_calc),
    ("RI-02", "derive a claim's expiry from its time terms", "claim-record derive_clock", op_ri02_claim_expiry),
    ("RI-03", "block comparison across differing declared boundaries", "declared-frame compare", op_ri03_frame),
    ("RI-03", "block a join across differing range/measurand", "register_map can_join", op_ri03_measurand_range),
    ("RI-03", "carry a quantity across a reclassified boundary with split bands", "labor-instrument decompose (candidate)", op_ri03_split_crosswalk),
    ("RI-04", "detect a term whose referent changed between measurement and use", "term-drift-citation Citation.transfers", op_ri04_referent_drift),
    ("RI-04", "detect distinct concepts consolidated under one term", "category-weld weld (candidate)", op_ri04_consolidation),
    ("RI-05", "expire an assumption on its time terms", "claim-record derive_clock", op_ri05_time_expiry),
    ("RI-05", "expire an assumption when a measured condition crosses a threshold", "claim-record derive_clock", op_ri05_condition_expiry),
    ("RI-05", "keep purchasing authority / procurement / completion separate", "(none located)", op_ri05_purchasing_separation),
    ("RI-06", "keep unmeasured apart from measured-absent", "register_map Grade", op_ri06_absence_grade),
    ("RI-06", "keep exists-unmeasured apart from measured-nothing per cell", "register_map Blank", op_ri06_blank_states),
    ("RI-06", "flag a capability/absence claim resting on documentation availability", "register_map", op_ri06_documentation_to_capability),
    ("RI-07", "refuse a join between measurands with no declared relation", "register_map can_join", op_ri07_unlicensed_join),
    ("RI-07", "refuse a value entering scoring without its source", "Simulators tools/sourced.gate", op_ri07_unsourced_value),
    ("RI-07", "refuse a PROPOSED/exploratory item used as a premise", "(none located)", op_ri07_status_promotion),
]


# ---------------------------------------------- after this build's extensions

def ext_ri02_mixed():
    import registry as R
    m = _mod("Simulators", "labor-instrument/vintage_store.py")
    if m is None:
        return None
    pos = R._ri02(F.by_id("syn-02-vintage")["payload"], m)[1] == "PRESENT"
    p2 = dict(F.by_id("syn-02-vintage")["payload"])
    p2["operands"] = [dict(o, release_date="2026-02-01",
                           value=92 if o["name"] == "S" else 50) for o in p2["operands"]]
    neg = R._ri02(p2, m)[1] == "PRESENT"
    return True, pos and not neg, "pos=%s neg=%s" % (pos, neg)


def ext_ri05_condition():
    import revalidation as RV
    a = F.ASSUMPTION
    pos = RV.revalidate(a, F.obs(180, "2025-03-01"), "2025-06-01")["verdict"] == RV.INVALIDATED
    neg = RV.revalidate(a, F.obs(300, "2025-03-01"), "2025-06-01")["verdict"] == RV.INVALIDATED
    return True, pos and not neg, "pos=%s neg=%s" % (pos, neg)


def ext_ri05_purchasing():
    import revalidation as RV
    base = dict(F.ASSUMPTION)
    recs = [dict(base, assumption_id=ax, category=ax) for ax in RV.PROCUREMENT_AXES]
    axes = RV.procurement_axes(recs, F.obs(300, "2025-03-01"), "2025-06-01")
    try:
        RV.validate(dict(base, category="procurement"))
        refused = False
    except RV.RecordError:
        refused = True
    return True, refused and set(axes) == set(RV.PROCUREMENT_AXES), \
        "merged category refused=%s, axes read apart=%s" % (refused, sorted(axes))


def ext_ri06_doc():
    import registry as R
    m = _mod("method-layer", "premise-traceability/register_map.py")
    if m is None:
        return None
    pos = R._ri06({"layer": F.layer("c", "UNMEASURED"), "asserted": "absent"}, m)[1] == "PRESENT"
    neg = R._ri06({"layer": F.layer("c", "MEASURED_ABSENT"), "asserted": "absent"}, m)[1] == "PRESENT"
    return True, pos and not neg, "pos=%s neg=%s" % (pos, neg)


EXTENSIONS = {
    "flag operands from different vintages inside one calculation": ("registry._ri02 adapter over VintageStore", ext_ri02_mixed),
    "expire an assumption when a measured condition crosses a threshold": ("revalidation.revalidate", ext_ri05_condition),
    "keep purchasing authority / procurement / completion separate": ("revalidation.procurement_axes", ext_ri05_purchasing),
    "flag a capability/absence claim resting on documentation availability": ("registry._ri06 adapter over register_map", ext_ri06_doc),
}


def classify(res):
    if res is None:
        return NOT_TESTED, None, None, "instrument not reachable from here"
    if res == "NO_CANDIDATE":
        return NOT_COVERED, None, None, "no candidate in the tested set"
    if res == "UNTESTED_CANDIDATE":
        return NOT_TESTED, None, None, "candidate located, no adapter written"
    exec_ok, detect_ok, note = res
    if not exec_ok:
        return UNRESOLVED, False, False, note
    if detect_ok:
        return COVERED, True, True, note
    return NOT_COVERED, True, False, note


def matrix():
    rows = []
    for ri, op, tool, fn in OPERATIONS:
        status, ex, det, note = classify(fn())
        row = {"ri": ri, "operation": op, "tested_against": tool,
               "status": status, "exec_ok": ex, "detect_ok": det, "note": note}
        if op in EXTENSIONS:
            etool, efn = EXTENSIONS[op]
            est, eex, edet, enote = classify(efn())
            row["after_extension"] = {"tested_against": etool, "status": est,
                                      "exec_ok": eex, "detect_ok": edet, "note": enote}
        rows.append(row)
    by_ri = {}
    for r in rows:
        by_ri.setdefault(r["ri"], []).append(r["status"])
    roll = {}
    for ri, sts in by_ri.items():
        if all(s == NOT_TESTED for s in sts):
            roll[ri] = NOT_TESTED
        elif all(s == COVERED for s in sts):
            roll[ri] = COVERED
        elif COVERED in sts:
            roll[ri] = PARTIAL
        elif UNRESOLVED in sts:
            roll[ri] = UNRESOLVED
        else:
            roll[ri] = NOT_COVERED
    return {"operations": rows, "per_instrument": roll}


def render(m):
    out = ["CORRESPONDENCE MATRIX (tested; coverage is relative to the tool named)",
           "exec_ok = ran; detect_ok = separated the known-positive from the known-negative", ""]
    for r in m["operations"]:
        out.append("%-6s %-18s exec=%-5s detect=%-5s %s" % (
            r["ri"], r["status"], r["exec_ok"], r["detect_ok"], r["operation"]))
        out.append("       vs %s -- %s" % (r["tested_against"], r["note"]))
        if "after_extension" in r:
            x = r["after_extension"]
            out.append("       AFTER EXTENSION %s via %s -- %s" % (x["status"], x["tested_against"], x["note"]))
    out += ["", "PER PROPOSED INSTRUMENT"]
    for ri in sorted(m["per_instrument"]):
        out.append("  %s  %s" % (ri, m["per_instrument"][ri]))
    return "\n".join(out)


if __name__ == "__main__":
    if sys.argv[1:2] == ["--selftest"]:
        print("correspondence.py is a matrix; checks are in selftest.py")
        sys.exit(2)
    m = matrix()
    print(json.dumps(m, indent=1) if sys.argv[1:2] == ["--json"] else render(m))
