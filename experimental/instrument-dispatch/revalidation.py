"""
revalidation -- Work Package C: condition-dependent assumption revalidation.

Status: v0, co-authored (Claude Opus 5.5 with Kavik), 2026-11-30. CC0. Stdlib only.

EXTENDS, does not replace:
  claim-record/record.py derive_clock   the TIME axis. When an assumption record
      carries a claim-record `clock`, it is passed to derive_clock unchanged and
      its next_check is read; claim-record's own refusals (UNDERIVABLE,
      UNBOUNDED) come through as they are.
  premise-traceability/register_map.Grade   the EVIDENCE axis. Every observation
      carries a register_map grade; only MEASURED_PRESENT / MEASURED_ABSENT /
      MEASURED_DISCARDED count as evidence. UNMEASURED, UNDERPOWERED and
      IMPOSED do not decide a condition.

What it adds is the axis neither carries: condition-triggered expiry. An
assumption is retired by the world changing, not by the calendar.

Record (all fields required; work order 5):
  assumption_id, category (one of CATEGORIES), original_formulation (verbatim),
  calibration_interval {start, end} (ISO dates), last_verified {date, conditions},
  evidence [refs], dependents [calculation ids], expiry_conditions
  [{variable, op, threshold, basis}], optional clock (claim-record shape).

Procurement is three axes, never one (work order 5): a record in category
"economic_purchasing_authority", "physical_industrial_capacity" or
"functional_completion" stands alone. A record declaring a merged
"procurement" category is refused, and `procurement_axes()` reads the three
side by side with no combined verdict.

Verdicts (never merged):
  APPLICABLE                   every expiry condition observed with measured
                               evidence since last verification, all within bounds
  REQUIRES_REVALIDATION        a condition crossed on unmeasured evidence, or the
                               calibration interval has ended with no fresh
                               measured observation, or the claim-record clock
                               has passed its next check
  INVALIDATED_BY_EVIDENCE      a condition crossed on MEASURED evidence
  UNRESOLVED                   a condition is unobserved, or no expiry condition
                               is declared at all

Two rules from the order, enforced and tested:
  age alone never yields INVALIDATED_BY_EVIDENCE;
  acceptance alone never yields APPLICABLE (no conditions declared -> UNRESOLVED).
"""
import datetime
import operator

CATEGORIES = (
    "environmental_conditions",
    "physical_industrial_capacity",
    "transportation_substitution_capacity",
    "economic_purchasing_authority",
    "geopolitical_relationships",
    "legal_institutional_access",
    "material_availability_compatibility",
    "functional_completion",
)
PROCUREMENT_AXES = ("economic_purchasing_authority",
                    "physical_industrial_capacity",
                    "functional_completion")
MERGED_REFUSED = ("procurement", "procurement_feasibility", "supply")

APPLICABLE = "APPLICABLE"
REQUIRES_REVALIDATION = "REQUIRES_REVALIDATION"
INVALIDATED = "INVALIDATED_BY_EVIDENCE"
UNRESOLVED = "UNRESOLVED"
VERDICTS = (APPLICABLE, REQUIRES_REVALIDATION, INVALIDATED, UNRESOLVED)

MEASURED_GRADES = ("MEASURED_PRESENT", "MEASURED_ABSENT", "MEASURED_DISCARDED")
OPS = {"<": operator.lt, "<=": operator.le, ">": operator.gt, ">=": operator.ge,
       "==": operator.eq, "!=": operator.ne}
REQUIRED = ("assumption_id", "category", "original_formulation",
            "calibration_interval", "last_verified", "evidence",
            "dependents", "expiry_conditions")


class RecordError(ValueError):
    pass


def _date(s):
    return datetime.date.fromisoformat(s)


def validate(rec):
    missing = [k for k in REQUIRED if k not in rec]
    if missing:
        raise RecordError("assumption record missing %s" % missing)
    if rec["category"] in MERGED_REFUSED:
        raise RecordError("procurement is three axes (%s); a merged category "
                          "is refused" % ", ".join(PROCUREMENT_AXES))
    if rec["category"] not in CATEGORIES:
        raise RecordError("category %r not in %s" % (rec["category"], CATEGORIES))
    if not str(rec["original_formulation"]).strip():
        raise RecordError("original_formulation is carried verbatim and is required")
    for c in rec["expiry_conditions"]:
        for k in ("variable", "op", "threshold", "basis"):
            if k not in c:
                raise RecordError("expiry condition missing %r" % k)
        if c["op"] not in OPS:
            raise RecordError("op %r not in %s" % (c["op"], sorted(OPS)))
    return rec


