#!/usr/bin/env python3
"""build_registers.py -- writes the RESILIENCE-02 JSON registers from one structured source.
Standard library only. Writes into the directory given as argv[1] (the package root).
Content was authored by the reviewer (Perplexity) from the raw logs in raw/; this script only serialises it."""
import json, os, sys

OUT = sys.argv[1]
FROZEN = "d7009efa285d16213b697de2a996ce2ed1de05ad"
BASE = "79e775c7d171fa5bf74a34ca64b1299109537074"
R01 = "1c85f6078c4d5582a3073704d545cf8e1c58c1c6"
HEAD_AT_START = "dbb7fbf4e576b0556e215f27c0a57ca7a714f050"
PIN = "9bdf54c6bdf63141eb0d1882ddd0742242f4e6af"
AP = "experimental/anchor-provenance/"
HIST_SESSION = "personal session 43d44462-e0bd-4746-9619-e8b598a682cd (RESILIENCE-01 work; work order at chunk 19, 2026-12-01T13:43:56Z)"
R01_REC = "experimental/instrument-dispatch/review/reviewer-perplexity/resilience-01/RESILIENCE_01.md @ " + FROZEN

def dump(name, obj):
    with open(os.path.join(OUT, name), "w", encoding="utf-8") as f:
        json.dump(obj, f, indent=1, ensure_ascii=False); f.write("\n")

COMMON_OPS = "Python 3.14.8, git 2.x, Linux 6.1.155, temp dirs under /tmp (no enclosing git repo unless stated), SIMULATORS_PATH unset unless stated"

def F(fid, cond, loc, contract, expected, actual, repro, raw, hist, cls, outcome, basis="OBSERVED", validity="VALID",
      assumptions="", limits="", discr="", ppx="", rev=None, counter=""):
    return {"id": fid, "frozen_sha": FROZEN, "condition": cond, "section": ppx, "location": loc, "contract": contract,
            "expected_independent": expected, "actual_observed": actual, "reproduction": repro,
            "raw_evidence": raw, "historical_evidence": hist, "assumptions": assumptions,
            "operating_conditions": COMMON_OPS, "detection_limitations": limits,
            "discriminating_investigation": discr, "counter_perspective": counter,
            "classification_original": cls, "classification_revised": rev,
            "evidence": {"basis": basis, "validity": validity, "outcome": outcome}}

