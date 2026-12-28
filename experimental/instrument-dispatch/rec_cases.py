#!/usr/bin/env python3
"""
rec_cases -- one fixture per reproduced finding (REC-02..REC-18) and per settled
contract entry, run against the code before the 2026-12-28 round and against now.

Status: v0, Claude (Anthropic family), 2026-12-28. CC0. Stdlib only (plus the git CLI
for the before side). All inputs CONSTRUCTED. Written before the fixes and first run on
the unfixed code (samples/rec_cases.before.txt).

Before side: commit d3f3d9a, the head before the round. Its dispatcher, envelope,
registry, revalidation and correspondence are byte-identical to 4d62424, the commit
the three reviews and reconciliation-01 froze.

Each case returns (defect seen, expected output established, observed), the two judged
apart as in baseline_check (P:F05). CONTROL cases must hold on BOTH sides: they show a
fix did not take away something that worked.

  CORRECTED      before: defect reproduced; now: expected output established
  HELD           a control, established on both sides
  NOT_DEMONSTRATED / NOT_EXECUTED   printed, never counted as corrected

    python3 rec_cases.py               table; exit 0 all corrected or held, 1 any not
                                       demonstrated, 3 before side not reachable (the now
                                       side is still judged), 4 some case not executed
    python3 rec_cases.py --root DIR    JSON for the modules in DIR
"""
import contextlib
import io
import json
import os
import shutil
import subprocess
import sys
import tempfile
import types

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(HERE))
BEFORE = "d3f3d9ae12892e4b32fefcc6aa3b292b44fe51a6"
FOLDER = "experimental/instrument-dispatch"
NAN = float("nan")

RECORD = {"assumption_id": "rec-A", "category": "transportation_substitution_capacity",
          "original_formulation": "f",
          "calibration_interval": {"start": "2020-01-01", "end": "2025-12-31"},
          "last_verified": {"date": "2024-06-01", "conditions": {}}, "evidence": [],
          "dependents": ["d"],
          "expiry_conditions": [{"variable": "v", "op": "<", "threshold": 250, "basis": "b"}]}


def ob(v, d, grade="MEASURED_PRESENT", source="s"):
    return {"v": {"value": v, "as_of": d, "grade": grade, "source": source}}


def local(iid, adapter, typ="RC", **kw):
    d = {"id": iid, "ri": "RC", "repo": "method-layer", "path": FOLDER + "/registry.py",
         "pin": None, "finder_entry": None, "function": "p", "requires": [], "vocabulary": "p",
         "when": [{"field": "type", "op": "==", "value": typ}], "adapter": adapter,
         "absence_observable": True, "observability_reason": "p"}
    d.update(kw)
    return d


class _Channel(object):
    def __init__(self, name, independent):
        self.independent = independent


class _Case(object):
    def __init__(self, a, b, c, nodes, channels):
        dep = sum(not x.independent for x in channels)
        self.n_eff = len(channels) - dep + (1 if dep else 0)


STUB_REDUNDANCY = types.SimpleNamespace(Channel=_Channel, Case=_Case)


class _Finding(object):
    code, field, detail = "CLOCK_NOT_DERIVED", "clock.measured_on", "no instant"

    def __repr__(self):
        return "%s[%s] %s" % (self.code, self.field, self.detail)


