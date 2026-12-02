#!/usr/bin/env python3
"""
anchors -- independent derivations and known-answer fixtures for the six candidate anchors in
the PR50 resilience work order (section 6). Register ids CA-01..CA-06 = work-order ANCHOR-01..06
(renamed only to avoid a collision with the earlier Perplexity check document "ANCHOR-01").

Status: PROPOSED, experimental, Perplexity RESILIENCE-01, 2026-12-01. CC0. Stdlib only.
No import from instrument-dispatch: the current implementation is not the authority here.

Method: finite model checking. Each anchor gets its own small vocabulary (variables with finite
domains) and declared axioms. A rule "premise => conclusion" is
  SOUND    if every admissible world that satisfies the premise satisfies the conclusion
  UNSOUND  otherwise; the first countermodel world is printed
An anchor of the form "X does not establish Y" is DERIVED in its vocabulary when the rule
X => Y is UNSOUND (a countermodel exists) and every must-accept control holds.
Each anchor also carries an invalidation probe: a changed axiom set under which the anchor's
rule becomes SOUND, which shows the condition the anchor depends on.

    python3 anchors.py          exit 0 if every expected outcome is observed, else 1
"""
import itertools
import sys

def worlds(domains, axioms):
    ks = sorted(domains)
    for vals in itertools.product(*(domains[k] for k in ks)):
        w = dict(zip(ks, vals))
        if all(ax(w) for _, ax in axioms):
            yield w

def rule(domains, axioms, premise, conclusion):
    for w in worlds(domains, axioms):
        if premise(w) and not conclusion(w):
            return "UNSOUND", w
    return "SOUND", None

def consistent(domains, axioms, f):
    return any(f(w) for w in worlds(domains, axioms))

B = (False, True)
imp = lambda a, b: (not a) or b

ANCHORS = []
def anchor(cid, wo, relationship, domains, axioms, fixtures, controls, invalidation):
    ANCHORS.append(dict(id=cid, wo=wo, relationship=relationship, domains=domains, axioms=axioms,
                        fixtures=fixtures, controls=controls, invalidation=invalidation))

# CA-01 measurement correspondence
anchor("CA-01", "ANCHOR-01",
       "absence is not established by a measurement that was not performed, unless separately established evidence supports it",
       dict(performed=B, sensitive=B, negative=B, present=B, sep_absence=B),
       [("no result without a run", lambda w: imp(not w["performed"], not w["negative"])),
        ("a sensitive run does not miss a present target", lambda w: imp(w["performed"] and w["sensitive"] and w["present"], not w["negative"])),
        ("established absence evidence is truthful (inherits CA-06)", lambda w: imp(w["sep_absence"], not w["present"]))],
       [("not performed => absent", lambda w: not w["performed"], lambda w: not w["present"], "UNSOUND"),
        ("performed and negative, sensitivity unknown => absent", lambda w: w["performed"] and w["negative"], lambda w: not w["present"], "UNSOUND"),
        ("performed, sensitive, negative => absent", lambda w: w["performed"] and w["sensitive"] and w["negative"], lambda w: not w["present"], "SOUND"),
        ("separately established absence => absent", lambda w: w["sep_absence"], lambda w: not w["present"], "SOUND")],
       [("absence remains possible when not performed (the anchor does not assert presence)", lambda w: (not w["performed"]) and not w["present"])],
       ("if 'not performed' were declared to imply absence (closed-world axiom)",
        [("closed world", lambda w: imp(not w["performed"], not w["present"]))],
        lambda w: not w["performed"], lambda w: not w["present"]))