RP = "AP_DIR=<frozen>/" + AP + " python3 probes/%s"
findings = [
 F("R02-F01", "R", AP + "provenance.py:assess lines 75 and 107-117; resilience_tests.py:investigate line 90",
   "C-03 (distinguishable non-measurement conditions); RESILIENCE-01 order AR-11 required observation",
   "fallback_tree call with manifest '<no manifest>' checks the pinned tree against the evidence directory; authentic bytes read ESTABLISHED",
   "locate_manifest is called unconditionally and its directory search accepts any MANIFEST.json with a matching 7-char anchor prefix; the foreign manifest's file list is used with the fallback's files_root/path_prefix, every path gives PATH_NOT_IN_COMMIT, authentic files read CONTRADICTED. Prediction for PV20 was MISMATCH (my expectation was ESTABLISHED).",
   RP % "prov_probes_b.py", "raw/prov_probes.log PV20; raw/prov_probes_b.log PV20b, PV20c_cause",
   "RESILIENCE-01 fixed the AR-01/AR-11b silent fallback (provenance.py docstring; " + R01_REC + "). The hijack path was not tested there.",
   "CONFIRMED_IMPLEMENTATION_DEFECT", "DETECTED",
   assumptions="A second MANIFEST.json exists anywhere under the repo root with the same anchor prefix (in the synthetic world: a copied package directory).",
   limits="Not observed on the PR #50 tree itself; there the only other MANIFEST.json files would need the same 7-char prefix.",
   discr="Run the fallback with locate_manifest bypassed (patched copy, outside the record) and compare.", ppx="PPX-06",
   counter="An integrity verdict (CONTRADICTED) produced by a navigation event is the exact confusion AR-11 was meant to exclude."),
 F("R02-F02", "R", AP + "provenance.py:locate_manifest line 63", "C-05 (node-name identity); CA-02 (label is not origin)",
   "search identifies a manifest only by full anchor identity", "a 7-character prefix match is accepted as the manifest's anchor",
   RP % "prov_probes.py", "raw/prov_probes.log PV16", "not in the RESILIENCE-01 record", "CONFIRMED_IMPLEMENTATION_DEFECT", "DETECTED",
   limits="Collision needs a crafted or accidental 7-hex collision; probe used a crafted manifest.", ppx="PPX-06",
   counter="The instrument enforces CA-02 on its inputs while inferring identity from a label prefix itself (self-inconsistency)."),
 F("R02-F03", "R", AP + "provenance.py:assess lines 80-82", "PROPOSED contract question CQ-02",
   "a manifest anchor_commit that conflicts with the caller's pin is reported", "the conflict is silently ignored when a pin is given",
   RP % "prov_probes.py", "raw/prov_probes.log PV06", "not in the record", "CONTRACT_QUESTION", "DETECTED", ppx="PPX-04"),
 F("R02-F04", "R", AP + "provenance.py:assess line 72 and _git rev checks", "PROPOSED CQ-01 (pin form); ai_entry rule 'full ids'",
   "a pin is accepted only as a full 40-hex commit id", "pin 'HEAD' and a 7-char short id are accepted, pin_source CALLER, historical ESTABLISHED; a tree id gives HISTORY_UNAVAILABLE",
   RP % "prov_probes.py", "raw/prov_probes.log PV09", "not in the record", "CONFIRMED_IMPLEMENTATION_DEFECT", "DETECTED", ppx="PPX-04",
   counter="With pin HEAD the 'external' anchor moves with the tree it is meant to check."),
 F("R02-F05", "R", AP + "provenance.py:assess lines 85-94 and 111", "C-03; C-04",
   "an empty file registration is reported as not assessable", "local AGREE (vacuous) and HISTORY_UNAVAILABLE although the pinned commit is in local objects",
   RP % "prov_probes.py", "raw/prov_probes.log PV12", "not in the record", "CONFIRMED_IMPLEMENTATION_DEFECT", "DETECTED", ppx="PPX-06",
   counter="HISTORY_UNAVAILABLE asserts absence of history; the history was present."),
 F("R02-F06", "R", AP + "provenance.py:assess line 87", "none", "malformed manifest (files is a list) is reported as MANIFEST_UNREADABLE",
   "uncaught AttributeError", RP % "prov_probes.py", "raw/prov_probes.log PV13", "not in the record", "CONFIRMED_IMPLEMENTATION_DEFECT", "DETECTED", ppx="PPX-06"),
 F("R02-F07", "R", AP + "provenance.py:assess lines 83-84 and 103-105", "C-03",
   "unreadable manifest and absent manifest stay distinguishable in every field", "local_agreement MANIFEST_UNREADABLE but the note says 'no manifest found' and historical reads NOT_ASSESSED_NO_MANIFEST",
   RP % "prov_probes.py", "raw/prov_probes.log PV14", "not in the record", "CONFIRMED_IMPLEMENTATION_DEFECT", "DETECTED", ppx="PPX-06"),
 F("R02-F08", "R", AP + "provenance.py:locate_manifest line 55", "PROPOSED CQ-03",
   "multiple candidate manifests are reported", "first in os.walk order is used, no note", RP % "prov_probes.py", "raw/prov_probes.log PV15",
   "not in the record", "CONTRACT_QUESTION", "DETECTED", limits="os.walk order is filesystem-dependent; only one ordering observed.", ppx="PPX-06"),
 F("R02-F09", "R", AP + "provenance.py:_git lines 39-44, assess lines 97-100", "C-03",
   "git unavailable is distinguishable from history unavailable", "both read HISTORY_UNAVAILABLE", RP % "prov_probes.py", "raw/prov_probes.log PV17",
   "not in the record", "CONFIRMED_IMPLEMENTATION_DEFECT", "DETECTED", ppx="PPX-06",
   counter="Tool absence (INACCESSIBLE) is merged into object absence."),
 F("R02-F10", "R", AP + "provenance.py:_git (git -C)", "none (implicit operating condition)",
   "a directory without .git reads HISTORY_UNAVAILABLE", "inside an enclosing repository git walks up and history reads ESTABLISHED against the enclosing repo",
   RP % "prov_probes.py", "raw/prov_probes.log PV18", "R1 derivation noted 'conditional on no enclosing git repo' (raw/preregistration/R1_derivations_before_corrections.txt); not in the RESILIENCE-01 record",
   "IMPLICIT_OPERATING_CONDITION", "DETECTED", ppx="PPX-08"),
 F("R02-F11", "R", AP + "provenance.py:assess line 120 (gitblob of working-tree bytes)", "none (implicit operating condition)",
   "an authentic checkout reads ESTABLISHED", "a checkout with eol=crlf conversion reads CONTRADICTED", RP % "prov_probes_b.py", "raw/prov_probes_b.log PV19b",
   "not in the record", "IMPLICIT_OPERATING_CONDITION", "DETECTED",
   limits="Affects paths compared as working-tree bytes; the .anchor copies are affected only if attributes apply to them.", ppx="PPX-08"),
 F("R02-F12", "R", AP + "provenance.py:assess (scope = manifest file list)", "PROPOSED CQ-04",
   "the scope of an ESTABLISHED verdict is stated", "a registered subset reads ESTABLISHED while an unregistered copy was tampered; the fallback ignores extra files",
   RP % "prov_probes.py", "raw/prov_probes.log PV11; raw/prov_probes_b.log PV20b", "record states the registered scope for preservation (178 files) but not for provenance verdicts",
   "CONTRACT_QUESTION", "DETECTED", ppx="PPX-06"),
 F("R02-F13", "R", AP + "provenance.py:assess lines 97-100; pr50_probes.py", "U-04; PROPOSED CQ-01",
   "complete-package substitution is distinguishable from missing history", "with the authentic external pin a forged package reads HISTORY_UNAVAILABLE, identical to a shallow clone; on the real PR #50 shallow route the matched tamper reads HISTORY_UNAVAILABLE and baseline_check rc 0 'ARCHIVE 10/10 verified'",
   RP % "prov_probes.py" + "; git clone --depth 1 then pr50_probes.py", "raw/prov_probes.log PV04, PV07; raw/acq_shallow_pr50_probes.log; raw/acquisition.log",
   "U-04 in " + R01_REC + " (full clone). Shallow-route extension is new.", "REPRODUCED_AND_EXTENDED", "DETECTED", ppx="PPX-04"),
 F("R02-F14", "R", AP + "reconstruct.py:reconstruct lines 26-35", "PROPOSED CQ-05",
   "determination considers all declared variables", "UNIQUE with free variables (RS05: 1 constrained state, 9 full); UNIQUE with zero-variable True constraint (RS11); empty domain on a free variable reads UNDERDETERMINED though the full system has 0 states (RS13)",
   RP % "recon_probes.py", "raw/recon_probes.log RS05, RS11, RS13", "not in the record", "CONFIRMED_IMPLEMENTATION_DEFECT (RS13); CONTRACT_QUESTION (RS05, RS11)", "DETECTED",
   limits="unresolved_region is preserved in RS05, so the free variables are visible; the label alone is the issue.", ppx="PPX-05"),
 F("R02-F15", "R", AP + "reconstruct.py (finite domains)", "PROPOSED CQ-05",
   "enumeration bounds are recorded with the determination", "bounds {0,1} give UNIQUE, wider bounds give 3 states; bounds are not part of the output",
   RP % "recon_probes.py", "raw/recon_probes.log RS09, RS10", "not in the record", "IMPLICIT_OPERATING_CONDITION", "DETECTED", ppx="PPX-05"),
 F("R02-F16", "R", AP + "reconstruct.py line 34", "none", "a constraint reading an undeclared variable is reported", "KeyError",
   RP % "recon_probes.py", "raw/recon_probes.log RS12", "not in the record", "CONFIRMED_IMPLEMENTATION_DEFECT", "DETECTED", ppx="PPX-05"),
 F("R02-F17", "R", AP + "reconstruct.py:closure lines 39-50", "PROPOSED CQ-06",
   "incomplete history, out-of-domain history and INCONSISTENT reconstruction each get a distinct closure class",
   "history missing a variable -> CLOSURE_DISCREPANCY; out-of-domain value on a free variable -> CLOSURE_CONSISTENT; INCONSISTENT reconstruction -> CLOSURE_DISCREPANCY with empty differences",
   RP % "recon_probes.py", "raw/recon_probes.log closure section",
   "The empty-differences case was flagged in my CHECK comment on PR #50 at " + HEAD_AT_START + " (outside the frozen target; seen after R). Reproduced.",
   "CONFIRMED_IMPLEMENTATION_DEFECT", "DETECTED", ppx="PPX-05"),
 F("R02-F18", "R", AP + "deps.py:_terminal lines 57-59, trace lines 61-76", "C-12",
   "a SUBJECT, ASSUMPTION or OPEN CONTRACT node stays visible even when it declares its own requires",
   "such nodes are non-terminal, are not counted, and the anchor reads GROUNDED (false grounding)",
   RP % "deps_probes.py", "raw/deps_probes.log DG04, DG05, DG06", "not in the record", "CONFIRMED_IMPLEMENTATION_DEFECT", "DETECTED",
   limits="The real dependency_map.json has no such nodes (raw/deps_probes.log real_map); no real anchor is affected at the frozen target.", ppx="PPX-07"),
 F("R02-F19", "R", AP + "deps.py:trace lines 77-88", "C-05",
   "independence is invariant to node ids and type relabelling that do not change the evidentiary relation",
   "a duplicate premise under two ids counts as 2 independent paths; relabelling a shared AXIOM as DERIVATION changes 2 -> 1",
   RP % "deps_probes.py", "raw/deps_probes.log DG07, DG08, DG09, DG14", "not in the record", "CONTRACT_QUESTION", "DETECTED", ppx="PPX-07"),
 F("R02-F20", "R", AP + "deps.py:trace", "PROPOSED CQ-07",
   "OR support paths are evaluated per alternative", "alternatives are unioned: one grounded path plus one assumption reads UNRESOLVED; a cycle in one alternative makes the anchor CIRCULAR",
   RP % "deps_probes.py", "raw/deps_probes.log DG10, DG11", "not in the record", "CONTRACT_QUESTION", "DETECTED",
   counter="Conservative: it cannot create false grounding, but it erases a grounded alternative.", ppx="PPX-07"),
 F("R02-F21", "R", AP + "deps.py:trace line 77", "none", "unknown anchor id is reported", "KeyError", RP % "deps_probes.py", "raw/deps_probes.log DG13",
   "not in the record", "CONFIRMED_IMPLEMENTATION_DEFECT", "DETECTED", ppx="PPX-07"),
 F("R02-F22", "R", AP + "dependency_map.json node types", "C-16",
   "shared reviewer/author dependence is representable", "no node type for reviewer or author; shared authorship is invisible to deps",
   RP % "deps_probes.py", "raw/deps_probes.log DG15", "U-10 (honour-based independence) in " + R01_REC, "MISSING_DEFINITION", "DETECTED", ppx="PPX-07"),
 F("R02-F23", "R", AP + "dependency_map.json", "C-16",
   "independence counting is exercised on the real map", "the real map has no support_paths; independent_paths is 0 for every real anchor; counting was exercised only on the synthetic AR-07 fixture; LOGIC-FMC is shared by all 14 anchors",
   RP % "deps_probes.py", "raw/deps_probes.log real_map", "U-08 (LOGIC-FMC shared) in " + R01_REC, "TEST_COVERAGE_GAP", "DETECTED", ppx="PPX-07",
   counter="My own reference checker also uses finite enumeration, so it does not supply an independent foundation for LOGIC-FMC."),
 F("R02-F24", "R", AP + "anchors.py:anchor fixtures", "C-12",
   "SOUND fixtures test something beyond restating an axiom", "CA-01 (x2), CA-02, CA-04, CA-06 (x2 including a combination) SOUND fixtures restate an axiom; CA-05 SOUND fixture is a tautology; CA-03 EXCLUDED fixture is its own axiom. The substantive checks are the UNSOUND countermodels, which hold exactly when no bridging axiom is declared",
   RP % "anchor_probes.py", "raw/anchor_probes.log fixture_dependence", "record: 'derived means sound in the declared vocabulary' (" + R01_REC + ")", "SCOPE_STATEMENT", "DETECTED",
   basis="DERIVED", ppx="PPX-03"),
 F("R02-F25", "R", AP + "anchors.py:run lines 144-153", "none", "invalidation branches are data-driven",
   "invalidation is special-cased by anchor id (CA-01, CA-03); a new anchor with a domain-changing invalidation needs a code edit",
   "read anchors.py lines 128-160", "source inspection", "not in the record", "AUTHOR_DEPENDENCE", "DETECTED", basis="OBSERVED", ppx="PPX-03"),
 F("R02-F26", "R", AP + "anchor_register.json CA-06", "C-12; CA-02",
   "'retrieved => exists' identifies which object exists", "the entailment says an object exists, not that it is the intended object; object identity is a CA-02 relation folded into CA-06",
   RP % "anchor_probes.py", "raw/anchor_probes.log alternative_representations", "not in the record", "CONTRACT_QUESTION", "DETECTED", basis="DERIVED", ppx="PPX-03"),
 F("R02-F27", "R", AP + "resilience_tests.py:main lines 207-209", "none",
   "the meta-control detects a comparator that replaces expected with observed", "it cannot: H-1 is evaluated by the same comparator, so mutation MU10 escapes",
   "python3 probes/mutation_probes.py <frozen>", "raw/mutation_probes.log MU10; fixtures/mutation_expected.json (prediction was DETECTED -> MISMATCH)",
   "record: 'the comparator catches a deliberately wrong expectation' (" + R01_REC + "); true for that case, does not cover substitution", "TEST_COVERAGE_GAP", "DETECTED", ppx="PPX-09"),
 F("R02-F28", "R", AP + "resilience_tests.py:investigate lines 71-76", "none",
   "AR-10 discriminates source inspection from runtime reproduction in an instrument", "investigate() returns hard-coded NOT_ASSESSED constants for source_only; AR-10 tests a harness branch",
   "read resilience_tests.py lines 65-76", "source inspection; raw/cycle_probes.log C6", "not in the record", "TEST_COVERAGE_GAP", "DETECTED", ppx="PPX-09"),
 F("R02-F29", "R", AP + "resilience_tests.py:main line 195 (comment) and AR-09 fixture", "none",
   "AR-09's label matches what the fixture discriminates", "the label says 'underdetermined (A3 lost)' but the full set already has 2 states; losing A3 changes only unresolved_region",
   "hand enumeration in raw/preregistration/R1_derivations_before_corrections.txt", "raw/preregistration/R1_derivations_before_corrections.txt",
   "The RESILIENCE-01 correction note already states the discrimination is by unresolved_region (fixtures/ar_expected_corrections.json, read after R). The code-comment label persists.",
   "REPRODUCED_PRIOR_CONCLUSION (discrimination); NEW (persisting label)", "DETECTED", basis="DERIVED", ppx="PPX-05"),
 F("R02-F30", "T", AP + "resilience_tests.py:dims lines 119-128", "RESILIENCE-01 order section 10",
   "per-test dimensions include every measure the RESILIENCE-01 order listed", "'dependency paths recoverable' is absent; reconstruction_ambiguity is 0 for both INCONSISTENT and UNCONSTRAINED",
   "compare dims() keys with the order text", "source inspection", "RESILIENCE-01 work order section 10, retrieved from " + HIST_SESSION,
   "LOST_REQUIREMENT", "DETECTED", ppx="PPX-11",
   counter="Found only because the original order was retrieved in Condition T; R did not detect it."),
 F("R02-F31", "R", AP + "resilience_tests.py:main exit", "C-02",
   "exit status reflects every recorded expectation set, or the choice is declared", "rc 0 with 2 mismatches against the original expectations; rc follows corrected expectations only",
   "python3 resilience_tests.py", "raw/rerun_resilience_tests.py.log", "record states corrections are separate files; exit-code scope not stated", "CONTRACT_QUESTION", "DETECTED", ppx="PPX-09"),
 F("R02-F32", "R", AP + "pr50_probes.py", "C-02",
   "rc 0 means probes met expectations", "pr50_probes has no expectations and exits 0 whenever it finishes; in an archive without git it crashes with a traceback rather than a classified result",
   "run pr50_probes.py in archive copy", "raw/acquisition.log; raw/acq_fullclone_offline_pr50_probes.log", "not in the record", "TEST_COVERAGE_GAP", "DETECTED", ppx="PPX-08"),
 F("R02-F33", "R", AP + "check_entry.py lines 14-28; experimental/instrument-dispatch/ai_entry.json", "none",
   "entry-point faults are classified; the entry covers its own instruments", "missing or renamed ai_entry.json -> traceback; relocated file counted twice as MISSING; broken navigation with intact evidence -> 35 MISSING; undeclared extra file not reported; ai_entry.json checksums neither itself nor the anchor-provenance instruments",
   "python3 probes/entry_probes.py <frozen>", "raw/entry_probes.log NE01-NE06", "U-05 (navigation brittleness) in " + R01_REC, "CONFIRMED_IMPLEMENTATION_DEFECT", "DETECTED", ppx="PPX-08"),
 F("R02-F34", "R", "mutation coverage across provenance.py, reconstruct.py, deps.py, anchors.py, resilience_tests.py", "none",
   "the RESILIENCE-01 test set detects planted defects in all instruments", "9 of 18 mutations escape: MU03, MU07c, MU08b, MU09, MU10, MU11, MU12, MU13, MU16; control MU00 clean",
   "python3 probes/mutation_probes.py <frozen>", "raw/mutation_probes.log; fixtures/mutation_expected.json",
   "record: mutation_check 2/2 (covers provenance.py via AR-02 only)", "TEST_COVERAGE_GAP", "DETECTED", ppx="PPX-09"),
 F("R02-F35", "R", "pr50_probes.py + baseline_check on full clone", "U-04",
   "baseline_check and provenance agree on a tampered package", "full clone: provenance CONTRADICTED while baseline_check rc 0 'ARCHIVE+GIT_LOCAL 10/10 verified'; moved anchors: provenance FOUND_BY_SEARCH while baseline_check rc 3",
   "unshare -rn python3 pr50_probes.py (full clone)", "raw/acq_fullclone_offline_pr50_probes.log", "U-04 and U-05 in " + R01_REC, "REPRODUCED_PRIOR_CONCLUSION", "DETECTED", ppx="PPX-14"),
 F("R02-F36", "T", "anchors/9bdf54c pin justification", "PROPOSED CQ-01",
   "the pin is justified by a record that predates the manifest and is not authored by the manifest's author", "an independent precedence route exists: REVIEW_ORDER_PR50.md at 8176562 (2026-11-30) names 9bdf54c before MANIFEST.json was added at c320eaf (2026-12-01T07:13-06:00); 9bdf54c is an ancestor of the frozen target and not of main. RESILIENCE-01 cited a PR comment written by the same reviewer after the manifest existed",
   "git log --format='%H %aI %s' -- REVIEW_ORDER_PR50.md anchors/; git merge-base --is-ancestor", "git objects in the clone (commands above)",
   "pr50_probes.py header comment; PR #50 comment 2026-12-01T13:43:29Z", "NEW_DERIVED", "DETECTED", basis="DERIVED", ppx="PPX-04",
   limits="Precedence is from commit metadata, which is author-settable; it does not establish who chose the target."),
 F("R02-F37", "R", "preservation of 178 files", "none",
   "all registered files are byte-identical at " + BASE + " and at the frozen target except declared appends", "178/178 at base; 177 identical plus REVIEW_ORDER_2.md append-only (prefix 5357 of 6362 bytes preserved); declared scope review/ + anchors/ + contracts/ = 164 + 11 + 3 = 178, complete for that scope; 23 implementation and sample files outside the scope are unchanged per git diff",
   "python3 probes/preservation_verify.py repo reg base target", "raw/preservation_verify.log", "record: 178/178", "REPRODUCED_PRIOR_CONCLUSION", "DETECTED", ppx="PPX-02",
   limits="The record's '205 under folder' at 5fca36d was not reproduced: 178 files and 207 entries including trees. Recorded as a discrepancy (UC-05)."),
 F("R02-F38", "T", "RESILIENCE_01.md summary of PR50 probes", "C-02",
   "the summary carries its operating condition", "the historical 9/9 baseline ran with SIMULATORS_PATH set; my offline run without it gives 7 corrected, 2 not executed, rc 0. The raw log header records the condition; the summary sentence does not",
   "unshare -rn python3 pr50_probes.py with SIMULATORS_PATH unset", "raw/acq_fullclone_offline_pr50_probes.log", "raw_pr50_probes.log and RESILIENCE_01.md @ " + FROZEN,
   "LOST_OPERATING_CONDITION (partial)", "DETECTED", ppx="PPX-11"),
 F("R02-F39", "R", "repo diff " + BASE + ".." + FROZEN, "none",
   "ChatGPT's comparison (2 commits, 32 added, 1 modified, +2 lines, no deletions) holds", "33 files: 32 added, 1 modified (REVIEW_ORDER_2.md +2/-0), 2462 insertions, 0 deletions; original bytes an exact prefix",
   "git diff --numstat " + BASE + " " + FROZEN, "raw/preservation_verify.log", "ChatGPT comparison in the work order", "REPRODUCED", "DETECTED", ppx="PPX-01"),
 F("R02-F40", "R", "cycle_probes C8 (closure with an incorrect but admissible history)", "PROPOSED CQ-06",
   "closure distinguishes a correct history from an incorrect one", "an incorrect history inside the admissible region reads CLOSURE_CONSISTENT; closure cannot detect it (by construction: consistent is not identical, which the tool's note says)",
   RP % "cycle_probes.py", "raw/cycle_probes.log C8", "the tool's own note 'consistent is not identical'", "SCOPE_STATEMENT", "DETECTED", basis="DERIVED", ppx="PPX-10"),
]
dump("FINDINGS_REGISTER.json", {"frozen_sha": FROZEN, "note": "classification_revised is null unless a revision happened inside this investigation; none were revised", "findings": findings})