def run(root):
    sys.path.insert(0, root)
    import baseline_check as B
    import correspondence as C
    import dispatcher as D
    import envelope as E
    import locate as L
    import registry as R
    import revalidation as RV
    reg, out = R.by_id(), {}
    sim = L.simulators_root() is not None

    def case(name, fn, control=False, needs_sim=False):
        if needs_sim and not sim:
            out[name] = {"verdict": "SKIPPED", "control": control,
                         "observed": "Simulators not reachable"}
            return
        try:
            defect, ok, seen = fn()
            out[name] = {"verdict": "RAN", "control": control, "defect": bool(defect),
                         "expected_established": bool(ok), "observed": seen}
        except Exception as exc:
            out[name] = {"verdict": "ERROR", "control": control,
                         "observed": "%s: %s" % (type(exc).__name__, exc)}

    def one(iid, typ, payload, **mods):
        """Dispatch one registered instrument; stub modules stand in for Simulators."""
        inst, old = reg[iid], dict(D._MOD_CACHE)
        if "stub" in mods:
            D._MOD_CACHE[(inst["repo"], inst["path"])] = mods["stub"]
        try:
            return D.dispatch({"event_id": "r", "type": typ, "payload": payload}, [inst])
        finally:
            D._MOD_CACHE.clear()
            D._MOD_CACHE.update(old)

    def env0(rec):
        e = rec["envelopes"][0]
        return e, (e["finding"] or {}).get("state")

    def ri01(sources):
        return env0(one("ri01.effective_redundancy", "CLAIM_SUPPORT", {"sources": sources},
                        stub=STUB_REDUNDANCY))

    def rc(insts, payload=None, typ="RC"):
        return D.dispatch({"event_id": "r", "type": typ, "payload": payload or {}}, insts)

    def reval(rec, obs, as_of):
        try:
            return RV.revalidate(rec, obs, as_of)
        except RV.RecordError as exc:
            return {"verdict": "REFUSED", "notes": [str(exc)], "conditions": []}

    # ------------------------------------------------- REC-02 and C-02: the harness
    def with_env(found):
        seen = {}

        def fake(cmd, **kw):
            seen.update(kw.get("env") or {"SIMULATORS_PATH": None})
            return types.SimpleNamespace(returncode=0, stdout=b"{}", stderr=b"")
        old = B.subprocess.run, L.simulators_root, os.environ.pop("SIMULATORS_PATH", None)
        B.subprocess.run, L.simulators_root = fake, lambda: found
        try:
            B._cases(root)
        finally:
            B.subprocess.run, L.simulators_root = old[0], old[1]
            if old[2] is not None:
                os.environ["SIMULATORS_PATH"] = old[2]
        return seen.get("SIMULATORS_PATH")
    case("REC-02 before side told where the sibling Simulators is",
         lambda: (lambda s: (s is None, s == "/x", "SIMULATORS_PATH=%r" % s))(with_env("/x")))
    case("REC-02 control: none found, none invented",
         lambda: (lambda s: (s is not None, s is None, "SIMULATORS_PATH=%r" % s))(with_env(None)),
         control=True)

    def exit_code(base, fix):
        st, bc, fc = B.classify(base, fix)
        rows = [{"case": "x", "status": st, "baseline_class": bc, "fix_class": fc,
                 "baseline": base, "fix": fix}]
        old = B.compare
        B.compare = lambda *a: (rows, {"sources": {}, "missing": []})
        try:
            with contextlib.redirect_stdout(io.StringIO()):
                return B.main([])
        finally:
            B.compare = old
    BAD = {"verdict": "DEFECT", "defect": True, "expected_established": False}
    GOOD = {"verdict": "CLEAN", "defect": False, "expected_established": True}
    SKIP = {"verdict": "SKIPPED"}
    case("C-02 a case not executed has its own exit status",
         lambda: (lambda c: (c == 0, c == 4, "exit %s" % c))(exit_code(BAD, SKIP)))
    case("C-02 control: corrected exits 0, not demonstrated exits 1",
         lambda: (lambda a, b: (False, (a, b) == (0, 1), "exits %s %s" % (a, b)))(
             exit_code(BAD, GOOD), exit_code(BAD, BAD)), control=True)

    # ------------------------------------------------- RI-01 input integrity, C-06
    case("REC-03 shared_nodes null is not a declaration",
         lambda: (lambda e, s: (s == E.EXCLUDED, s == E.UNKNOWN, s))(
             *ri01([{"id": "a", "shared_nodes": None}, {"id": "b", "shared_nodes": []}])))
    case("REC-03 control: two empty lists stay EXCLUDED",
         lambda: (lambda e, s: (False, s == E.EXCLUDED, s))(
             *ri01([{"id": "a", "shared_nodes": []}, {"id": "b", "shared_nodes": []}])), control=True)
    case("REC-04 duplicate source id refused",
         lambda: (lambda e, s: (s == E.PRESENT, e["execution"] == E.EXEC_FAILED
                                and "duplicate" in " ".join(e["unresolved_conditions"]),
                                "%s %s" % (e["execution"], s)))(
             *ri01([{"id": "s1", "shared_nodes": ["a"]}, {"id": "s1", "shared_nodes": ["b"]}])))
    case("REC-05 bare string shared_nodes refused",
         lambda: (lambda e, s: (s == E.PRESENT, e["execution"] == E.EXEC_FAILED
                                and "list" in " ".join(e["unresolved_conditions"]),
                                "%s %s" % (e["execution"], s)))(
             *ri01([{"id": "a", "shared_nodes": "lab-K"}, {"id": "b", "shared_nodes": "lab-Z"}])))
    case("REC-04/05 control: declared shared node still collapses",
         lambda: (lambda e, s: (False, s == E.PRESENT and e["native_output"]["n_eff"] == 1, s))(
             *ri01([{"id": "a", "shared_nodes": ["lab-K"]}, {"id": "b", "shared_nodes": ["lab-K"]}])),
         control=True)
    case("C-06 established collapse not hidden by a third undeclared source",
         lambda: (lambda e, s: (s == E.UNKNOWN, s == E.PRESENT and "c" in
                                " ".join(e["unresolved_conditions"]),
                                "%s %s" % (s, e["assessment_outcome"])))(
             *ri01([{"id": "a", "shared_nodes": ["k"]}, {"id": "b", "shared_nodes": ["k"]},
                    {"id": "c"}])))
    case("C-06 control: undeclared source and no collapse stays UNKNOWN",
         lambda: (lambda e, s: (False, s == E.UNKNOWN, s))(
             *ri01([{"id": "a", "shared_nodes": ["k"]}, {"id": "b", "shared_nodes": ["z"]},
                    {"id": "c"}])), control=True)

    # ------------------------------------------------- result loss
    def parent(followups):
        return local("rc.parent", lambda p, m: ({"followup_events": followups, "n": 1},
                                                E.PRESENT, "done", "done", []))

    def follow(followups, extra=()):
        rec = rc([parent(followups)] + list(extra))
        return rec, rec["records"][0]["status"]
    case("REC-06 malformed follow-up leaves the parent result",
         lambda: (lambda r, s: (s == E.EXEC_FAILED, s == E.EXEC_OK
                                and r["envelopes"][0]["native_output"]["n"] == 1
                                and len(r.get("followup_failures", [])) == 1,
                                "%s failures=%s" % (s, len(r.get("followup_failures", [])))))(
             *follow([{"no_type": 1}])))

    def child_fault():
        kid = local("rc.kid", lambda p, m: ({}, E.PRESENT, "k", "k", []), typ="KID", pin="x")
        peer = local("rc.peer", lambda p, m: ({}, E.PRESENT, "p", "p", []), typ="KID")
        old = L.version_state

        def broken(*a):
            raise PermissionError("synthetic")
        L.version_state = broken
        try:
            r, s = follow([{"type": "KID"}], [kid, peer])
        finally:
            L.version_state = old
        ran = [e["instrument_id"] for f in r["followups"] for e in f["envelopes"]]
        return s == E.EXEC_FAILED, s == E.EXEC_OK and ran == ["rc.peer"], "%s child ran %s" % (s, ran)
    case("REC-06 version-check fault in a child stays in the child", child_fault)
    case("REC-06 control: a well-formed follow-up runs",
         lambda: (lambda r, s: (False, s == E.EXEC_OK and r["followups"][0]["envelopes"][0]
                                ["instrument_id"] == "rc.kid", s))(
             *follow([{"type": "KID"}], [local("rc.kid", lambda p, m: ({}, E.PRESENT, "k", "k", []),
                                               typ="KID")])), control=True)

    def bad_state():
        e = rc([local("rc.bad", lambda p, m: ({"payload": "native"}, "NOT_A_STATE", "x", "x", []))]
               )["envelopes"][0]
        return e["native_output"] is None, (e["native_output"] == {"payload": "native"}
                                            and e["execution"] == E.EXEC_FAILED
                                            and e["finding"] is None), repr(e["native_output"])
    case("REC-07 native output kept when the adapter's state is refused", bad_state)

    def unserialisable():
        good = local("rc.good", lambda p, m: ({}, E.PRESENT, "g", "g", []))
        r = rc([local("rc.odd", lambda p, m: ({1: "a", "b": 2}, E.PRESENT, "x", "x", [])), good])
        return False, [x["status"] for x in r["records"]] == [E.EXEC_FAILED, E.EXEC_OK], \
            str([x["status"] for x in r["records"]])
    case("REC-07 control: an output that cannot be hashed fails alone", unserialisable, control=True)

    # ------------------------------------------------- RI-07 join
    LAY = {"measurand": "m1", "range": "r", "instrument": "i", "grade": "MEASURED_PRESENT",
           "resolution": 1}

    def join(rels):
        return env0(one("ri07.register_join", "PREMISE_PROMOTION",
                        {"layer_a": LAY, "layer_b": dict(LAY, measurand="m2"), "relations": rels}))
    case("REC-08 a declared Relation reaches can_join",
         lambda: (lambda e, s: (e["execution"] == E.EXEC_FAILED,
                                e["assessment_outcome"] == "COMMENSURABLE",
                                "%s %s" % (e["execution"], e["assessment_outcome"])))(
             *join([{"measurand_a": "m1", "measurand_b": "m2", "via": "conversion table"}])))
    case("REC-08 control: no relation stays UNJOINED",
         lambda: (lambda e, s: (False, e["assessment_outcome"] == "UNJOINED",
                                e["assessment_outcome"]))(*join([])), control=True)

    # ------------------------------------------------- revalidation, time
    def v(r):
        return "%s %s" % (r["verdict"], r["notes"])
    case("REC-09 last_verified after as_of refused, and says so",
         lambda: (lambda r: (not any("last_verified" in n for n in r["notes"]),
                             r["verdict"] == RV.UNRESOLVED
                             and any("last_verified" in n for n in r["notes"]), v(r)))(
             reval(dict(RECORD, last_verified={"date": "2030-01-01", "conditions": {}}),
                   ob(300, "2025-01-01"), "2025-06-01")))
    LATER = dict(RECORD, last_verified={"date": "2026-03-01", "conditions": {}})
    case("REC-10 evidence older than the last verification is not fresh",
         lambda: (lambda r: (r["verdict"] == RV.APPLICABLE,
                             r["verdict"] == RV.REQUIRES_REVALIDATION, r["verdict"]))(
             reval(LATER, ob(300, "2026-01-15"), "2026-06-01")))
    case("REC-10 control: evidence newer than both dates is fresh",
         lambda: (lambda r: (False, r["verdict"] == RV.APPLICABLE, r["verdict"]))(
             reval(LATER, ob(300, "2026-04-01"), "2026-06-01")), control=True)
    for label, cal in (("inverted", {"start": "2026-01-01", "end": "2020-01-01"}),
                       ("start missing", {"end": "2025-12-31"})):
        case("REC-11 calibration interval %s refused" % label,
             lambda cal=cal: (lambda r: (r["verdict"] == RV.APPLICABLE, r["verdict"] == "REFUSED",
                                         r["verdict"]))(
                 reval(dict(RECORD, calibration_interval=cal), ob(300, "2025-01-01"), "2025-06-01")))
    case("REC-12 NaN observation decides nothing",
         lambda: (lambda r: (r["verdict"] == RV.APPLICABLE, r["verdict"] == RV.UNRESOLVED,
                             r["verdict"]))(reval(RECORD, ob(NAN, "2025-01-01"), "2025-06-01")))
    case("REC-12 NaN threshold refused",
         lambda: (lambda r: (r["verdict"] == RV.APPLICABLE, r["verdict"] == "REFUSED",
                             r["verdict"]))(
             reval(dict(RECORD, expiry_conditions=[dict(RECORD["expiry_conditions"][0],
                                                        threshold=NAN)]),
                   ob(300, "2025-01-01"), "2025-06-01")))
    case("REC-09/11/12 control: safe value APPLICABLE, crossed value INVALIDATED",
         lambda: (lambda a, b: (False, (a, b) == (RV.APPLICABLE, RV.INVALIDATED), "%s %s" % (a, b)))(
             reval(RECORD, ob(300, "2025-01-01"), "2025-06-01")["verdict"],
             reval(RECORD, ob(100, "2025-01-01"), "2025-06-01")["verdict"]), control=True)

    # ------------------------------------------------- routing
    def dup():
        r = rc([local("rc.dup", lambda p, m: ({}, E.PRESENT, "x", "x", []))] * 2)
        return len(r["envelopes"]) == 2, (len(r["envelopes"]) == 1 and
                                          "duplicate" in str(r["routing_failures"])), \
            "ran %d, routing_failures %d" % (len(r["envelopes"]), len(r["routing_failures"]))
    case("REC-14 a duplicate registry id does not run twice", dup)
    DIST = {"field": "payload.xs", "op": "distinct>=", "value": 2, "key": "k"}
    case("REC-15 an item without the key is not a distinct value",
         lambda: (lambda h: (h, not h, "holds=%s" % h))(
             D.clause_holds({"payload": {"xs": [{"k": "a"}, {}]}}, DIST)))
    case("REC-15 control: two real values hold",
         lambda: (lambda h: (False, h, "holds=%s" % h))(
             D.clause_holds({"payload": {"xs": [{"k": "a"}, {"k": "b"}]}}, DIST)), control=True)

    # ------------------------------------------------- envelope fields
    def rev_env(obs):
        return env0(one("ri05.assumption_revalidation", "INHERITED_ASSUMPTION",
                        {"record": RECORD, "observations": obs, "as_of": "2025-06-01"}))[0]
    case("REC-16 REQUIRES_REVALIDATION fills revalidation_requirements",
         lambda: (lambda e: (e["revalidation_requirements"] == [],
                             [q.get("variable") for q in e["revalidation_requirements"]] == ["v"],
                             str(e["revalidation_requirements"])[:80]))(
             rev_env(ob(300, "2023-01-01"))))
    case("REC-16 control: APPLICABLE requires nothing",
         lambda: (lambda e: (False, e["assessment_outcome"] == RV.APPLICABLE
                             and e["revalidation_requirements"] == [], e["assessment_outcome"]))(
             rev_env(ob(300, "2025-01-01"))), control=True)

    def ev_path():
        e = rc([local("rc.ev", lambda p, m: ({}, E.PRESENT, "x", "x", [], {"evidence": ["item"]}))]
               )["envelopes"][0]["evidence_provenance"]
        n = rc([local("rc.no", lambda p, m: ({}, E.PRESENT, "x", "x", []))]
               )["envelopes"][0]["evidence_provenance"]
        return e["items"] == [], (len(e["items"]) == len(e["gate"]) == 1 and e["gate"] != ["PASS"]
                                  and n.get("state") == E.NOT_DECLARED), "%s / none: %s" % (e, n)
    case("REC-16 evidence an adapter hands over reaches the envelope", ev_path)
    EV = {"value": "42", "source_text": "yield 42 t", "locator": {"doc": "d", "line_no": 1},
          "span": [6, 8]}
    case("REC-16 ri07 gate results reach evidence_provenance",
         lambda: (lambda e: (e["evidence_provenance"]["gate"] == [],
                             e["evidence_provenance"]["gate"] == ["PASS", "UNRATED:span_mismatch"],
                             str(e["evidence_provenance"]["gate"])))(
             env0(one("ri07.sourced_gate", "RC", {"evidence": [EV, dict(EV, value="43")]}))[0]),
         needs_sim=True)
    case("REC-17 undeclared operating boundaries read NOT_DECLARED",
         lambda: (lambda s: (s == E.UNKNOWN, s == E.NOT_DECLARED, s))(
             E.wrap("i", "v", "e", [], [], E.finding(E.PRESENT, "x"))["operating_boundaries"]["state"]))

    # ------------------------------------------------- contract fixtures
    def wraps(execution, finding):
        try:
            E.wrap("i", "v", "e", [], [], finding, execution=execution)
            return "accepted"
        except E.EnvelopeError:
            return "refused"

    def c03():
        blind = {"absence_observable": False}
        insts = [local("rc.absent", lambda p, m: ({}, E.ESTABLISHED_ABSENT, "x", "x", [])),
                 local("rc.blind", lambda p, m: ({}, E.ESTABLISHED_ABSENT, "x", "x", []), **blind),
                 local("rc.floor", lambda p, m: ({}, E.BELOW_DETECTION_FLOOR, "x", "x", []), **blind),
                 local("rc.fail", lambda p, m: 1 / 0), local("rc.na", None, typ="OTHER"),
                 local("rc.none", None)]
        r = rc(insts)
        f = {e["instrument_id"]: (e["finding"] or {}).get("state") for e in r["envelopes"]}
        pairs = [(x["status"], f.get(x["instrument_id"])) for x in r["records"]]
        want = [("EXECUTED", E.ESTABLISHED_ABSENT), ("EXECUTED", E.EXCLUDED),
                ("EXECUTED", E.BELOW_DETECTION_FLOOR), ("EXECUTION_FAILED", None),
                ("NOT_APPLICABLE", None), ("NOT_EXECUTED:NO_ADAPTER", None)]
        late = [wraps(x, E.finding(E.ESTABLISHED_ABSENT, "x"))
                for x in (E.EXEC_FAILED, E.EXEC_NOT_RUN)]
        return "accepted" in late, pairs == want and late == ["refused"] * 2, \
            "six conditions apart=%s; absence on a run that failed / did not run: %s" % (
                pairs == want, late)
    case("C-03 REC-18 only an executed instrument carries a finding", c03)
    case("C-03 control: executed with, failed without a finding both accepted",
         lambda: (lambda a: (False, a == ["accepted"] * 2, str(a)))(
             [wraps(E.EXEC_OK, E.finding(E.PRESENT, "x")), wraps(E.EXEC_FAILED, None)]), control=True)

    def c04():
        e, s = env0(one("ri06.register_grade", "ABSENCE_INFERENCE",
                        {"layer": LAY, "asserted": "present"}))
        about = e["finding"].get("about")
        return s == E.ESTABLISHED_ABSENT and not about, \
            s == E.ESTABLISHED_ABSENT and bool(about) and "assertion" in about, "%s about=%s" % (s, about)
    case("C-04 the envelope names what is present or absent", c04)

    def c10():
        ev = {"event_id": "r", "type": "BOUNDARY_TRANSFER", "payload": {"frame_a": {}}}
        s = D.evaluate(D.dispatch(ev, [reg["ri03.declared_frame"]]), ["ri03.declared_frame"])
        return "not_executed" not in s, (s["correct"] == ["ri03.declared_frame"]
                                         and s.get("not_executed") == ["ri03.declared_frame"]), str(s)
    case("C-10 routed but not run is named beside the routing score", c10)

    def levels():
        insts = [local("d%d" % i, (lambda i: lambda p, m: (
            {"followup_events": [{"type": "T%d" % (i + 1)}]}, E.PRESENT, "x", "x", []))(i),
            typ="T%d" % i) for i in range(6)]
        r, seen = rc(insts, typ="T0"), []
        while True:
            seen.append([x["status"] for x in r["records"] if x["status"] != D.NOT_APPLICABLE][0])
            if not r["followups"]:
                break
            r = r["followups"][0]
        return False, seen == ["EXECUTED"] * 4 + ["NOT_EXECUTED:DEPTH_LIMIT"], str(seen)
    case("C-10 control: levels 0..MAX_DEPTH run, the next is blocked", levels, control=True)

    def c14():
        def derive_clock(rec, reg=None):
            # observation, threshold, expiry_condition: words in a comment only
            return {"state": "DERIVED", "next_check": "2030-01-01"}

        def reads_it(rec, reg=None):
            hit = "observations" in rec and rec["observations"]["v"]["value"] < 250
            return {"state": "DERIVED", "next_check": "2020-01-01" if hit else "2030-01-01"}
        got = []
        old = C._mod
        for fn in (derive_clock, reads_it):
            C._mod = lambda *a, fn=fn: types.SimpleNamespace(derive_clock=fn)
            try:
                got.append(C.classify(C.op_ri05_condition_expiry())[0])
            finally:
                C._mod = old
        return got[0] == C.COVERED, got == [C.NOT_COVERED, C.COVERED], \
            "words only: %s; behaviour: %s" % tuple(got)
    case("C-14 coverage is judged by behaviour, not by words in the source", c14)

    def clock(next_check, findings):
        stub = types.SimpleNamespace(derive_clock=lambda rec: {
            "state": "DERIVED", "next_check": next_check, "findings": findings})
        return env0(one("ri05.claim_clock", "RC", {"clock": {}, "as_of": "2025-06-01"}, stub=stub))
    case("C-15 clock diagnostics keep their fields",
         lambda: (lambda f: (isinstance(f, str), f == {"code": "CLOCK_NOT_DERIVED",
                             "field": "clock.measured_on", "detail": "no instant"}, repr(f)[:70]))(
             clock(None, [_Finding()])[0]["native_output"]["findings"][0]))
    case("M:IR-07-F2 no next_check date is not an established absence",
         lambda: (lambda e, s: (s == E.ESTABLISHED_ABSENT, s == E.UNKNOWN, s))(*clock(None, [_Finding()])))
    case("M:IR-07-F2 control: future check absent, passed check present",
         lambda: (lambda a, b: (False, (a, b) == (E.ESTABLISHED_ABSENT, E.PRESENT), "%s %s" % (a, b)))(
             clock("2030-01-01", [])[1], clock("2020-01-01", [])[1]), control=True)

    def c16():
        r = rc([local("rc.x", lambda p, m: ({}, E.PRESENT, "x", "x", []))], typ="NO_SUCH_TYPE")
        k = r.get("routing_completeness") or {}
        r2 = rc([local("rc.x", lambda p, m: ({}, E.PRESENT, "x", "x", []))])
        return not k, (k.get("state") == "NOT_ASSESSED" and k.get("event_type_in_registry") is False
                       and r2["routing_completeness"]["event_type_in_registry"] is True), str(k)
    case("C-16 the record says routing completeness was not assessed", c16)

    # ------------------------------------------------- branched entries: what the code does meanwhile
    case("C-07 (branched) a year-only date leaves the other conditions readable",
         lambda: (lambda e, s: (e["execution"] == E.EXEC_FAILED, e["execution"] == E.EXEC_OK
                                and s == E.UNMEASURED, "%s %s" % (e["execution"], s)))(
             *env0(one("ri05.assumption_revalidation", "INHERITED_ASSUMPTION",
                       {"record": RECORD, "observations": ob(300, "2025"), "as_of": "2025-06-01"}))))
    case("C-08 an observation on the calibration end date is not after it",
         lambda: (lambda r: (r["verdict"] == RV.APPLICABLE,
                             r["verdict"] == RV.REQUIRES_REVALIDATION, r["verdict"]))(
             reval(RECORD, ob(300, "2025-12-31"), "2026-06-01")))

    def c09():
        e = one("ri06.register_grade", "ABSENCE_INFERENCE", {"layer": LAY, "asserted": "present"})
        clean = " ".join(e["envelopes"][0]["unresolved_conditions"])
        old = L.version_state
        L.version_state = lambda *a: {"state": L.VERSION_DRIFT, "observed": "f" * 64, "pin": "0"}
        try:
            d = one("ri06.register_grade", "ABSENCE_INFERENCE", {"layer": LAY, "asserted": "present"})
        finally:
            L.version_state = old
        got = " ".join(d["envelopes"][0]["unresolved_conditions"])
        return "VERSION_DRIFT" not in got, "VERSION_DRIFT" in got and "VERSION_DRIFT" not in clean, \
            "drift: %r; match: %r" % (got[:40], clean[:40])
    case("C-09 (branched) version drift is written in the envelope", c09)
    return out


