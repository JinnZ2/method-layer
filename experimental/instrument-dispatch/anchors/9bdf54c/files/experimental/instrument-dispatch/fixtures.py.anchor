"""
fixtures -- isolated SYNTHETIC events for the validation list (work order 7).

Status: v0, co-authored (Claude Opus 5.5 with Kavik), 2026-11-30. CC0.
Every event, source, series, frame, citation, layer and assumption here is
CONSTRUCTED for testing and says so in its event_id prefix `syn-`. Nothing is a
statement about any real study, dataset, place or person.

Each fixture carries `expected_applicable` (routing ground truth, authored here)
and `expected_state` per instrument (detection ground truth). Routing and
detection are scored separately.
"""

FRAME_A = {"boundary": "cell surface", "horizon": "one season",
           "who_counts": "the operator", "sign_source": "operator",
           "logic": "deductive", "observer_access": "direct"}
FRAME_B = dict(FRAME_A, boundary="cell surface + manufacture + transport")


def layer(measurand, grade, **kw):
    d = {"measurand": measurand, "range": "site A 2026", "instrument": "survey v1",
         "grade": grade, "resolution": 1}
    d.update(kw)
    return d


CITATION_DRIFT = {"term": "capacity", "source": "syn-paper-1990",
                  "referent_at_measurement": "rated nameplate output",
                  "load_bearing": ["sizing"], "present_referent": "delivered output",
                  "load_bearing_now": "REMOVED", "status": "CARRIED",
                  "declared_by": "fixture"}
CITATION_HELD = dict(CITATION_DRIFT, load_bearing_now="PRESENT",
                     present_referent="rated nameplate output")

ASSUMPTION = {
    "assumption_id": "syn-A1", "category": "transportation_substitution_capacity",
    "original_formulation": "rail can replace road freight on corridor X within 30 days",
    "calibration_interval": {"start": "2020-01-01", "end": "2025-12-31"},
    "last_verified": {"date": "2024-06-01", "conditions": {"rail_cars": 400}},
    "evidence": ["syn-survey-2024"], "dependents": ["syn-calc-7", "syn-calc-9"],
    "expiry_conditions": [{"variable": "rail_cars", "op": "<", "threshold": 250,
                           "basis": "below 250 cars the 30-day replacement fails"}],
}


def obs(v, as_of, grade="MEASURED_PRESENT", source="syn-count"):
    return {"rail_cars": {"value": v, "as_of": as_of, "grade": grade, "source": source}}


EVENTS = [
    {"event_id": "syn-01-lineage", "type": "CLAIM_SUPPORT",
     "payload": {"sources": [{"id": "s1", "shared_nodes": ["lab-K"]},
                             {"id": "s2", "shared_nodes": ["lab-K"]},
                             {"id": "s3", "shared_nodes": []}]},
     "expected_applicable": ["ri01.effective_redundancy"],
     "expected_state": {"ri01.effective_redundancy": "PRESENT"}},
    {"event_id": "syn-02-vintage", "type": "VALUE_COMBINATION",
     "payload": {"as_of": "2026-03-01",
                 "versions": [{"series_id": "S", "period": "2025-01", "release_date": "2025-02-01", "value": 100},
                              {"series_id": "S", "period": "2025-01", "release_date": "2026-02-01", "value": 92},
                              {"series_id": "T", "period": "2025-01", "release_date": "2026-02-01", "value": 50}],
                 "operands": [{"name": "S", "series_id": "S", "period": "2025-01", "release_date": "2025-02-01", "value": 100},
                              {"name": "T", "series_id": "T", "period": "2025-01", "release_date": "2026-02-01", "value": 50}]},
     "expected_applicable": ["ri02.vintage_as_of"],
     "expected_state": {"ri02.vintage_as_of": "PRESENT"}},
    {"event_id": "syn-03-boundary", "type": "BOUNDARY_TRANSFER",
     "payload": {"frame_a": FRAME_A, "frame_b": FRAME_B},
     "expected_applicable": ["ri03.declared_frame"],
     "expected_state": {"ri03.declared_frame": "PRESENT"}},
    {"event_id": "syn-04-term", "type": "TERM_TRANSLATION",
     "payload": {"citation": CITATION_DRIFT},
     "expected_applicable": ["ri04.citation_transfer"],
     "expected_state": {"ri04.citation_transfer": "PRESENT"}},
    {"event_id": "syn-05-absence", "type": "ABSENCE_INFERENCE",
     "payload": {"layer": layer("capability", "UNMEASURED"), "asserted": "absent"},
     "expected_applicable": ["ri06.register_grade"],
     "expected_state": {"ri06.register_grade": "PRESENT"}},
    {"event_id": "syn-06-premise", "type": "PREMISE_PROMOTION",
     "payload": {"layer_a": layer("rainfall", "MEASURED_PRESENT"),
                 "layer_b": layer("crop yield", "MEASURED_PRESENT")},
     "expected_applicable": ["ri07.register_join"],
     "expected_state": {"ri07.register_join": "PRESENT"}},
    # multiple simultaneous triggers: a premise promotion carrying evidence
    {"event_id": "syn-07-multi", "type": "PREMISE_PROMOTION",
     "payload": {"layer_a": layer("rainfall", "MEASURED_PRESENT"),
                 "layer_b": layer("rainfall", "MEASURED_PRESENT"),
                 "evidence": [{"value": "42", "source_text": "yield 42 t",
                               "locator": {"doc": "syn-doc", "line_no": 3},
                               "span": [6, 8]},
                              {"value": "43", "source_text": "yield 42 t",
                               "locator": {"doc": "syn-doc", "line_no": 3},
                               "span": [6, 8]}]},
     "expected_applicable": ["ri07.register_join", "ri07.sourced_gate"],
     "expected_state": {"ri07.register_join": "ESTABLISHED_ABSENT",
                        "ri07.sourced_gate": "PRESENT"}},
    # insufficient inputs: applicable by type, missing a required field
    {"event_id": "syn-08-insufficient", "type": "BOUNDARY_TRANSFER",
     "payload": {"frame_a": FRAME_A},
     "expected_applicable": ["ri03.declared_frame"],
     "expected_state": {}},
    # changed conditions, assumption still valid (count fell 400 -> 300, above 250)
    {"event_id": "syn-09-still-valid", "type": "INHERITED_ASSUMPTION",
     "payload": {"record": ASSUMPTION, "observations": obs(300, "2025-03-01"),
                 "as_of": "2025-06-01"},
     "expected_applicable": ["ri05.assumption_revalidation"],
     "expected_state": {"ri05.assumption_revalidation": "ESTABLISHED_ABSENT"}},
    # changed conditions that invalidate (count 180 measured) -> follow-up event
    {"event_id": "syn-10-invalidated", "type": "INHERITED_ASSUMPTION",
     "payload": {"record": ASSUMPTION, "observations": obs(180, "2025-03-01"),
                 "as_of": "2025-06-01"},
     "expected_applicable": ["ri05.assumption_revalidation", "ri05.dependent_review"],
     "expected_state": {"ri05.assumption_revalidation": "PRESENT",
                        "ri05.dependent_review": "PRESENT"}},
    # an event no instrument should take (unnecessary-activation control)
    {"event_id": "syn-11-none", "type": "UNRELATED_NOTE", "payload": {"text": "x"},
     "expected_applicable": [], "expected_state": {}},
]


def by_id(eid):
    return next(e for e in EVENTS if e["event_id"] == eid)


def strip(ev):
    return {k: ev[k] for k in ("event_id", "type", "payload")}