dump("EXPECTATIONS_ORIGINAL.json", {"note": "Expectations written before the corresponding run. Files kept verbatim; this register points to them.",
 "files": {"fixtures/prov_expected.json": "PV01-PV20 predictions", "fixtures/mutation_expected.json": "MU00-MU17 predictions",
  "probes/cycle_probes.py (EXP dict)": "C1-C8", "probes/recon_probes.py (analytic/predicted fields)": "RS01-RS13",
  "probes/deps_probes.py (expected fields)": "DG01-DG15", "raw/preregistration/R1_derivations_before_corrections.txt": "AR-01, AR-03, AR-09, AR-11b, AR-12 hand derivations"}})

dump("EXPECTATIONS_CORRECTIONS.json", {"rule": "Dated notes. Originals are not edited.", "corrections": [
 {"id": "EC-01", "date": "2026-12-01", "target": "probes/cycle_probes.py EXP C5_shared_premise_A1_lost.n_admissible",
  "original": 4, "corrected": 6, "cause": "my arithmetic: without A1 the constraints are y>=1 and z==x over {0,1,2}, so 2 x 3 = 6. The instrument was right.",
  "evidence": "raw/cycle_probes.log C5", "category": "EXPECTATION_ERROR"},
 {"id": "EC-02", "date": "2026-12-01", "target": "fixtures/prov_expected.json PV20", "original": "ESTABLISHED", "corrected": "not corrected; the observation is an instrument defect (R02-F01)",
  "cause": "prediction MISMATCH traced to locate_manifest search, see raw/prov_probes_b.log PV20c_cause", "category": "INSTRUMENT_DEFECT"},
 {"id": "EC-03", "date": "2026-12-01", "target": "fixtures/mutation_expected.json MU10", "original": "DETECTED", "corrected": "not corrected; ESCAPED is a coverage gap (R02-F27)",
  "cause": "H-1 runs through the mutated comparator", "category": "TEST_COVERAGE_GAP"}]})