def _crossed(cond, value):
    """The condition states when the assumption EXPIRES: crossed == expired."""
    return OPS[cond["op"]](value, cond["threshold"])


def revalidate(rec, observations, as_of, clock_fn=None):
    """observations: {variable: {value, as_of, grade, source}}.
    clock_fn: claim-record derive_clock, or None when unreachable."""
    validate(rec)
    as_of_d = _date(as_of)
    lv = _date(rec["last_verified"]["date"])
    cal_end = _date(rec["calibration_interval"]["end"])
    # Past the calibration interval, an observation counts as fresh only if
    # it was taken after the interval ended; before that, after last verification.
    fresh_after = cal_end if as_of_d > cal_end else lv
    per = []
    if not rec["expiry_conditions"]:
        return _result(rec, UNRESOLVED, per, ["no expiry condition declared; "
                       "the record cannot be retained on acceptance alone"],
                       clock=None)
    for c in rec["expiry_conditions"]:
        ob = observations.get(c["variable"])
        if ob is None:
            per.append({"variable": c["variable"], "state": UNRESOLVED,
                        "why": "unobserved"})
            continue
        measured = ob.get("grade") in MEASURED_GRADES and ob.get("source")
        ob_d = _date(ob["as_of"])
        fresh = ob_d >= fresh_after
        crossed = _crossed(c, ob["value"])
        if ob_d > as_of_d:                 # review P1-18b: future-dated, refused
            st, why = UNRESOLVED, ("observation dated %s is after as_of %s; refused"
                                   % (ob["as_of"], as_of))
        elif crossed and measured and not fresh:   # review P1-18a
            st, why = REQUIRES_REVALIDATION, ("crossed on measured evidence dated %s, "
                                              "which predates %s" % (ob["as_of"], fresh_after))
        elif crossed and measured:
            st, why = INVALIDATED, "crossed on measured, fresh evidence"
        elif crossed:
            st, why = REQUIRES_REVALIDATION, ("crossed on %s evidence"
                                              % (ob.get("grade") or "ungraded"))
        elif not measured:
            st, why = UNRESOLVED, "within bounds but not measured (%s)" % ob.get("grade")
        elif not fresh:
            st, why = REQUIRES_REVALIDATION, ("observation dated %s predates %s"
                                              % (ob["as_of"], fresh_after))
        else:
            st, why = APPLICABLE, "within bounds, measured, fresh"
        per.append({"variable": c["variable"], "state": st, "why": why,
                    "observed": ob["value"], "threshold": c["threshold"],
                    "op": c["op"], "basis": c["basis"]})
    states = [p["state"] for p in per]
    notes = []
    clock = None
    if clock_fn is not None and isinstance(rec.get("clock"), dict):
        clock = clock_fn({"clock": rec["clock"]})
        nc = clock.get("next_check")
        if isinstance(nc, str):
            try:
                if _date(nc[:10]) < as_of_d:
                    states.append(REQUIRES_REVALIDATION)
                    notes.append("claim-record clock passed next_check %s" % nc)
            except ValueError:
                notes.append("claim-record next_check %r not an ISO date" % nc)
    if INVALIDATED in states:
        verdict = INVALIDATED
    elif REQUIRES_REVALIDATION in states:
        verdict = REQUIRES_REVALIDATION
    elif UNRESOLVED in states:
        verdict = UNRESOLVED
    else:
        verdict = APPLICABLE
    if as_of_d > cal_end:
        notes.append("as_of %s is past calibration end %s; age alone does "
                     "not invalidate" % (as_of, rec["calibration_interval"]["end"]))
    return _result(rec, verdict, per, notes, clock)


def _result(rec, verdict, per, notes, clock):
    out = {"assumption_id": rec["assumption_id"], "category": rec["category"],
           "original_formulation": rec["original_formulation"],
           "verdict": verdict, "conditions": per, "notes": notes,
           "clock": clock,
           "dependents_to_review": list(rec["dependents"]) if verdict != APPLICABLE else [],
           "followup_events": []}
    if verdict == INVALIDATED:
        out["followup_events"].append({"type": "ASSUMPTION_INVALIDATED",
                                       "assumption_id": rec["assumption_id"],
                                       "dependents": list(rec["dependents"])})
    return out


def procurement_axes(records, observations, as_of):
    """The three procurement axes read side by side. No combined verdict
    exists in the return, by construction."""
    by = {r["category"]: r for r in records if r["category"] in PROCUREMENT_AXES}
    return {ax: (revalidate(by[ax], observations, as_of)["verdict"]
                 if ax in by else "NOT_DECLARED") for ax in PROCUREMENT_AXES}
