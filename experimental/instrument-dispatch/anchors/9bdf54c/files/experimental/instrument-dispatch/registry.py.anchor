"""
registry -- the instruments the dispatcher can route to, as DATA plus thin adapters.

Status: v0, co-authored (Claude Opus 5.5 with Kavik), 2026-11-30. CC0. Stdlib only.

Each entry is a reference to a canonical implementation in its own repository,
pinned by sha256 at Simulators main b40dfde / method-layer main 6dfb106. No
instrument is copied here. An adapter only translates an event payload into the
instrument's own call and translates the instrument's own verdict into a
finding STATE (envelope.FINDING_STATES); the verdict itself is carried verbatim
as assessment_outcome and the native return is carried whole.

Activation conditions are declarative and inspectable: a list of
{field, op, value[, key]} clauses over the event, ALL of which must hold.
Ops: exists, ==, in, len>=, distinct>= (distinct values of `key` across a list).
`requires` lists the payload fields the adapter needs; an applicable event
missing one is reported INSUFFICIENT_INPUT, not run on a default.

Finding-state mapping is the one place an adapter makes a judgement, and every
mapping is printed in DISPATCH_PROCEDURE.md so it can be disagreed with.
"""
import envelope as E
import revalidation as RV

SIM_COMMIT = "b40dfdee8ee70310c62b712d8c2dc5c172c3f30e"
ML_COMMIT = "6dfb106"

# --------------------------------------------------------------- adapters

def _ri01(payload, mod):
    srcs = payload["sources"]
    undeclared = [s["id"] for s in srcs if "shared_nodes" not in s]
    chans = [mod.Channel(s["id"], not s.get("shared_nodes")) for s in srcs]
    case = mod.Case("event", "event", "held", set(), chans)
    native = {"n_nominal": case.n_nominal, "n_eff": case.n_eff,
              "collapsed": [s["id"] for s in srcs if s.get("shared_nodes")],
              "undeclared": undeclared}
    if undeclared:
        st = E.UNKNOWN
        msg = "shared-node status undeclared for %s" % undeclared
    elif case.n_eff < case.n_nominal:
        st = E.PRESENT
        msg = "%d nominal sources carry %d independent" % (case.n_nominal, case.n_eff)
    else:
        st = E.ESTABLISHED_ABSENT
        msg = "no collapse among declared shared nodes"
    return native, st, msg, "n_eff=%d/n_nominal=%d" % (case.n_eff, case.n_nominal), \
        ["shared nodes are coder-declared; an undeclared shared node is invisible"]


def _ri02(payload, mod):
    store = mod.VintageStore()
    for v in payload["versions"]:
        store.add(v["series_id"], v["period"], v["release_date"], v["value"])
    asof = payload["as_of"]
    rows = []
    for op in payload["operands"]:
        cur = store.as_of(op["series_id"], op["period"], asof)
        rows.append({"operand": op["name"], "used_release": op["release_date"],
                     "current_release": cur.release_date if cur else None,
                     "used_value": op["value"],
                     "current_value": cur.value if cur else None})
    stale = [r["operand"] for r in rows if r["current_release"] is None]
    differ = [r["operand"] for r in rows
              if r["current_release"] is not None and r["used_release"] != r["current_release"]]
    releases = sorted({op["release_date"] for op in payload["operands"]})
    native = {"as_of": asof, "rows": rows, "operand_releases": releases}
    if stale:
        st, msg = E.UNKNOWN, "no version as of %s for %s" % (asof, stale)
    elif differ or len(releases) > 1:
        st = E.PRESENT
        msg = "operands from %d releases; not current as of %s: %s" % (
            len(releases), asof, differ or "-")
    else:
        st, msg = E.ESTABLISHED_ABSENT, "all operands from one current release"
    return native, st, msg, "mixed" if st == E.PRESENT else st, \
        ["vintage logic is VintageStore.as_of; the mixed-release test is adapter logic"]


def _ri03(payload, mod):
    verdict, why = mod.compare(payload["frame_a"], payload["frame_b"])
    st = {"UNDETERMINED": E.UNKNOWN,
          "DIRECTLY COMPARABLE": E.ESTABLISHED_ABSENT}.get(verdict, E.PRESENT)
    return {"verdict": verdict, "why": why}, st, why, verdict, \
        ["comparability is string equality over declared fields (DF_003)"]


def _ri04(payload, mod):
    t = mod.Citation(**payload["citation"]).transfers()
    st = {"DOES_NOT_TRANSFER": E.PRESENT, "UNASSESSED": E.UNKNOWN,
          "TRANSFERS": E.ESTABLISHED_ABSENT}[t["verdict"]]
    return t, st, "term %r: %s" % (t["term"], t["verdict"]), t["verdict"], \
        ["the three answers are a reader's declaration (declared_by)"]