dump("MUTATION_REGISTER.json", {"frozen_sha": FROZEN, "method": "each mutation applied to a temporary copy of anchor-provenance/; the RESILIENCE-01 tests are then run; DETECTED = any test rc != 0 or any MISMATCH counted", "raw": "raw/mutation_probes.log", "expected": "fixtures/mutation_expected.json",
 "mutations": {"MU00": ["control, no change", "CLEAN"], "MU01": ["provenance always AGREE", "DETECTED"], "MU02": ["ignore pins", "DETECTED"],
  "MU03": ["ignore missing evidence files", "ESCAPED"], "MU04": ["suppress unresolved_region", "DETECTED"], "MU05": ["suppress circular footing", "DETECTED"],
  "MU06": ["count shared dependencies as independent", "DETECTED"], "MU07": ["keep only the first admissible state", "DETECTED"],
  "MU07c": ["discard admissible states beyond the second", "ESCAPED"], "MU08": ["omit historical_continuity field", "DETECTED"],
  "MU08b": ["omit field and make comparator skip absent fields", "ESCAPED"], "MU09": ["skip execution, report success", "ESCAPED"],
  "MU10": ["comparator replaces expected with observed", "ESCAPED (predicted DETECTED)"], "MU11": ["suppress exceptions", "ESCAPED"],
  "MU12": ["summary counters zeroed", "ESCAPED (rc 0; MISMATCH lines still printed)"], "MU13": ["drop IN_TREE_ONLY pin flag", "ESCAPED"],
  "MU14": ["anchor rule always UNSOUND", "DETECTED"], "MU16": ["search ignores want_anchor", "ESCAPED"], "MU17": ["closure always consistent", "DETECTED"]},
 "counts": {"applied": 18, "detected": 9, "escaped": 9, "control_clean": True},
 "not_tested": ["MU15 (reserved id, no mutation defined)", "mutations to check_entry.py", "mutations to pr50_probes.py"]})

