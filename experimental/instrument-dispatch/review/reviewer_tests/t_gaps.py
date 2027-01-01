"""Five gaps named in the review order. Each probe has a positive and a negative arm."""
from common import *

def ri01_state(sources):
    ev = {"event_id": "rev-g1", "type": "CLAIM_SUPPORT", "payload": {"sources": sources}}
    rec = D.dispatch(ev)
    env = [e for e in rec["envelopes"] if e["instrument_id"] == "ri01.effective_redundancy"]
    if not env:
        return "NOT_RUN:" + str([r for r in rec["records"] if r["instrument_id"] == "ri01.effective_redundancy"][0]["status"])
    return env[0]["finding"]["state"]

# --- G1 RI-01: shared origin derived from records, or only declared?
# Records carry a shared origin ('cites': same doc) but no coder declaration of shared_nodes.
arm("G1", "dispatch: origin only in records (would be PRESENT if derived)",
    lambda: ri01_state([{"id": "a", "cites": ["doc-X"], "shared_nodes": []},
                        {"id": "b", "cites": ["doc-X"], "shared_nodes": []}]), "PRESENT")
arm("G1", "dispatch: distinct records (negative)",
    lambda: ri01_state([{"id": "a", "cites": ["doc-X"], "shared_nodes": []},
                        {"id": "b", "cites": ["doc-Y"], "shared_nodes": []}]), "ESTABLISHED_ABSENT")
arm("G1", "dispatch: declared shared node (probe CAN return PRESENT)",
    lambda: ri01_state([{"id": "a", "shared_nodes": ["lab-K"]},
                        {"id": "b", "shared_nodes": ["lab-K"]}]), "PRESENT")
arm("G1", "dispatch: two DIFFERENT declared nodes + one clean (no shared origin)",
    lambda: ri01_state([{"id": "a", "shared_nodes": ["lab-K"]},
                        {"id": "b", "shared_nodes": ["lab-Z"]},
                        {"id": "c", "shared_nodes": []}]), "ESTABLISHED_ABSENT")
# Effective_redundancy Channel fields: is there any record input at all?
ER = load_sim("effective-redundancy-audit/effective_redundancy.py", "rev_er")
arm("G1", "Channel dataclass fields", lambda: sorted(ER.Channel.__dataclass_fields__), ["name", "survives_all_shared_nodes"])
# Candidate outside the routed set: loop-weight derives shared-ness from hop-id records.
LW = load_sim("loop-weight/loop_weight.py", "rev_lw")
arm("G1", "loop_weight classes: shared hop in records (positive)",
    lambda: len(LW._independence_classes([{"id": "a", "hops": ["h1", "h2"]}, {"id": "b", "hops": ["h2", "h3"]}])), 1)
arm("G1", "loop_weight classes: disjoint hops (negative)",
    lambda: len(LW._independence_classes([{"id": "a", "hops": ["h1"]}, {"id": "b", "hops": ["h3"]}])), 2)
def c1(other_hops):
    case = {"source_id": "S", "path": [{"id": "h1"}, {"id": "h2"}],
            "comparisons": [{"id": "x", "supplied_by": "T", "other_hop_ids": other_hops,
                             "independence_asserted": True, "agreement": 0.9}]}
    return len(LW.calibration_c1(case)["independence_assertions_contradicted"])
arm("G1", "loop_weight c1: asserted-independent contradicted by shared hop (pos)", lambda: c1(["h2"]), 1)
arm("G1", "loop_weight c1: asserted-independent, disjoint hops (neg)", lambda: c1(["h9"]), 0)
arm("G1", "is loop-weight in the dispatcher registry",
    lambda: any("loop-weight" in i["path"] for i in R.INSTRUMENTS), False)

# --- G2 RI-07: anything refuse a PROPOSED item used as a premise?
def ri07_join_with_status(status):
    lay = lambda m: {"measurand": m, "range": "r", "instrument": "i", "grade": "MEASURED_PRESENT",
                     "resolution": 1, "status": status}
    ev = {"event_id": "rev-g2", "type": "PREMISE_PROMOTION",
          "payload": {"layer_a": lay("rainfall"), "layer_b": lay("rainfall")}}
    rec = D.dispatch(ev)
    r = [x for x in rec["records"] if x["instrument_id"] == "ri07.register_join"][0]
    envs = [e for e in rec["envelopes"] if e["instrument_id"] == "ri07.register_join"]
    return (r["status"], envs[0]["assessment_outcome"] if envs else None,
            envs[0]["unresolved_conditions"] if envs else None)
arm("G2", "dispatch PREMISE_PROMOTION, layers status=PROPOSED", lambda: ri07_join_with_status("PROPOSED"), None)
arm("G2", "dispatch PREMISE_PROMOTION, layers status=OBSERVED", lambda: ri07_join_with_status("OBSERVED"), None)
arm("G2", "dispatch: any registered clause or requires reads a status/provenance field",
    lambda: sorted({c["field"] for i in R.INSTRUMENTS for c in i["when"]} | {f for i in R.INSTRUMENTS for f in i["requires"]}), None)
sys.path.insert(0, os.path.join(SIM, "route-independence"))
TS = load_sim("route-independence/tax_step.py", "rev_ts")
arm("G2", "tax_step: PROPOSED row asking REGISTERED (positive: refuse)",
    lambda: TS.tax_row("r1", "x", "y", "PROPOSED", "REGISTERED", "CARRIED:z") and "ACCEPTED", "TaxRowError")