# CA-02 identity correspondence
anchor("CA-02", "ANCHOR-02", "equality of labels does not establish equality of origin",
       dict(same_label=B, same_origin=B, established_shared=B),
       [("established shared origin is truthful", lambda w: imp(w["established_shared"], w["same_origin"]))],
       [("same label => same origin", lambda w: w["same_label"], lambda w: w["same_origin"], "UNSOUND"),
        ("different labels => different origin", lambda w: not w["same_label"], lambda w: not w["same_origin"], "UNSOUND"),
        ("established shared origin => same origin", lambda w: w["established_shared"], lambda w: w["same_origin"], "SOUND")],
       [("same label with same origin is admissible", lambda w: w["same_label"] and w["same_origin"])],
       ("if labels were injective over origins (a registry that forbids reuse)",
        [("injective labels", lambda w: w["same_label"] == w["same_origin"])],
        lambda w: w["same_label"], lambda w: w["same_origin"]))

# CA-03 temporal consistency; ticks 0..3, offset models clock disagreement
T = (0, 1, 2, 3)
anchor("CA-03", "ANCHOR-03",
       "a verification cannot have occurred after the assessment time at which it is claimed to have already occurred",
       dict(v=T, a=T, offset=(0,)),
       [("causal order on one timebase: a verification claimed done at assessment a has v+offset <= a", lambda w: w["v"] + w["offset"] <= w["a"])],
       [("record verified v=2, assessed a=1, claimed already verified", lambda w: (w["v"], w["a"]) == (2, 1), None, "EXCLUDED"),
        ("record v=1, a=1 (boundary; date-only equality is contract C-08)", lambda w: (w["v"], w["a"]) == (1, 1), None, "ADMITTED"),
        ("record v=0, a=3", lambda w: (w["v"], w["a"]) == (0, 3), None, "ADMITTED")],
       [("at least one earlier verification is admissible", lambda w: w["v"] < w["a"])],
       ("if the two timestamps come from clocks with unknown offset in {-1,0,1}",
        [("unknown clock offset", lambda w: w["v"] + w["offset"] <= w["a"])],
        lambda w: (w["v"], w["a"]) == (2, 1), None))

# CA-04 result preservation
anchor("CA-04", "ANCHOR-04", "a downstream execution failure does not establish that an upstream measurement never occurred",
       dict(up_measured=B, up_record=B, down_failed=B),
       [("a retrieved upstream record shows the measurement occurred (inherits CA-06)", lambda w: imp(w["up_record"], w["up_measured"]))],
       [("downstream failed => upstream not measured", lambda w: w["down_failed"], lambda w: not w["up_measured"], "UNSOUND"),
        ("downstream failed and upstream record present => upstream measured", lambda w: w["down_failed"] and w["up_record"], lambda w: w["up_measured"], "SOUND")],
       [("failure with no upstream measurement is admissible (the anchor does not assert the measurement happened)", lambda w: w["down_failed"] and not w["up_measured"])],
       ("if downstream could only run, and so fail, after a recorded upstream measurement and records could be lost",
        [("failure only after upstream", lambda w: imp(w["down_failed"], w["up_measured"]))],
        lambda w: w["down_failed"], lambda w: w["up_measured"]))

# CA-05 corrective correspondence; output space of four states
O4 = ("bad", "expected", "other", "none")
anchor("CA-05", "ANCHOR-05", "disappearance of an original erroneous output does not establish production of the expected correct output",
       dict(out=O4), [],
       [("output is not 'bad' => output is 'expected'", lambda w: w["out"] != "bad", lambda w: w["out"] == "expected", "UNSOUND"),
        ("output observed as 'expected' => output is 'expected'", lambda w: w["out"] == "expected", lambda w: w["out"] == "expected", "SOUND")],
       [("'expected' remains admissible once 'bad' is gone", lambda w: w["out"] == "expected")],
       ("if the output space were exactly {bad, expected}",
        [("binary output space", lambda w: w["out"] in ("bad", "expected"))],
        lambda w: w["out"] != "bad", lambda w: w["out"] == "expected"))