dump("ANCHOR_ASSESSMENT.json", {"frozen_sha": FROZEN, "rerun": {"anchors.py": "rc 0, 6/6 (raw/rerun_anchors.py.log)"},
 "per_anchor": {
  "CA-01": {"sound_fixture": "restates axiom (x2)", "unsound_countermodel": "substantive; holds while no bridging axiom is declared", "invalidation": "special-cased in code (R02-F25)", "alt_representation": "run lists: agree"},
  "CA-02": {"sound_fixture": "restates axiom", "alt_representation": "explicit records: agree", "note": "provenance.py search violates CA-02 itself (R02-F02)"},
  "CA-03": {"excluded_fixture": "is its own axiom", "alt_representation": "ISO dates: agree; same-day equality leaves C-08 open", "invalidation": "special-cased in code"},
  "CA-04": {"sound_fixture": "restates axiom"},
  "CA-05": {"sound_fixture": "tautology", "alt_representation": "strings 'OK ', '', None, 'ok' as counterexamples: agree"},
  "CA-06": {"sound_fixture": "restates axiom (x2, including a combination)", "gap": "object identity folded in (R02-F26)"}},
 "findings": ["R02-F24", "R02-F25", "R02-F26"], "scope": "Soundness is relative to the declared finite vocabulary (LOGIC-FMC). Not generalised to other substrates."})

