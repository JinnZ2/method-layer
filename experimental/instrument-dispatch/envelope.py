"""
envelope -- Work Package B: a shared output envelope that WRAPS native output.

Status: v0, co-authored (Claude Opus 5.5 with Kavik), 2026-11-30. CC0. Stdlib only.

Inspected before defining fields (work order 4):
  Simulators/tools/sourced.py   value + source_text + locator, exactly one of
                                span / derivation, one gate returning UNRATED.
                                Evidence provenance here IS that shape: each
                                evidence item is checked by sourced.gate when
                                Simulators is reachable, and reads NOT_CHECKED
                                when it is not. Nothing of sourced.py is copied.
  premise-traceability/register_map.py   Grade (MEASURED_PRESENT / _ABSENT /
                                _DISCARDED / UNMEASURED / UNDERPOWERED /
                                IMPOSED) and Blank (NODATA / NOTFOUND). The
                                envelope's evidence_basis takes a Grade value
                                when the adapter knows one, and NOT_DECLARED
                                otherwise (review P1-15: it used to default to
                                UNMEASURED, a false claim on measured layers).
  claim-record/record.py        clock sub-fields and the UNMEASURED-with-why
                                rule; revalidation_requirements reuses it.

Absence is five states and they are never merged (work order 4):
  UNKNOWN                 nobody has looked
  UNMEASURED              the quantity exists and was not measured
  EXCLUDED                the instrument's constitution keeps it out
  BELOW_DETECTION_FLOOR   looked, with a floor, and the reading is under it
  ESTABLISHED_ABSENT      looked, with an instrument able to see it, and it is not there
plus PRESENT for a finding. A state outside this vocabulary is refused.

No common outcome scale (work order 4, "do not force artificial equivalence"):
assessment_outcome is the instrument's own verdict string, carried verbatim,
and native_vocabulary names the vocabulary it comes from. Nothing maps one
instrument's verdict onto another's.

The native output is carried whole, with the sha256 of its canonical JSON, so
a reader can confirm the envelope did not alter it (native_intact()).
"""
import hashlib
import json

UNKNOWN = "UNKNOWN"
UNMEASURED = "UNMEASURED"
EXCLUDED = "EXCLUDED"
BELOW_DETECTION_FLOOR = "BELOW_DETECTION_FLOOR"
ESTABLISHED_ABSENT = "ESTABLISHED_ABSENT"
PRESENT = "PRESENT"
NOT_DECLARED = "NOT_DECLARED"   # envelope field the adapter cannot fill (review P1-15)
FINDING_STATES = (UNKNOWN, UNMEASURED, EXCLUDED, BELOW_DETECTION_FLOOR,
                  ESTABLISHED_ABSENT, PRESENT)

EXEC_OK = "EXECUTED"
EXEC_FAILED = "EXECUTION_FAILED"
EXEC_NOT_RUN = "NOT_EXECUTED"
EXEC_STATES = (EXEC_OK, EXEC_FAILED, EXEC_NOT_RUN)

REQUIRED = ("instrument_id", "instrument_version", "activation_event",
            "activation_rationale", "input_refs", "finding",
            "evidence_provenance", "evidence_basis", "measurement_validity",
            "assessment_outcome", "native_vocabulary", "operating_boundaries",
            "unresolved_conditions", "revalidation_requirements",
            "execution", "native_output", "native_sha256")


class EnvelopeError(ValueError):
    pass


def canonical(obj):
    return json.dumps(obj, sort_keys=True, separators=(",", ":"), default=repr)


def sha(obj):
    return hashlib.sha256(canonical(obj).encode("utf-8")).hexdigest()


def finding(state, statement, about=None):
    """`about` names the discrepancy the state is a statement about (register
    C-04): ESTABLISHED_ABSENT says THAT is absent, not the quantity in the claim."""
    if state not in FINDING_STATES:
        raise EnvelopeError("finding state %r not in %s" % (state, FINDING_STATES))
    return {"state": state, "statement": statement, "about": about or NOT_DECLARED}


def check_provenance(items, sourced_mod=None):
    """Each evidence item is a sourced.Sourced. Returns per-item state:
    PASS / UNRATED:<reason> / NOT_CHECKED (sourced.py not reachable)."""
    out = []
    for it in items or []:
        if sourced_mod is None:
            out.append("NOT_CHECKED")
            continue
        g = sourced_mod.gate(it)
        out.append("PASS" if g is it else "UNRATED:%s" % getattr(g, "reason", "?"))
    return out


def wrap(instrument_id, instrument_version, activation_event, rationale,
         input_refs, finding_, evidence=(), evidence_basis=NOT_DECLARED,
         measurement_validity=None, assessment_outcome=None,
         native_vocabulary=None, operating_boundaries=None,
         unresolved=(), revalidation=(), execution=EXEC_OK,
         native_output=None, sourced_mod=None):
    env = {
        "instrument_id": instrument_id,
        "instrument_version": instrument_version,
        "activation_event": activation_event,
        "activation_rationale": rationale,
        "input_refs": list(input_refs),
        "finding": finding_,
        "evidence_provenance": {
            "items": [repr(e) for e in evidence],
            "gate": check_provenance(evidence, sourced_mod),
            "state": "SUPPLIED" if evidence else NOT_DECLARED,
        },
        "evidence_basis": evidence_basis,
        "measurement_validity": measurement_validity or {"state": NOT_DECLARED},
        "assessment_outcome": assessment_outcome,
        "native_vocabulary": native_vocabulary,
        "operating_boundaries": operating_boundaries or {"state": NOT_DECLARED},
        "unresolved_conditions": list(unresolved),
        "revalidation_requirements": list(revalidation),
        "execution": execution,
        "native_output": native_output,
        "native_sha256": sha(native_output),
    }
    validate(env)
    return env


def validate(env):
    missing = [k for k in REQUIRED if k not in env]
    if missing:
        raise EnvelopeError("envelope missing %s" % missing)
    if env["execution"] not in EXEC_STATES:
        raise EnvelopeError("execution %r not in %s" % (env["execution"], EXEC_STATES))
    f = env["finding"]
    if f is not None and f.get("state") not in FINDING_STATES:
        raise EnvelopeError("finding state %r not in vocabulary" % f.get("state"))
    if env["execution"] == EXEC_OK and f is None:
        raise EnvelopeError("an executed instrument carries a finding")
    if env["execution"] != EXEC_OK and f is not None:      # REC-18, register C-03
        raise EnvelopeError("an instrument that did not execute carries no finding")
    if env["execution"] != EXEC_OK and env["assessment_outcome"] is not None:
        raise EnvelopeError("an instrument that did not execute has no outcome; "
                            "a routing failure must not manufacture one")
    return env


def native_intact(env):
    return sha(env["native_output"]) == env["native_sha256"]
