#!/usr/bin/env python3
"""
dispatcher -- Work Package A: route a structured research event to instruments.

Status: v0, co-authored (Claude Opus 5.5 with Kavik), 2026-11-30. CC0. Stdlib only.

An EVENT is {"event_id", "type", "payload": {...}}. For every registered
instrument the dispatcher evaluates the instrument's declarative activation
clauses and records, per instrument, one of:

  NOT_APPLICABLE            a clause did not hold (the failing clause is named)
  EXECUTED                  applicable, inputs present, ran; envelope carries a finding
  EXECUTION_FAILED          applicable, ran, raised; envelope carries NO finding and
                            NO outcome -- a routing or adapter failure never
                            manufactures a result, and never touches any other
                            instrument's record
  NOT_EXECUTED:<reason>     applicable but not run. Reasons, kept apart:
                              INSUFFICIENT_INPUT     a required payload field is absent
                              DEPENDENCY_NOT_PRESENT canonical file not reachable here
                              NO_ADAPTER             registered with no adapter
                              RECURSION_BLOCKED      already ran on this event type in
                                                     this chain
                              DEPTH_LIMIT            follow-up chain at max depth

Applicable-but-unexecuted instruments are a first-class section of every
result. Follow-up events an instrument emits are dispatched recursively with a
chain record; an instrument never re-activates on the same event type inside
its own chain, and depth is capped: levels 0 to MAX_DEPTH run, the next is
DEPTH_LIMIT. A follow-up that cannot be dispatched is listed in
followup_failures and leaves the parent's record as it was (REC-06).

Nothing here edits a research conclusion. The dispatcher's only outputs are the
activation record and the envelopes. Each adapter receives a deep copy of the
payload, so an adapter that writes to its input changes neither the next
instrument's input nor the caller's event (review P1-13; before this the
"no write path" sentence held for the dispatcher's own code only).

Observability guard (review P1-04): an instrument registered with
absence_observable False that returns ESTABLISHED_ABSENT is recorded EXCLUDED,
and the downgrade is written into unresolved_conditions as OBSERVABILITY_GUARD.

    python3 dispatcher.py EVENT.json        dispatch one event, print the record
    python3 dispatcher.py --procedure       print the AI-readable procedure
    python3 dispatcher.py --index           print the activation index JSON
"""
import copy
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import envelope as E          # noqa: E402
import locate as L            # noqa: E402
import registry as R          # noqa: E402

MAX_DEPTH = 3
NOT_APPLICABLE = "NOT_APPLICABLE"
INSUFFICIENT_INPUT = "INSUFFICIENT_INPUT"
DEPENDENCY_NOT_PRESENT = "DEPENDENCY_NOT_PRESENT"
NO_ADAPTER = "NO_ADAPTER"
RECURSION_BLOCKED = "RECURSION_BLOCKED"
DEPTH_LIMIT = "DEPTH_LIMIT"
ROUTING_FAILED = "ROUTING_FAILED"
OBSERVABILITY_GUARD = "OBSERVABILITY_GUARD"


def _get(event, dotted):
    cur = event
    for part in dotted.split("."):
        if not isinstance(cur, dict) or part not in cur:
            return None, False
        cur = cur[part]
    return cur, True


def clause_holds(event, c):
    val, present = _get(event, c["field"])
    op = c["op"]
    if op == "exists":
        return present
    if not present:
        return False
    if op == "==":
        return val == c["value"]
    if op == "in":
        return val in c["value"]
    if op == "len>=":
        return isinstance(val, (list, tuple)) and len(val) >= c["value"]
    if op == "distinct>=":
        return isinstance(val, list) and len({str(x[c["key"]]) for x in val  # REC-15
                                              if isinstance(x, dict)
                                              and x.get(c["key"]) is not None}) >= c["value"]
    raise ValueError("unknown op %r" % op)


def applicability(event, inst):
    rationale = []
    for c in inst["when"]:
        ok = clause_holds(event, c)
        rationale.append({"clause": c, "holds": ok})
        if not ok:
            return False, rationale
    return True, rationale