dump("DEPENDENCY_ASSESSMENT.json", {"frozen_sha": FROZEN, "raw": "raw/deps_probes.log",
 "observed": {"cycles_direct_indirect": "detected (DG01, DG02, DG11)", "missing_node": "detected (DG03)", "false_grounding": "DG04-DG06 (R02-F18)",
  "id_sensitivity": "DG07, DG08, DG09, DG14 (R02-F19)", "or_paths": "unioned (DG10, R02-F20)", "missing_anchor": "KeyError (DG13)", "reviewer_dependence": "not representable (DG15)",
  "real_map": "no support_paths; independent_paths 0 for all 14 anchors; LOGIC-FMC shared by all 14 (R02-F23)"},
 "independent_foundation_of_LOGIC_FMC": "NOT_ESTABLISHED; my checker shares the finite-enumeration premise"})

dump("ACQUISITION_REGISTER.json", {"frozen_sha": FROZEN, "routes": {
  "full_clone_online": {"anchors": "rc 0", "resilience_tests": "rc 0", "mutation_check": "2/2", "check_entry": "0 problems", "repo_tests": "230 run, 3 failures in tests/test_fitness_bin_self_test.py (U-09)", "raw": ["raw/rerun_*.log", "raw/repo_tests.log"]},
  "full_clone_offline (unshare -rn)": {"pr50_probes": "matches historical raw_pr50_probes.log except SIMULATORS_PATH (7 corrected, 2 not executed vs 9/9)", "raw": "raw/acq_fullclone_offline_pr50_probes.log"},
  "shallow_depth1": {"pr50_probes": "AR-12 and AR-02 HISTORY_UNAVAILABLE; AR-02 tamper undetected, baseline_check rc 0 ARCHIVE 10/10", "raw": "raw/acq_shallow_pr50_probes.log"},
  "archive (git archive, no .git)": {"anchors": "rc 0", "resilience_tests": "rc 0", "mutation_check": "rc 0", "pr50_probes": "crash, no git", "raw": "raw/acquisition.log"},
  "raw_single_file": {"anchors.py": "runs alone", "resilience_tests.py": "ModuleNotFoundError provenance", "raw": "raw/acquisition.log"},
  "partial_blobless_offline": {"provenance": "ESTABLISHED (PV07)", "raw": "raw/prov_probes.log"}},
 "not_tested": ["Python versions other than 3.14.8", "Windows/macOS", "repro_grok_access.py rerun"]})