def _ri05_reval(payload, mod, clock_mod=None):
    clock_fn = getattr(clock_mod, "derive_clock", None) if clock_mod else None
    r = RV.revalidate(payload["record"], payload.get("observations", {}),
                      payload["as_of"], clock_fn=clock_fn)
    st = {RV.INVALIDATED: E.PRESENT, RV.REQUIRES_REVALIDATION: E.UNKNOWN,
          RV.UNRESOLVED: E.UNMEASURED, RV.APPLICABLE: E.ESTABLISHED_ABSENT}[r["verdict"]]
    return r, st, "%s: %s" % (r["assumption_id"], r["verdict"]), r["verdict"], \
        ["expiry conditions are declared by the record author"]


def _ri05_clock(payload, mod):
    c = mod.derive_clock({"clock": payload["clock"]})
    native = {k: (v if isinstance(v, (str, int, float, type(None), list, dict)) else repr(v))
              for k, v in c.items() if k != "findings"}
    native["findings"] = [repr(f) for f in c.get("findings", [])]
    nc = c.get("next_check")
    if c["state"] != "DERIVED" and c["state"] != getattr(mod, "DERIVED_CLOCK", "DERIVED"):
        st = E.UNMEASURED if "UNDERIVABLE" in str(c["state"]) else E.UNKNOWN
    elif isinstance(nc, str) and nc[:10] < payload["as_of"]:
        st = E.PRESENT
    else:
        st = E.ESTABLISHED_ABSENT
    return native, st, "clock %s next_check %s" % (c["state"], nc), str(c["state"]), \
        ["shelf life = time_constant / |coupling|; condition expiry is not read here"]


_GRADE_STATE = {"MEASURED_PRESENT": E.PRESENT, "MEASURED_ABSENT": E.ESTABLISHED_ABSENT,
                "UNMEASURED": E.UNMEASURED, "UNDERPOWERED": E.BELOW_DETECTION_FLOOR,
                "IMPOSED": E.EXCLUDED, "MEASURED_DISCARDED": E.EXCLUDED}


def _ri06(payload, mod):
    layer = mod.load_layer(payload["layer"])
    g = layer.grade.value
    blanks = {"NODATA": 0, "NOTFOUND": 0}
    for v in layer.cells.values():
        k = getattr(v, "value", v)
        if k in blanks:
            blanks[k] += 1
    asserted = payload["asserted"]          # "absent" | "present"
    layer_state = _GRADE_STATE[g]
    if asserted == "absent" and layer_state != E.ESTABLISHED_ABSENT:
        st = E.PRESENT
        msg = "absence asserted on a layer graded %s" % g
    elif asserted == "present" and layer_state != E.PRESENT:
        st = E.PRESENT
        msg = "presence asserted on a layer graded %s" % g
    else:
        st, msg = E.ESTABLISHED_ABSENT, "assertion matches layer grade %s" % g
    return {"grade": g, "layer_state": layer_state, "blanks": blanks,
            "asserted": asserted}, st, msg, g, \
        ["the grade is the layer author's declaration"]


def _ri07_join(payload, mod):
    a = mod.load_layer(payload["layer_a"])
    b = mod.load_layer(payload["layer_b"])
    rels = [mod.Relation.from_dict(r) for r in payload.get("relations", [])]
    res = mod.can_join(a, b, rels)
    v = res.verdict.value
    st = {"COMMENSURABLE": E.ESTABLISHED_ABSENT, "UNDECLARED": E.UNKNOWN}.get(v, E.PRESENT)
    native = res.to_dict() if hasattr(res, "to_dict") else {"verdict": v}
    return native, st, "join %s" % v, v, \
        ["a declared Relation licenses a join; whether the relation is TRUE is not checked"]


def _ri07_sourced(payload, mod):
    rows = []
    for ev in payload["evidence"]:
        loc = mod.Locator(ev["locator"]["doc"], ev["locator"]["line_no"])
        span = tuple(ev["span"]) if ev.get("span") is not None else None
        s = mod.Sourced(ev.get("value"), ev.get("source_text"), loc,
                        span=span, derivation=ev.get("derivation"))
        g = mod.gate(s)
        rows.append("PASS" if g is s else "UNRATED:%s" % g.reason)
    bad = [r for r in rows if r != "PASS"]
    st = E.PRESENT if bad else E.ESTABLISHED_ABSENT
    return {"gate": rows}, st, "%d of %d evidence items unrated" % (len(bad), len(rows)), \
        "UNRATED" if bad else "PASS", \
        ["checks the three fields agree; does not check the source is true"]


def _ri05_dependents(payload, mod):
    deps = payload["dependents"]
    return {"dependents": deps}, E.PRESENT, "dependent calculations to review: %s" % deps, \
        "REVIEW_LISTED", ["lists dependents only; recomputes nothing"]


# --------------------------------------------------------------- registry