_MOD_CACHE = {}


def _module(repo, path):
    key = (repo, path)
    if key not in _MOD_CACHE:
        name = "inst_" + path.replace("/", "_").replace("-", "_").replace(".py", "")
        try:
            _MOD_CACHE[key] = L.load_module(repo, path, name)
        except Exception as exc:                    # import failure is a state
            _MOD_CACHE[key] = exc
    return _MOD_CACHE[key]


def _type_known(etype, registry):
    """Does any registry clause name this event type?"""
    return any(c["field"] == "type" and etype in (c.get("value") if c["op"] == "in"
                                                  else [c.get("value")])
               for i in registry for c in i["when"])


def dispatch(event, registry=None, depth=0, chain=(), sourced_mod=None):
    registry = registry if registry is not None else R.INSTRUMENTS
    if sourced_mod is None:         # the evidence gate, when Simulators is reachable
        m = _module("Simulators", "tools/sourced.py")
        sourced_mod = None if isinstance(m, Exception) else m
    rec = {"event_id": event.get("event_id"), "event_type": event.get("type"),
           "depth": depth, "chain": list(chain), "records": [], "envelopes": [],
           "applicable_unexecuted": [], "followups": []}
    payload = event.get("payload", {}) or {}
    rec["routing_failures"], rec["followup_failures"] = [], []
    # register C-16: nothing here compares the activations with an outside reference
    rec["routing_completeness"] = {"state": "NOT_ASSESSED", "event_type_in_registry":
                                   _type_known(event.get("type"), registry)}
    seen = set()
    for inst in registry:
        try:
            if inst["id"] in seen:                  # REC-14: refused, never run twice
                raise ValueError("duplicate registry id %r; only the first entry is used"
                                 % inst["id"])
            seen.add(inst["id"])
            ok, rationale = applicability(event, inst)
            vstate = (L.version_state(inst["repo"], inst["path"], inst["pin"])
                      if ok and inst["pin"] else {"state": "LOCAL_UNPINNED"})
        except Exception as exc:                    # review P1-12: isolate
            err = "%s: %s" % (type(exc).__name__, exc)
            rec["records"].append({"instrument_id": inst["id"], "ri": inst["ri"],
                                   "status": ROUTING_FAILED, "error": err})
            rec["routing_failures"].append({"instrument_id": inst["id"], "error": err})
            continue
        entry = {"instrument_id": inst["id"], "ri": inst["ri"],
                 "rationale": rationale}
        if not ok:
            entry["status"] = NOT_APPLICABLE
            rec["records"].append(entry)
            continue
        entry["version"] = vstate
        link = (inst["id"], event.get("type"))
        reason = None
        if link in chain:
            reason = RECURSION_BLOCKED
        elif depth > MAX_DEPTH:
            reason = DEPTH_LIMIT
        elif inst.get("adapter") is None:
            reason = NO_ADAPTER
        else:
            missing = [f for f in inst["requires"] if f not in payload]
            if missing:
                reason = INSUFFICIENT_INPUT
                entry["missing"] = missing
        mod = None
        local = (inst["repo"] == "method-layer"
                 and inst["path"].startswith("experimental/instrument-dispatch/"))
        if reason is None and not local:
            mod = _module(inst["repo"], inst["path"])
            if mod is None or isinstance(mod, Exception):
                reason = DEPENDENCY_NOT_PRESENT
                entry["dependency_error"] = None if mod is None else repr(mod)
        if reason is not None:
            entry["status"] = "NOT_EXECUTED:" + reason
            rec["records"].append(entry)
            rec["applicable_unexecuted"].append({"instrument_id": inst["id"],
                                                 "reason": reason})
            continue
        version = "%s@%s" % (inst["path"], (vstate.get("observed") or "local")[:12])
        # register C-09: drift is recorded in the envelope; whether it should refuse is open
        unresolved = (["%s: %s differs from its pin" % (vstate["state"], inst["path"])]
                      if vstate["state"] == L.VERSION_DRIFT else [])
        native, followups = None, []
        try:
            extra = {}
            if inst.get("also_loads"):
                m2 = _module(*inst["also_loads"])
                extra["clock_mod"] = None if isinstance(m2, Exception) else m2
            out = inst["adapter"](copy.deepcopy(payload), mod, **extra)
            native, st, msg, outcome, bounds = out[:5]
            fields = out[5] if len(out) > 5 else {}
            unresolved += fields.get("unresolved", ())
            if st == E.ESTABLISHED_ABSENT and not inst.get("absence_observable", False):
                unresolved.append("%s: adapter returned ESTABLISHED_ABSENT; instrument "
                                  "declares absence not observable (%s); recorded EXCLUDED"
                                  % (OBSERVABILITY_GUARD, inst.get("observability_reason")))
                st = E.EXCLUDED
            env = E.wrap(inst["id"], version, event.get("event_id"), rationale,
                         ["payload." + f for f in inst["requires"]],
                         E.finding(st, msg, inst.get("about")), assessment_outcome=outcome,
                         evidence=fields.get("evidence", ()),
                         native_vocabulary=inst["vocabulary"],
                         operating_boundaries={"limits": bounds},
                         evidence_basis=fields.get("evidence_basis", E.NOT_DECLARED),
                         measurement_validity=fields.get("measurement_validity"),
                         revalidation=fields.get("revalidation", ()),
                         unresolved=unresolved,
                         native_output=native, sourced_mod=sourced_mod)
            entry["status"] = E.EXEC_OK
            followups = (native.get("followup_events") or []) if isinstance(native, dict) else []
        except Exception as exc:
            why = ["%s: %s" % (type(exc).__name__, exc)]
            try:                                    # REC-07: keep what the adapter returned
                E.sha(native)
            except Exception as bad:
                why.append("native output not kept, it cannot be hashed: %s" % bad)
                native = None
            env = E.wrap(inst["id"], version, event.get("event_id"), rationale,
                         ["payload." + f for f in inst["requires"]], None,
                         execution=E.EXEC_FAILED, native_vocabulary=inst["vocabulary"],
                         unresolved=unresolved + why, native_output=native)
            entry["status"] = E.EXEC_FAILED
        rec["records"].append(entry)
        rec["envelopes"].append(env)
        # REC-06: the parent's record is closed here; a follow-up fault cannot reach it
        for fu in (followups if isinstance(followups, (list, tuple)) else [followups]):
            try:
                rec["followups"].append(dispatch(
                    {"event_id": "%s/%s" % (event.get("event_id"), fu["type"]),
                     "type": fu["type"], "payload": fu},
                    registry, depth + 1, tuple(chain) + (link,), sourced_mod))
            except Exception as exc:
                rec["followup_failures"].append({"instrument_id": inst["id"],
                                                 "error": "%s: %s" % (type(exc).__name__, exc)})
    return rec