def before_dir(tmp):
    """The folder and register_map.py at BEFORE, from local git. False if not reachable."""
    for path in (FOLDER, "premise-traceability"):
        r = subprocess.run(["git", "-C", REPO, "ls-tree", "-r", "--name-only", BEFORE, "--", path],
                           capture_output=True, text=True)
        names = [n for n in r.stdout.splitlines() if n.endswith(".py") and "/review/" not in n]
        if r.returncode or not names:
            return False
        for n in names:
            b = subprocess.run(["git", "-C", REPO, "show", "%s:%s" % (BEFORE, n)], capture_output=True)
            if b.returncode:
                return False
            os.makedirs(os.path.dirname(os.path.join(tmp, n)), exist_ok=True)
            with open(os.path.join(tmp, n), "wb") as fh:
                fh.write(b.stdout)
    return True


def side(folder):
    sys.path.insert(0, HERE)
    import locate as L
    env = dict(os.environ, PYTHONDONTWRITEBYTECODE="1")
    if L.simulators_root():
        env["SIMULATORS_PATH"] = os.path.abspath(L.simulators_root())
    r = subprocess.run([sys.executable, os.path.abspath(__file__), "--root", folder],
                       capture_output=True, text=True, env=env, cwd=folder)
    if r.returncode:
        raise RuntimeError(r.stderr[-800:])
    return json.loads(r.stdout)


