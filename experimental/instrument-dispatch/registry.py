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

Finding-state mapping is the one place an adapter makes a judgement. Each
entry carries its mapping as data (`state_map`) and DISPATCH_PROCEDURE.md
prints it, so it can be disagreed with. (Review P1-21, 2026-11-30: before this
the docstring said so and the procedure did not print it.)

Observability (review P1-04; GPT requirement 2, 2026-11-30): each entry
declares `absence_observable` with a reason. An instrument that cannot observe
the quantity it would report absent must not return ESTABLISHED_ABSENT; the
dispatcher enforces this and records the downgrade, it does not hide it.

An adapter returns (native, state, statement, outcome, limits) or the same plus
a sixth dict of envelope fields it can actually fill (evidence, evidence_basis,
measurement_validity, revalidation, unresolved). Fields it cannot fill stay
NOT_DECLARED.

`about` names what each entry's finding state is a statement about (register
C-04): PRESENT / ESTABLISHED_ABSENT refer to that discrepancy, never to the
quantity in the claim. The envelope carries it beside the state.
"""
import envelope as E
import revalidation as RV

SIM_COMMIT = "b40dfdee8ee70310c62b712d8c2dc5c172c3f30e"
ML_COMMIT = "6dfb106"

# --------------------------------------------------------------- adapters

def _ri01(payload, mod):
    """Shared origin from DECLARED node names. Sources are grouped by node
    intersection (union-find); before review P1-03 any non-empty node list
    counted as collapsed with every other, so lab-K and lab-Z read as one
    origin. Absence is never ESTABLISHED (P1-04): undeclared nodes are
    invisible to this instrument, so no-collapse reads EXCLUDED.
    A null is not a declaration (REC-03); a repeated source id (REC-04) or a
    shared_nodes that is not a list (REC-05) is refused. An undeclared source can
    only merge groups, never split one, so a collapse found among the declared
    sources stands and n_eff is an upper bound (register C-06)."""
    srcs = payload["sources"]
    ids = [s["id"] for s in srcs]
    if len(set(ids)) != len(ids):
        raise ValueError("duplicate source id in %s" % ids)
    for s in srcs:
        if not isinstance(s.get("shared_nodes"), (list, tuple, type(None))):
            raise ValueError("shared_nodes of %r is not a list: %r" % (s["id"], s["shared_nodes"]))
    undeclared = [s["id"] for s in srcs if s.get("shared_nodes") is None]
    parent = {s["id"]: s["id"] for s in srcs}

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x
    owner = {}
    for s in srcs:
        for n in s.get("shared_nodes") or []:
            if n in owner:
                parent[find(s["id"])] = find(owner[n])
            else:
                owner[n] = s["id"]
    comps = {}
    for s in srcs:
        comps.setdefault(find(s["id"]), []).append(s["id"])
    groups = sorted(sorted(v) for v in comps.values())
    n_nom, n_eff = len(srcs), len(groups)
    # the canonical instrument's own arithmetic, per shared node, for comparison
    per_node = {}
    for n in sorted(owner):
        chans = [mod.Channel(s["id"], n not in (s.get("shared_nodes") or []))
                 for s in srcs]
        per_node[n] = mod.Case("event", "event", "held", {n}, chans).n_eff
    native = {"n_nominal": n_nom, "n_eff": n_eff, "groups": groups,
              "collapsed": [g for g in groups if len(g) > 1],
              "undeclared": undeclared, "n_eff_per_node_canonical": per_node}
    bound = "<=" if undeclared else "="
    if n_eff < n_nom:
        st = E.PRESENT
        msg = "%d nominal sources carry %s%d independent (shared declared nodes)" % (
            n_nom, "at most " if undeclared else "", n_eff)
    elif undeclared:
        st = E.UNKNOWN
        msg = "shared-node status undeclared for %s" % undeclared
    else:
        st = E.EXCLUDED
        msg = ("no shared node among DECLARED nodes; undeclared shared origin is "
               "outside this instrument's constitution")
    return native, st, msg, "n_eff%s%d/n_nominal=%d" % (bound, n_eff, n_nom), \
        ["shared nodes are coder-declared; an undeclared shared node is invisible",
         "grouping by node intersection is adapter logic; per-node n_eff is Case.n_eff"], \
        {"unresolved": ["shared-node status undeclared for %s" % undeclared] if undeclared else []}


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
        ["expiry conditions are declared by the record author"], \
        {"revalidation": RV.requirements(r), "evidence": list(payload["record"]["evidence"])}


def _finding_row(f):
    """A clock Finding's own fields (register C-15); its text when it has none."""
    return ({k: getattr(f, k) for k in ("code", "field", "detail")}
            if all(hasattr(f, k) for k in ("code", "field", "detail")) else repr(f))