# CA-06 evidence correspondence
anchor("CA-06", "ANCHOR-06", "a declaration that evidence exists does not establish its existence, applicability or sufficiency",
       dict(declared=B, exists=B, retrieved=B, scope_match=B, applicable=B, criteria_met=B, sufficient=B),
       [("retrieved and hash-verified => exists", lambda w: imp(w["retrieved"], w["exists"])),
        ("applicability needs existence and a scope match", lambda w: w["applicable"] == (w["exists"] and w["scope_match"])),
        ("sufficiency needs applicability and the contract criteria (C-12)", lambda w: w["sufficient"] == (w["applicable"] and w["criteria_met"]))],
       [("declared => exists", lambda w: w["declared"], lambda w: w["exists"], "UNSOUND"),
        ("declared => sufficient", lambda w: w["declared"], lambda w: w["sufficient"], "UNSOUND"),
        ("retrieved => exists", lambda w: w["retrieved"], lambda w: w["exists"], "SOUND"),
        ("retrieved => applicable", lambda w: w["retrieved"], lambda w: w["applicable"], "UNSOUND"),
        ("retrieved, scope match, criteria met => sufficient", lambda w: w["retrieved"] and w["scope_match"] and w["criteria_met"], lambda w: w["sufficient"], "SOUND")],
       [("declared and actually sufficient is admissible", lambda w: w["declared"] and w["sufficient"])],
       ("if every declaration were audited before it could be written (declared => retrieved)",
        [("audited declarations", lambda w: imp(w["declared"], w["retrieved"]))],
        lambda w: w["declared"], lambda w: w["exists"]))

def run(verbose=True):
    bad, out = 0, []
    for A in ANCHORS:
        rows, ok_all = [], True
        for name, p, c, exp in A["fixtures"]:
            if exp in ("EXCLUDED", "ADMITTED"):
                obs, cm = ("ADMITTED" if consistent(A["domains"], A["axioms"], p) else "EXCLUDED"), None
            else:
                obs, cm = rule(A["domains"], A["axioms"], p, c)
            ok = obs == exp; ok_all &= ok
            rows.append("  fixture %-70s expected %-8s observed %-8s %s%s" % (name, exp, obs, "ok" if ok else "MISMATCH", ("  countermodel " + str(cm)) if cm else ""))
        for name, f in A["controls"]:
            obs = consistent(A["domains"], A["axioms"], f); ok_all &= obs
            rows.append("  control %-70s expected ADMISSIBLE observed %-12s %s" % (name, "ADMISSIBLE" if obs else "NOT_ADMISSIBLE", "ok" if obs else "MISMATCH"))
        iname, extra, ip, ic = A["invalidation"]
        dom = dict(A["domains"])
        if A["id"] == "CA-03": dom["offset"] = (-1, 0, 1)
        if A["id"] == "CA-01": axs = A["axioms"] + extra
        elif A["id"] == "CA-03": axs = extra
        else: axs = A["axioms"] + extra
        # under the changed condition the anchor's prohibition no longer holds:
        # the forbidden inference becomes SOUND, or (CA-03) the excluded record becomes ADMITTED
        if A["id"] == "CA-03":
            obs, expect_inv = ("ADMITTED" if consistent(dom, axs, ip) else "EXCLUDED"), "ADMITTED"
        else:
            obs, _ = rule(dom, axs, ip, ic); expect_inv = "SOUND"
        inv_ok = obs == expect_inv; ok_all &= inv_ok
        rows.append("  invalidation %-65s expected %-7s observed %-7s %s" % (iname, expect_inv, obs, "ok" if inv_ok else "MISMATCH"))
        status = "DERIVED_IN_OWN_VOCABULARY" if ok_all else "NOT_DERIVED"
        if not ok_all: bad += 1
        out.append("%s (work order %s): %s\n  relationship: %s\n%s" % (A["id"], A["wo"], status, A["relationship"], "\n".join(rows)))
    if verbose: print("\n".join(out))
    return bad

if __name__ == "__main__":
    b = run()
    print("\nanchors: %d   not derived: %d" % (len(ANCHORS), b))
    sys.exit(1 if b else 0)