def activated(rec):
    """Instruments that RAN, across the whole follow-up tree."""
    out = {e["instrument_id"] for e in rec["records"]
           if e["status"] in (E.EXEC_OK, E.EXEC_FAILED)}
    for f in rec["followups"]:
        out |= activated(f)
    return out


def applicable(rec):
    """Instruments whose clauses held, run or not, across the tree."""
    out = {e["instrument_id"] for e in rec["records"]
           if e["status"] not in (NOT_APPLICABLE, ROUTING_FAILED)}
    for f in rec["followups"]:
        out |= applicable(f)
    return out


def evaluate(rec, expected):
    """Score routing against a labelled expectation. Routing success only:
    whether the instrument then DETECTED anything is a separate question, and
    so is whether it ran: routed instruments that did not are named in
    `not_executed`, beside the score (register C-10)."""
    got = applicable(rec)
    exp = set(expected)
    return {"correct": sorted(got & exp), "missed": sorted(exp - got),
            "unnecessary": sorted(got - exp),
            "not_executed": sorted(got - activated(rec))}


# ------------------------------------------------------- procedure + index

def _clause_words(c):
    if c["op"] == "exists":
        return "`%s` is present" % c["field"]
    if c["op"] == "distinct>=":
        return "`%s` has >= %s distinct `%s`" % (c["field"], c["value"], c["key"])
    return "`%s` %s %s" % (c["field"], c["op"], json.dumps(c["value"]))


