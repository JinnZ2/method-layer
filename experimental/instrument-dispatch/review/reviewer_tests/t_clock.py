from common import *
CR = load_sim("claim-record/record.py", "rev_cr2")
clk = {"time_constant": {"state": "UNMEASURED", "why": "syn"},
       "rate_ceiling": {"state": "UNMEASURED", "why": "syn"},
       "coupling": {"state": "UNMEASURED", "why": "syn"},
       "measured_on": "2020-01-01", "measured_on_frame": "iso_date"}
def t():
    raw = CR.derive_clock({"clock": clk})
    rec = D.dispatch({"event_id": "c", "type": "ANY", "payload": {"clock": clk, "as_of": "2026-01-01"}})
    env = [e for e in rec["envelopes"] if e["instrument_id"] == "ri05.claim_clock"][0]
    return {"raw_state": str(raw["state"]), "n_raw_findings": len(raw.get("findings", [])),
            "raw_finding_type": type(raw["findings"][0]).__name__ if raw.get("findings") else None,
            "native_equals_raw": env["native_output"] == raw, "finding_state": env["finding"]["state"]}
arm("X2", "ri05.claim_clock with findings: native vs raw", t, None)