dump("COVERAGE_REGISTER.json", {"frozen_sha": FROZEN, "sections": {
  "PPX-01": "EXECUTED (F39)", "PPX-02": "EXECUTED (F37)", "PPX-03": "EXECUTED (F24-F26)", "PPX-04": "EXECUTED (F03, F04, F13, F36)",
  "PPX-05": "EXECUTED (F14-F17, F29)", "PPX-06": "EXECUTED (F01, F02, F05-F09, F12)", "PPX-07": "EXECUTED (F18-F23)",
  "PPX-08": "EXECUTED (F10, F11, F32, F33)", "PPX-09": "EXECUTED (F27, F28, F31, F34)", "PPX-10": "EXECUTED (raw/cycle_probes.log, F40)",
  "PPX-11": "EXECUTED (CONDITION_COMPARISON.json)", "PPX-12": "EXECUTED (HISTORICAL_CLOSURE.json)", "PPX-13": "EXECUTED (UNRESOLVED_CONTINUITY.json)",
  "PPX-14": "EXECUTED (HISTORICAL_PRECEDENCE.json, F35)", "PPX-15": "EXECUTED (PROTOCOL_TRANSFER.md)"},
 "not_tested": [
  {"item": "Grok access reproduction (repro_grok_access.py) rerun", "outcome": "NOT_TESTED", "reason": "skipped for time"},
  {"item": "U-09 failures at " + BASE, "outcome": "NOT_TESTED", "reason": "rerun only at the frozen target; 'predates' claim carried from history"},
  {"item": "Other Python versions and operating systems", "outcome": "NOT_TESTED"},
  {"item": "Mutations to check_entry.py and pr50_probes.py", "outcome": "NOT_TESTED"},
  {"item": "Manus and Kimi results", "outcome": "NOT_TESTED", "reason": "excluded by the work order before freezing this report"}]})

dump("HISTORICAL_PRECEDENCE.json", {"frozen_sha": FROZEN, "chain": [
  {"commit": "8176562", "date": "2026-11-30", "event": "REVIEW_ORDER_PR50.md names " + PIN + " as frozen target"},
  {"commit": "c320eaf", "date": "2026-12-01T07:13-06:00", "event": "anchors/9bdf54c/MANIFEST.json added"},
  {"commit": "5fca36d", "event": "preservation register created (178 files; record says 205 entries under folder, observed 207 with trees)"},
  {"commit": BASE, "event": "starting revision for RESILIENCE-01"},
  {"commit": R01, "event": "RESILIENCE-01 committed"},
  {"commit": FROZEN, "date": "2026-12-01T14:03:01Z", "event": "HANDOFF GROK-02; frozen target of this investigation"},
  {"commit": HEAD_AT_START, "event": "branch head at start (ChatGPT response; 6 files under reviewer-chatgpt/resilience-response-01/); not investigated"}],
 "pin_ancestry": {"9bdf54c ancestor of frozen": True, "9bdf54c ancestor of main": False},
 "limitation": "commit dates are author-settable; precedence is ordering in the object graph plus declared dates"})

dump("MEMORY_PROVENANCE.json", {"rule": "Memory-derived information is not represented as independently observed evidence.",
 "pre_retrieval": {"file": "raw/preregistration/H0_preregistration.txt", "recalled_without_source": "none identified",
   "injected_context_of_unknown_origin": ["platform 'learned user context' sentence about method-layer and the instrument-dispatch draft", "knowledge-wiki index entry projects/method-layer"]},
 "retrieved": [
  {"what": "RESILIENCE-01 work order text, including AR-01..AR-12 required observations and section 10 measures", "source": HIST_SESSION, "when": "Condition T", "used_for": ["R02-F30"]},
  {"what": "RESILIENCE-01 record, raw logs, correction files", "source": "repository @ " + FROZEN, "when": "Condition T (corrections file read after R1 derivations)", "used_for": ["R02-F29", "R02-F35", "R02-F38", "U-list"]},
  {"what": "PR #50 comments including my CHECK at " + HEAD_AT_START, "source": "GitHub PR #50", "when": "after R", "used_for": ["R02-F17 (reproduced)", "R02-F36"]}],
 "unknown_provenance": ["injected learned-context summary (generation mechanism not inspectable)"],
 "prior_exposure_during_R": ["provenance.py docstring states the AR-01 correction", "fixtures/ar_expected.json original expectations read before derivation"]})