arm("G2", "tax_step: OBSERVED row asking REGISTERED (negative)",
    lambda: TS.tax_row("r1", "x", "y", "OBSERVED", "REGISTERED", "CARRIED:z")["status"], "REGISTERED")

# --- G3 split across a reclassified boundary: decompose
sys.path.insert(0, os.path.join(SIM, "labor-instrument"))
VS = load_sim("labor-instrument/vintage_store.py", "vintage_store")
IR = load_sim("labor-instrument/instrument_registry.py", "instrument_registry")
DC = load_sim("labor-instrument/decompose.py", "rev_dc")
def dec(cross):
    s = VS.VintageStore()
    s.add("E", "2011-06", "2011-07-01", 1000); s.add("E", "2011-06", "2012-07-01", 1000)
    s.add("E", "2013-06", "2013-07-01", 1100); s.add("E", "2013-06", "2014-07-01", 1100)
    r = DC.decompose("E", "2011-06", "2013-06", s, IR.InstrumentRegistry(), "retail", crosswalk=cross)
    try:
        pt = DC.as_point(r["real_change"])
    except DC.AmbiguousPoint:
        pt = "AmbiguousPoint"
    return (tuple(r["boundary_crossing"]), tuple(r["real_change"]), r["ambiguous"], pt)
arm("G3", "decompose: ambiguous split crosswalk (positive)", lambda: dec({"retail": (20, 60)}), ((20.0, 60.0), (40.0, 80.0), True, "AmbiguousPoint"))
arm("G3", "decompose: unambiguous crosswalk (negative)", lambda: dec({"retail": 30}), ((30.0, 30.0), (70.0, 70.0), False, 70.0))
arm("G3", "dispatcher routes to decompose", lambda: any("decompose" in i["path"] for i in R.INSTRUMENTS), False)
arm("G3", "dispatch BOUNDARY_TRANSFER with a crosswalk payload: who runs",
    lambda: sorted(D.activated(D.dispatch({"event_id": "rev-g3", "type": "BOUNDARY_TRANSFER",
        "payload": {"crosswalk": {"retail": [20, 60]}, "frame_a": {}, "frame_b": {}}}))), ["ri03.declared_frame"])

# --- G4 distinct concepts consolidated under one term: category-weld
WD = load_sim("category-weld/weld.py", "rev_weld")
def weld(after_b):
    w = {"term": "syn-capacity", "tracked_by_label": "a",
         "components": [{"id": "a"}, {"id": "b"}],
         "divergences": [{"id": "d1", "readings": {"a": {"before": 10, "after": 10},
                                                   "b": {"before": 10, "after": after_b}}}]}
    s = WD.score(w)
    return (s["max_spread"], s["n_quantified"])
arm("G4", "weld.score: components diverge (positive)", lambda: weld(2), (2.0, 1))
arm("G4", "weld.score: components co-move (negative)", lambda: weld(10), (1.0, 1))
arm("G4", "weld.score: single declared component (can it find a weld undeclared?)",
    lambda: WD.score({"term": "t", "tracked_by_label": "a", "components": [{"id": "a"}],
                      "divergences": [{"id": "d", "readings": {"a": {"before": 1, "after": 5}}}]})["max_spread"], None)
arm("G4", "dispatcher routes to category-weld", lambda: any("weld" in i["path"] for i in R.INSTRUMENTS), False)
arm("G4", "dispatch TERM_RENAME (consolidation-shaped): who is applicable",
    lambda: sorted(D.applicable(D.dispatch({"event_id": "rev-g4", "type": "TERM_RENAME",
        "payload": {"terms_merged": ["nameplate", "delivered"], "into": "capacity"}}))), ["ri04.citation_transfer"])

# --- G5 routed instruments present in finder.json?
FJ = json.load(open(os.path.join(SIM, "TOOL_FINDER", "finder.json"), encoding="utf-8"))["entries"]
names = {e["name"] for e in FJ}
paths = {(e.get("repo"), (e.get("path") or "").rstrip("/")) for e in FJ}
def in_finder(inst):
    p = inst["path"]
    by_path = any(r == inst["repo"] and fp and (p == fp or p.startswith(fp + "/")) for r, fp in paths)
    return by_path
table = {i["id"]: in_finder(i) for i in R.INSTRUMENTS}
for k, v in table.items():
    arm("G5", "finder has path of %s" % k, lambda v=v: v, v)
arm("G5", "control: planted absent path not found",
    lambda: in_finder({"repo": "Simulators", "path": "no-such-folder/x.py"}), False)
arm("G5", "control: sourced path found", lambda: in_finder({"repo": "Simulators", "path": "tools/sourced.py"}), True)
idx = D.build_index()
arm("G5", "build_index finder_entry_found per instrument",
    lambda: {i["id"]: i["finder_entry_found"] for i in idx["instruments"]}, None)
arm("G5", "committed activation_index.json == regenerated build_index",
    lambda: json.load(open(os.path.join(DISP, "activation_index.json"))) == json.loads(json.dumps(idx)), True)
json.dump(RESULTS, open(os.path.join(os.path.dirname(__file__), "out_gaps.json"), "w"), indent=1, default=repr)