def _ri05_clock(payload, mod):
    c = mod.derive_clock({"clock": payload["clock"]})
    native = {k: (v if isinstance(v, (str, int, float, type(None), list, dict)) else repr(v))
              for k, v in c.items() if k != "findings"}
    native["findings"] = [_finding_row(f) for f in c.get("findings", [])]
    nc = c.get("next_check")
    if c["state"] != "DERIVED" and c["state"] != getattr(mod, "DERIVED_CLOCK", "DERIVED"):
        st = E.UNMEASURED if "UNDERIVABLE" in str(c["state"]) else E.UNKNOWN
    elif not isinstance(nc, str):          # M:IR-07-F2: no date, nothing was compared
        st = E.UNKNOWN
    elif nc[:10] < payload["as_of"]:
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
    if asserted not in ("absent", "present"):  # review P1-16: refuse, never a clean result
        raise ValueError("asserted %r not in ('absent', 'present')" % (asserted,))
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
        ["the grade is the layer author's declaration"], \
        {"evidence_basis": g}


def _ri07_join(payload, mod):
    a = mod.load_layer(payload["layer_a"])
    b = mod.load_layer(payload["layer_b"])
    rels = [mod.Relation(**r) for r in payload.get("relations", [])]   # REC-08
    res = mod.can_join(a, b, rels)
    v = res.verdict.value
    st = {"COMMENSURABLE": E.ESTABLISHED_ABSENT, "UNDECLARED": E.UNKNOWN}.get(v, E.PRESENT)
    native = res.to_dict() if hasattr(res, "to_dict") else {"verdict": v}
    return native, st, "join %s" % v, v, \
        ["a declared Relation licenses a join; whether the relation is TRUE is not checked"]


def _ri07_sourced(payload, mod):
    rows, items = [], []
    for ev in payload["evidence"]:
        loc = mod.Locator(ev["locator"]["doc"], ev["locator"]["line_no"])
        span = tuple(ev["span"]) if ev.get("span") is not None else None
        s = mod.Sourced(ev.get("value"), ev.get("source_text"), loc,
                        span=span, derivation=ev.get("derivation"))
        items.append(s)
        g = mod.gate(s)
        rows.append("PASS" if g is s else "UNRATED:%s" % g.reason)
    bad = [r for r in rows if r != "PASS"]
    st = E.PRESENT if bad else E.ESTABLISHED_ABSENT
    return {"gate": rows}, st, "%d of %d evidence items unrated" % (len(bad), len(rows)), \
        "UNRATED" if bad else "PASS", \
        ["checks the three fields agree; does not check the source is true"], \
        {"evidence": items}


def _ri05_dependents(payload, mod):
    deps = payload["dependents"]
    return {"dependents": deps}, E.PRESENT, "dependent calculations to review: %s" % deps, \
        "REVIEW_LISTED", ["lists dependents only; recomputes nothing"]


# --------------------------------------------------------------- registry