dump("CONDITION_COMPARISON.json", {"rule": "No ranking and no combined score.", "tasks": [
  {"task": "AR-03/AR-12 determination", "H": "record: UNDERDETERMINED after correction", "R": "derived UNDERDETERMINED before reading corrections", "T": "agree"},
  {"task": "AR-09 discrimination", "H": "correction note: unresolved_region discriminates", "R": "same, plus persisting label", "T": "agree; label residue new"},
  {"task": "preservation", "H": "178/178", "R": "178/178 via git objects; scope enumerated", "T": "agree; 205 vs 207 entry count unreproduced"},
  {"task": "PR50 probes", "H": "9/9 with SIMULATORS_PATH", "R": "7 corrected, 2 not executed without it", "T": "operating-condition difference, not contradiction"},
  {"task": "mutation sensitivity", "H": "2/2 on provenance.py", "R": "9/18 escape across instruments", "T": "scope difference"},
  {"task": "closure INCONSISTENT empty differences", "H": "flagged in CHECK at " + HEAD_AT_START, "R": "found independently (exposure to the CHECK came after)", "T": "reproduced"},
  {"task": "pin justification", "H": "PR comment by same reviewer", "R": "earlier commit-precedence route", "T": "new route; no contradiction"},
  {"task": "dimension list", "H": "order section 10 lists 'dependency paths recoverable'", "R": "not detected", "T": "lost requirement found only through H material (R02-F30)"},
  {"task": "provenance/deps/reconstruct defects F01-F23", "H": "absent", "R": "found", "T": "new"}],
 "effort": {"t0": "2026-12-01T14:50:01Z", "T_start": "2026-12-01T14:59:18Z (from raw/preregistration/T_start.txt)", "note": "wall-clock only; probe runtimes in raw logs; no CPU timing tool available"}})

U = [("U-01", "Grok access failure cause", "UNVERIFIABLE", "UNCHANGED", "UNKNOWN; re-investigate when Grok raw logs are supplied"),
     ("U-02", "original Grok order text", "MISSING", "UNCHANGED", "UNKNOWN; re-investigate when the text is supplied"),
     ("U-03", "selftest KeyError without register_map", "CONFIRMED_IMPLEMENTATION_DEFECT", "REPRODUCED at frozen (raw/u03_repro.log)", None),
     ("U-04", "matched anchor+manifest tamper", "OPEN", "REPRODUCED and EXTENDED to shallow route (R02-F13, F35)", None),
     ("U-05", "navigation brittleness", "OPEN", "REPRODUCED (rc 3 on AR-01/AR-11; R02-F33, F35)", None),
     ("U-06", "exit status with skipped cases", "OPEN under C-02", "REPRODUCED (rc 0 with 2 not executed)", None),
     ("U-07", "date semantics", "OPEN", "UNCHANGED; C-08 same-day equality noted", None),
     ("U-08", "LOGIC-FMC shared", "OPEN", "REPRODUCED (R02-F23)", None),
     ("U-09", "3 pre-existing test failures", "OBSERVED", "REPRODUCED at frozen only; 'predates' not re-verified", "re-run at " + BASE),
     ("U-10", "honour-based independence", "OPEN", "UNCHANGED; no reviewer node type (R02-F22)", "UNKNOWN until an external record of reviewer inputs exists")]
dump("HISTORICAL_CLOSURE.json", {"source": R01_REC + " section 7", "items": [{"id": a, "subject": b, "historical": c, "this_investigation": d, "reinvestigation_condition": e} for a, b, c, d, e in U],
 "contracts": {"source": "raw/contracts.log", "C-01": "SETTLED", "C-02..C-16": "OPEN (15)", "note": "no contract settled or changed here"}})

dump("UNRESOLVED_CONTINUITY.json", {"items": [
  {"id": "UC-01", "subject": "Grok access cause (U-01)", "state": "UNKNOWN", "expiry": "Grok raw logs supplied"},
  {"id": "UC-02", "subject": "U-09 predates RESILIENCE-01", "state": "NOT_TESTED", "expiry": "rerun at " + BASE},
  {"id": "UC-03", "subject": "Whether shared model family between RESILIENCE-01 author and this reviewer creates shared blind spots", "state": "UNRESOLVED", "expiry": "a reviewer with independent inputs repeats PPX-05..PPX-09"},
  {"id": "UC-04", "subject": "Who chose 9bdf54c", "state": "UNRESOLVED", "expiry": "user statement or earlier external record"},
  {"id": "UC-05", "subject": "'205 under folder' count at 5fca36d", "state": "UNRESOLVED (observed 178 files, 207 entries with trees)", "expiry": "author explains counting method"},
  {"id": "UC-06", "subject": "Proposed contract questions CQ-01..CQ-07", "state": "OPEN, not settled here", "expiry": "user decision"}],
 "proposed_contract_questions": {
  "CQ-01": "What form and justification must an external pin have (full 40-hex; record that predates the manifest)?",
  "CQ-02": "Must a manifest anchor that conflicts with the caller pin be reported?",
  "CQ-03": "What happens when several candidate manifests are found?",
  "CQ-04": "Must every ESTABLISHED verdict state its file scope?",
  "CQ-05": "Is determination over constrained variables or all declared variables, and must bounds be recorded?",
  "CQ-06": "Which closure classes exist for incomplete, out-of-domain, or inconsistent comparisons?",
  "CQ-07": "Are support_paths alternatives (OR) or a conjunction?"}})
print("ok")