def judge(b, f):
    """b is None when the before side is not reachable."""
    if f["verdict"] == "SKIPPED" or (b and b["verdict"] == "SKIPPED"):
        return "NOT_EXECUTED"
    now = f["verdict"] == "RAN" and not f["defect"] and f["expected_established"]
    if not now:
        return "NOT_DEMONSTRATED"
    if b is None:
        return "ESTABLISHED_NOW"
    if b["verdict"] != "RAN":
        return "NOT_DEMONSTRATED"
    if f["control"]:
        return "HELD" if b["expected_established"] else "NOT_DEMONSTRATED"
    return "CORRECTED" if b["defect"] else "NOT_DEMONSTRATED"


def main(argv):
    if argv[:1] == ["--root"] and len(argv) == 2:
        print(json.dumps(run(os.path.abspath(argv[1])), indent=1))
        return 0
    if argv:
        print(__doc__)
        return 2
    now = side(HERE)
    tmp = tempfile.mkdtemp(prefix="rec-before-")
    try:
        before = side(os.path.join(tmp, FOLDER)) if before_dir(tmp) else None
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    print("before: %s" % (BEFORE[:7] if before else "NOT REACHABLE (%s not in this clone)" % BEFORE[:7]))
    n = {}
    for name, f in now.items():
        b = before.get(name) if before else None
        st = judge(b, f)
        n[st] = n.get(st, 0) + 1
        print("%-17s %s" % (st, name))
        if before:
            print("    before: %s" % b["observed"])
        print("    now:    %s" % f["observed"])
    print("\ncases: %d   " % len(now) + "   ".join("%s %d" % kv for kv in sorted(n.items())))
    if n.get("NOT_DEMONSTRATED"):
        return 1
    return 3 if before is None else 4 if n.get("NOT_EXECUTED") else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