INSTRUMENTS = [
    {"id": "ri01.effective_redundancy", "ri": "RI-01", "repo": "Simulators",
     "path": "effective-redundancy-audit/effective_redundancy.py",
     "pin": "6df8aeaab5e2684c1e8fe528931ba9105cb9aff2447ef939696acb306fc6d6f8",
     "finder_entry": None, "function": "Case.n_eff",
     "when": [{"field": "type", "op": "==", "value": "CLAIM_SUPPORT"},
              {"field": "payload.sources", "op": "len>=", "value": 2}],
     "requires": ["sources"], "vocabulary": "n_eff/n_nominal", "adapter": _ri01},
    {"id": "ri02.vintage_as_of", "ri": "RI-02", "repo": "Simulators",
     "path": "labor-instrument/vintage_store.py",
     "pin": "26e4f7b08811dcd1cb6562b202db4748a9dfcce1ac9ae59cc212eb870a03ef72",
     "finder_entry": None, "function": "VintageStore.as_of",
     "when": [{"field": "type", "op": "==", "value": "VALUE_COMBINATION"},
              {"field": "payload.operands", "op": "len>=", "value": 2}],
     "requires": ["operands", "versions", "as_of"], "vocabulary": "release dates",
     "adapter": _ri02},
    {"id": "ri03.declared_frame", "ri": "RI-03", "repo": "Simulators",
     "path": "declared-frame/v2/check_frame.py",
     "pin": "5903dfcc7ae58e255053115b1ab612ab41ea23df27ded0799328fd8b444ec541",
     "finder_entry": "declared-frame", "function": "compare",
     "when": [{"field": "type", "op": "==", "value": "BOUNDARY_TRANSFER"}],
     "requires": ["frame_a", "frame_b"], "vocabulary": "check_frame verdicts",
     "adapter": _ri03},
    {"id": "ri04.citation_transfer", "ri": "RI-04", "repo": "Simulators",
     "path": "term-drift-citation/citation.py",
     "pin": "d73d913b0fc755554a19390f8ca55f7665435eec229bb6ce217bfe55a2ec9f98",
     "finder_entry": None, "function": "Citation.transfers",
     "when": [{"field": "type", "op": "in", "value": ["TERM_TRANSLATION", "TERM_RENAME"]}],
     "requires": ["citation"], "vocabulary": "TRANSFERS/DOES_NOT_TRANSFER/UNASSESSED",
     "adapter": _ri04},
    {"id": "ri05.assumption_revalidation", "ri": "RI-05", "repo": "method-layer",
     "path": "experimental/instrument-dispatch/revalidation.py", "pin": None,
     "finder_entry": None, "function": "revalidate",
     "when": [{"field": "type", "op": "==", "value": "INHERITED_ASSUMPTION"}],
     "requires": ["record", "as_of"], "vocabulary": "revalidation verdicts",
     "adapter": _ri05_reval, "also_loads": ("Simulators", "claim-record/record.py")},
    {"id": "ri05.claim_clock", "ri": "RI-05", "repo": "Simulators",
     "path": "claim-record/record.py",
     "pin": "777a4a3bca49da5ca8af149c403d764cb567cc2d2c7629bbd2d3b2a0a4866e90",
     "finder_entry": "claim-record", "function": "derive_clock",
     "when": [{"field": "payload.clock", "op": "exists"}],
     "requires": ["clock", "as_of"], "vocabulary": "claim-record clock states",
     "adapter": _ri05_clock},
    {"id": "ri05.dependent_review", "ri": "RI-05", "repo": "method-layer",
     "path": "experimental/instrument-dispatch/registry.py", "pin": None,
     "finder_entry": None, "function": "list dependents",
     "when": [{"field": "type", "op": "==", "value": "ASSUMPTION_INVALIDATED"}],
     "requires": ["dependents"], "vocabulary": "REVIEW_LISTED", "adapter": _ri05_dependents},
    {"id": "ri06.register_grade", "ri": "RI-06", "repo": "method-layer",
     "path": "premise-traceability/register_map.py",
     "pin": "e6e48f5a65a1c27ac9bb93ba92ccc06fe60a53aef739ffb1bba49a697fe0f6fc",
     "finder_entry": "register_map", "function": "load_layer + Grade",
     "when": [{"field": "type", "op": "==", "value": "ABSENCE_INFERENCE"}],
     "requires": ["layer", "asserted"], "vocabulary": "register_map Grade",
     "adapter": _ri06},
    {"id": "ri07.register_join", "ri": "RI-07", "repo": "method-layer",
     "path": "premise-traceability/register_map.py",
     "pin": "e6e48f5a65a1c27ac9bb93ba92ccc06fe60a53aef739ffb1bba49a697fe0f6fc",
     "finder_entry": "register_map", "function": "can_join",
     "when": [{"field": "type", "op": "==", "value": "PREMISE_PROMOTION"}],
     "requires": ["layer_a", "layer_b"], "vocabulary": "JoinVerdict",
     "adapter": _ri07_join},
    {"id": "ri07.sourced_gate", "ri": "RI-07", "repo": "Simulators",
     "path": "tools/sourced.py",
     "pin": "2d26e764a17e6465adcbe22bcead417a9ac6300147ac4406cea1c6c0f9cf97c6",
     "finder_entry": "sourced", "function": "gate",
     "when": [{"field": "payload.evidence", "op": "len>=", "value": 1}],
     "requires": ["evidence"], "vocabulary": "PASS/UNRATED", "adapter": _ri07_sourced},
]


def by_id(reg=None):
    return {i["id"]: i for i in (reg or INSTRUMENTS)}