def render_procedure(registry=None):
    registry = registry if registry is not None else R.INSTRUMENTS
    L_ = ["# DISPATCH PROCEDURE (generated by dispatcher.py --procedure; do not edit)",
          "",
          "For a model or person WITHOUT code execution. Discoverability is not",
          "activation: nothing here runs on its own. For each research event,",
          "check every instrument below. If ALL its conditions hold it is",
          "APPLICABLE. Then either run it as named, or report it as",
          "APPLICABLE_UNEXECUTED with the reason. Never fill a missing input",
          "with a default; report INSUFFICIENT_INPUT and name the field.",
          "Never change a research conclusion from a finding; report the",
          "finding beside the conclusion, with the instrument's own verdict",
          "word, its finding state, and its stated limits.",
          "",
          "Finding states (never merge): " + ", ".join(E.FINDING_STATES) + ".",
          ""]
    for i in registry:
        L_ += ["## %s  (%s)" % (i["id"], i["ri"]), "",
               "- implementation: %s/%s, `%s`" % (i["repo"], i["path"], i["function"]),
               "- pin: %s" % ((i["pin"] or "local, unpinned")),
               "- applicable when: " + "; AND ".join(_clause_words(c) for c in i["when"]),
               "- requires payload fields: " + ", ".join("`%s`" % f for f in i["requires"]),
               "- verdict vocabulary: %s (carried verbatim, not mapped to a shared scale)"
               % i["vocabulary"],
               "- finding-state mapping (adapter judgement): %s" % i.get("state_map", "NOT_DECLARED"),
               "- the state is about: %s" % i.get("about", "NOT_DECLARED"),
               "- absence observable: %s -- %s" % (i.get("absence_observable"),
                                                   i.get("observability_reason")),
               "- finder entry: %s" % (i["finder_entry"] or "NOT_IN_FINDER"), ""]
    return "\n".join(L_) + "\n"


def build_index(registry=None):
    registry = registry if registry is not None else R.INSTRUMENTS
    root = L.simulators_root()
    finder = None
    if root:
        p = os.path.join(root, "TOOL_FINDER", "finder.json")
        finder = {e["name"] for e in json.load(open(p, encoding="utf-8"))["entries"]}
    return {
        "note": "Activation metadata over the canonical finder index "
                "(Simulators/TOOL_FINDER/finder.json, pinned below). Discoverability "
                "is not activation. Generated by dispatcher.py --index.",
        "finder": {"repo": "Simulators", "path": "TOOL_FINDER/finder.json",
                   "sha256_at_build": "c85e55f9e0c636d1518c56c6a4041760c077d205e513417a13a4b90c6e999276",
                   "commit": R.SIM_COMMIT},
        "instruments": [{
            "id": i["id"], "ri": i["ri"], "repo": i["repo"], "path": i["path"],
            "function": i["function"], "pin": i["pin"],
            "finder_entry": i["finder_entry"],
            "finder_entry_found": (None if finder is None or i["finder_entry"] is None
                                   else i["finder_entry"] in finder),
            "when": i["when"], "requires": i["requires"],
            "invoke": "python3 experimental/instrument-dispatch/dispatcher.py EVENT.json",
        } for i in registry],
    }


def main(argv):
    if argv and argv[0] == "--selftest":
        print("dispatcher.py is a library; checks are in selftest.py:\n"
              "    python3 %s" % os.path.join(HERE, "selftest.py"))
        return 2
    if argv and argv[0] == "--procedure":
        sys.stdout.write(render_procedure())
        return 0
    if argv and argv[0] == "--index":
        print(json.dumps(build_index(), indent=1))
        return 0
    if not argv:
        print(__doc__)
        return 2
    ev = json.load(open(argv[0], encoding="utf-8"))
    print(json.dumps(dispatch(ev), indent=1, default=repr))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