INSTRUMENTS = [
    {"id": "ri01.effective_redundancy", "about": "two or more of the sources share a declared node",
     "ri": "RI-01", "repo": "Simulators",
     "path": "effective-redundancy-audit/effective_redundancy.py",
     "pin": "6df8aeaab5e2684c1e8fe528931ba9105cb9aff2447ef939696acb306fc6d6f8",
     "finder_entry": None, "function": "Case.n_eff",
     "when": [{"field": "type", "op": "==", "value": "CLAIM_SUPPORT"},
              {"field": "payload.sources", "op": "len>=", "value": 2}],
     "requires": ["sources"], "vocabulary": "n_eff/n_nominal", "state_map": 'n_eff<n_nominal among declared sources -> PRESENT; else any undeclared -> UNKNOWN; otherwise -> EXCLUDED',
     "absence_observable": False, "observability_reason": 'sees only coder-declared node names; an undeclared shared node is invisible',
     "adapter": _ri01},
    {"id": "ri02.vintage_as_of", "about": "the operands mix releases or are not current as of the date",
     "ri": "RI-02", "repo": "Simulators",
     "path": "labor-instrument/vintage_store.py",
     "pin": "26e4f7b08811dcd1cb6562b202db4748a9dfcce1ac9ae59cc212eb870a03ef72",
     "finder_entry": None, "function": "VintageStore.as_of",
     "when": [{"field": "type", "op": "==", "value": "VALUE_COMBINATION"},
              {"field": "payload.operands", "op": "len>=", "value": 2}],
     "requires": ["operands", "versions", "as_of"], "vocabulary": "release dates",
     "state_map": 'no version as of date -> UNKNOWN; >1 release or not current -> PRESENT; one current release -> ESTABLISHED_ABSENT',
     "absence_observable": True, "observability_reason": 'all operand release dates are inputs the adapter reads directly',
     "adapter": _ri02},
    {"id": "ri03.declared_frame", "about": "the two declared frames differ",
     "ri": "RI-03", "repo": "Simulators",
     "path": "declared-frame/v2/check_frame.py",
     "pin": "5903dfcc7ae58e255053115b1ab612ab41ea23df27ded0799328fd8b444ec541",
     "finder_entry": "declared-frame", "function": "compare",
     "when": [{"field": "type", "op": "==", "value": "BOUNDARY_TRANSFER"}],
     "requires": ["frame_a", "frame_b"], "vocabulary": "check_frame verdicts",
     "state_map": 'UNDETERMINED -> UNKNOWN; DIRECTLY COMPARABLE -> ESTABLISHED_ABSENT; any other verdict -> PRESENT',
     "absence_observable": True, "observability_reason": 'compares the declared frames themselves; an undeclared field reads UNDETERMINED, not comparable',
     "adapter": _ri03},
    {"id": "ri04.citation_transfer", "about": "the cited term changed its referent between measurement and use",
     "ri": "RI-04", "repo": "Simulators",
     "path": "term-drift-citation/citation.py",
     "pin": "d73d913b0fc755554a19390f8ca55f7665435eec229bb6ce217bfe55a2ec9f98",
     "finder_entry": None, "function": "Citation.transfers",
     "when": [{"field": "type", "op": "in", "value": ["TERM_TRANSLATION", "TERM_RENAME"]}],
     "requires": ["citation"], "vocabulary": "TRANSFERS/DOES_NOT_TRANSFER/UNASSESSED",
     "state_map": 'DOES_NOT_TRANSFER -> PRESENT; UNASSESSED -> UNKNOWN; TRANSFERS -> ESTABLISHED_ABSENT (downgraded by the observability guard)',
     "absence_observable": False, "observability_reason": "verdict is a function of a reader's declared answers; the instrument does not observe the referent",
     "adapter": _ri04},
    {"id": "ri05.assumption_revalidation", "about": "the assumption has expired on a declared condition",
     "ri": "RI-05", "repo": "method-layer",
     "path": "experimental/instrument-dispatch/revalidation.py", "pin": None,
     "finder_entry": None, "function": "revalidate",
     "when": [{"field": "type", "op": "==", "value": "INHERITED_ASSUMPTION"}],
     "requires": ["record", "as_of"], "vocabulary": "revalidation verdicts",
     "state_map": 'INVALIDATED -> PRESENT; REQUIRES_REVALIDATION -> UNKNOWN; UNRESOLVED -> UNMEASURED; APPLICABLE -> ESTABLISHED_ABSENT',
     "absence_observable": True, "observability_reason": 'reads each declared condition against a dated, graded observation',
     "adapter": _ri05_reval, "also_loads": ("Simulators", "claim-record/record.py")},
    {"id": "ri05.claim_clock", "about": "the claim's next check date has passed",
     "ri": "RI-05", "repo": "Simulators",
     "path": "claim-record/record.py",
     "pin": "777a4a3bca49da5ca8af149c403d764cb567cc2d2c7629bbd2d3b2a0a4866e90",
     "finder_entry": "claim-record", "function": "derive_clock",
     "when": [{"field": "payload.clock", "op": "exists"}],
     "requires": ["clock", "as_of"], "vocabulary": "claim-record clock states",
     "state_map": 'not derived: UNDERIVABLE -> UNMEASURED, else UNKNOWN; no next_check date -> UNKNOWN; next_check before as_of -> PRESENT; otherwise -> ESTABLISHED_ABSENT',
     "absence_observable": True, "observability_reason": 'next_check is arithmetic on the clock sub-fields',
     "adapter": _ri05_clock},
    {"id": "ri05.dependent_review", "about": "calculations depend on an invalidated assumption",
     "ri": "RI-05", "repo": "method-layer",
     "path": "experimental/instrument-dispatch/registry.py", "pin": None,
     "finder_entry": None, "function": "list dependents",
     "when": [{"field": "type", "op": "==", "value": "ASSUMPTION_INVALIDATED"}],
     "requires": ["dependents"], "vocabulary": "REVIEW_LISTED", "state_map": 'always PRESENT (lists dependents)',
     "absence_observable": True, "observability_reason": 'lists the dependents it is given',
     "adapter": _ri05_dependents},
    {"id": "ri06.register_grade", "about": "the assertion contradicts the layer grade",
     "ri": "RI-06", "repo": "method-layer",
     "path": "premise-traceability/register_map.py",
     "pin": "e6e48f5a65a1c27ac9bb93ba92ccc06fe60a53aef739ffb1bba49a697fe0f6fc",
     "finder_entry": "register_map", "function": "load_layer + Grade",
     "when": [{"field": "type", "op": "==", "value": "ABSENCE_INFERENCE"}],
     "requires": ["layer", "asserted"], "vocabulary": "register_map Grade",
     "state_map": 'assertion contradicts layer grade -> PRESENT; matches -> ESTABLISHED_ABSENT; asserted outside {absent, present} -> refused (EXECUTION_FAILED)',
     "absence_observable": True, "observability_reason": "compares the assertion with the layer's declared grade, both inputs",
     "adapter": _ri06},
    {"id": "ri07.register_join", "about": "the two layers cannot be joined as declared",
     "ri": "RI-07", "repo": "method-layer",
     "path": "premise-traceability/register_map.py",
     "pin": "e6e48f5a65a1c27ac9bb93ba92ccc06fe60a53aef739ffb1bba49a697fe0f6fc",
     "finder_entry": "register_map", "function": "can_join",
     "when": [{"field": "type", "op": "==", "value": "PREMISE_PROMOTION"}],
     "requires": ["layer_a", "layer_b"], "vocabulary": "JoinVerdict",
     "state_map": 'COMMENSURABLE -> ESTABLISHED_ABSENT; UNDECLARED -> UNKNOWN; any other verdict -> PRESENT',
     "absence_observable": True, "observability_reason": 'checks the declared layer fields and relations it is given',
     "adapter": _ri07_join},
    {"id": "ri07.sourced_gate", "about": "an evidence item has no usable source",
     "ri": "RI-07", "repo": "Simulators",
     "path": "tools/sourced.py",
     "pin": "2d26e764a17e6465adcbe22bcead417a9ac6300147ac4406cea1c6c0f9cf97c6",
     "finder_entry": "sourced", "function": "gate",
     "when": [{"field": "payload.evidence", "op": "len>=", "value": 1}],
     "requires": ["evidence"], "vocabulary": "PASS/UNRATED", "state_map": 'any item UNRATED -> PRESENT; all PASS -> ESTABLISHED_ABSENT',
     "absence_observable": True, "observability_reason": 'checks the three fields of each item it is given for mutual consistency',
     "adapter": _ri07_sourced},
]


def by_id(reg=None):
    return {i["id"]: i for i in (reg or INSTRUMENTS)}
