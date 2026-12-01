#!/usr/bin/env python3
"""build_reconciliation.py -- serialises the Perplexity x Kimi RESILIENCE-02 reconciliation registers.
Stdlib only. argv[1] = output directory. Content authored by Perplexity from raw/ and the two packages."""
import json, os, sys
OUT = sys.argv[1]
def dump(n, o):
    with open(os.path.join(OUT, n), "w", encoding="utf-8") as f: json.dump(o, f, indent=1, ensure_ascii=False); f.write("\n")

X = "raw/k2_reconcile_probes_py314.log (and _py312)"
K = "raw/kimi_probe_reruns/ (Kimi's own probe, rerun by Perplexity)"
# status vocabulary:
# REPRODUCED_INDEPENDENT  Perplexity reproduced with its own probe (no Kimi code)
# REPRODUCED_KIMI_PROBE   Kimi's probe rerun by Perplexity gives Kimi's logged output; no separate Perplexity probe
# CORRESPONDS_R02         Perplexity RESILIENCE-02 found the same behaviour before seeing Kimi's package
# PARTIAL                 related but not the same behaviour; both kept separately
rows = [
 ("K2-F-01", "provenance CLI exit 0 on every verdict", "REPRODUCED_INDEPENDENT", X + " X07", None, "new to R02"),
 ("K2-F-02", "empty manifest + available history -> HISTORY_UNAVAILABLE", "CORRESPONDS_R02", K, "R02-F05", ""),
 ("K2-F-03", "manifest path escapes files_root", "REPRODUCED_INDEPENDENT", X + " X01, X02, X03", None, "new to R02; extended to absolute paths and symlinks (X02, X03); Kimi recorded symlinks untestable on its mount"),
 ("K2-F-04", "duplicate JSON keys silently shadow", "REPRODUCED_INDEPENDENT", X + " X04a, X04b, X05", None, "new to R02; verdict depends on key order (X04a AGREE, X04b DISAGREE); duplicate test block in ar_expected.json passes rc 0 (X05)"),
 ("K2-F-05", "wrong-type manifest crashes", "CORRESPONDS_R02", K, "R02-F06", ""),
 ("K2-F-06", "ESTABLISHED is pin-relative", "CORRESPONDS_R02", K, "R02-F04, R02-F13 (PV05 wrong pin, PV09 HEAD/short pin)", ""),
 ("K2-F-07", "os.walk order decides among manifests", "CORRESPONDS_R02", K, "R02-F08", ""),
 ("K2-F-08", "7-char prefix acceptance", "CORRESPONDS_R02", K, "R02-F02", ""),
 ("K2-F-09", "independence survives renaming", "CORRESPONDS_R02 (partial)", K, "R02-F19", "Kimi adds IND-08: renaming one cycle member turns CIRCULAR into GROUNDED. Not in R02; reproduced through Kimi's probe only"),
 ("K2-F-10", "empty support path counts as independent", "REPRODUCED_INDEPENDENT", X + " X06", None, "new to R02"),
 ("K2-F-11", "zero-variable UNIQUE", "CORRESPONDS_R02", K, "R02-F14 (RS11)", ""),
 ("K2-F-12", "domain incompleteness invisible", "CORRESPONDS_R02", K, "R02-F14 (RS05, RS13), R02-F15 (RS09/RS10)", "R02 adds RS13: an empty domain on an unconstrained variable reads UNDERDETERMINED though the full system has 0 states"),
 ("K2-F-13", "partial history reads as closure discrepancy", "CORRESPONDS_R02", K, "R02-F17", "R02 adds out-of-domain history -> CONSISTENT and INCONSISTENT -> DISCREPANCY with empty differences"),
 ("K2-F-14", "comparator ignores ghost tests, extra fields, typo'd classes, duplicate keys", "PARTIAL", K, "R02-F27, MU08b", "ghost tests confirmed by source: resilience_tests.py:214-216 iterates expected keys only"),
 ("K2-F-15", "check_entry trusts the in-tree manifest", "REPRODUCED_INDEPENDENT", X + " X08", "R02-F33 (partial: noted ai_entry.json does not checksum itself)", ""),
 ("K2-F-16", "5 of 14 extended mutations escape", "REPRODUCED_KIMI_PROBE", K, "R02-F34 (separate battery, 9 of 18 escape)", "see MUTATION_CORRESPONDENCE.json; ids collide across batteries"),
 ("K2-F-17", "baseline_check rc 0 under matched tamper (U-04)", "CORRESPONDS_R02", K, "R02-F13, R02-F35", ""),
 ("K2-F-18", "selftest KeyError without register_map (U-03)", "CORRESPONDS_R02", K, "U-03 (R02 raw/u03_repro.log)", ""),
 ("K2-F-19", "no temporal semantics", "REPRODUCED_INDEPENDENT", X + " X09", None, "new to R02; a legitimate later commit and a tamper give identical verdict fields against the old pin"),
 ("K2-F-20", "pr50_probes prints, never compares", "CORRESPONDS_R02", K, "R02-F32", ""),
 ("K2-F-21", "expectations share the modification boundary", "REPRODUCED_INDEPENDENT (Kimi basis DERIVED; executed here)", X + " X10a-d", None,
  "planted reconstruct.py defect (keep first state) + matching corrections appended: harness rc 0, H-1 still true, check_entry rc 0, mutation_check rc 0; only git diff against the pinned commit detects it. For AR-03 and AR-12 determination the defect's output (UNIQUE) equals the original RESILIENCE-01 expectation that was later corrected; original-expectation mismatches change from 2 to 4, printed only, rc unaffected"),
 ("K2-F-22", "dead CA-01 branch in anchors.py", "REPRODUCED_INDEPENDENT (source reading)", "frozen anchors.py lines 145-147", "R02-F25", "contradicts the CA-01 part of R02-F25; see CORRECTIONS_TO_R02.json RC-01"),
]
dump("FINDING_CORRESPONDENCE.json", {"rule": "Each finding stays under its own id; correspondence is recorded, findings are not merged.",
 "frozen_target": "d7009efa285d16213b697de2a996ce2ed1de05ad",
 "kimi_findings": [{"kimi_id": a, "summary": b, "status": c, "evidence": d, "r02_correspondence": e, "note": f} for a, b, c, d, e, f in rows],
 "r02_findings_without_kimi_counterpart": {
  "R02-F01": "fallback hijack: '<no manifest>' fallback finds a foreign manifest and reads authentic bytes as CONTRADICTED",
  "R02-F03": "manifest anchor vs caller pin conflict not reported", "R02-F07": "unreadable vs absent manifest merged in notes",
  "R02-F09": "git absence merged with history absence", "R02-F10": "enclosing repository leaks in", "R02-F11": "CRLF checkout reads CONTRADICTED",
  "R02-F12": "verdict scope not stated", "R02-F16": "KeyError on undeclared variable", "R02-F18": "false grounding through non-terminal SUBJECT/ASSUMPTION/OPEN CONTRACT",
  "R02-F20": "OR paths unioned", "R02-F21": "KeyError on missing anchor", "R02-F22": "no reviewer node type", "R02-F23": "real map has no support_paths",
  "R02-F24": "SOUND fixtures restate axioms", "R02-F26": "CA-06 folds object identity", "R02-F28": "AR-10 tests constants", "R02-F29": "AR-09 label",
  "R02-F30": "missing 'dependency paths recoverable' measure", "R02-F31": "rc follows corrected expectations only", "R02-F36": "pin precedence route",
  "R02-F38": "SIMULATORS_PATH condition missing from summary", "R02-F40": "incorrect but admissible history reads CONSISTENT"},
 "summary_vs_finding_discrepancies_in_kimi": [
  {"id": "D-01", "kimi_statement": "L0 supported everywhere (REPORT.md section 7; ASSURANCE_LAYER_REGISTER.json)", "conflicting": "K2-F-04 (L0,L1,L3), K2-F-05 (L0,L3), K2-F-22 (L0) are tagged L0 and sit in capabilities marked L0 SUPPORTED; K2-F-18 (L0,L3) is in selftest.py, which is not one of the 8 listed capabilities", "state": "UNRESOLVED: L0 is named 'lexical_structural' but not defined in the package; the definition (Kimi work order KIMI-16) is needed. Explanation 2 (different capability boundary) is established for K2-F-18 only"},
  {"id": "D-02", "kimi_statement": "attestation 17: 'Underdetermination is reported honestly, never silently resolved'", "conflicting": "K2-F-11 and K2-F-12 (Kimi's own) and R02-F14 RS13", "state": "UNRESOLVED: may be scoped to the stock AR fixtures; not stated"},
  {"id": "D-03", "kimi_statement": "'122 Kimi probe cases in 7 suites'", "conflicting": "case records in the 7 logs: 36+9+9+32+13+15+5 = 119 (15 includes the MU-00 control)", "state": "UNRESOLVED: counting rule not stated; 3 cases unaccounted"},
  {"id": "D-04", "kimi_statement": "provenance four-field separation 'survives every corruption class tested (KB-01..KB-11)'", "conflicting": "R02-F01 (navigation event becomes an integrity verdict)", "state": "coverage difference, not contradiction: no Kimi case places a second manifest in the tree"}]})

dump("MUTATION_CORRESPONDENCE.json", {"rule": "Mapped by behaviour, never by id. Both batteries run the same RESILIENCE-01 harness as their detector, so agreement is not independent detection.",
 "kimi_battery": "14 mutations + control; 9 DETECTED, 5 ESCAPED; rerun by Perplexity on py3.14.8 and py3.12.15: identical (raw/kimi_rerun_comparison.log)",
 "r02_battery": "18 mutations + control; 9 DETECTED, 9 ESCAPED (R02 MUTATION_REGISTER.json)",
 "pairs": [
  ["Kimi MU-01 always-verify", "R02 MU01 always agree", "DETECTED / DETECTED"],
  ["Kimi MU-03 ignore-external-pins", "R02 MU02 ignore pins", "DETECTED / DETECTED"],
  ["Kimi MU-05 ignore-missing-fields", "R02 MU08b omit field + comparator skips absent", "ESCAPED / ESCAPED"],
  ["Kimi MU-06 suppress-circular", "R02 MU05 suppress circular", "DETECTED / DETECTED"],
  ["Kimi MU-07 shared-as-independent", "R02 MU06 shared counted independent", "DETECTED / DETECTED"],
  ["Kimi MU-08 discard-admissible-states", "R02 MU07 keep first state; R02 MU07c discard beyond second", "DETECTED / DETECTED; MU07c ESCAPED (fixtures never exceed 2 states)"],
  ["Kimi MU-10 expected-equals-observed", "R02 MU10 comparator replaces expected with observed", "ESCAPED / ESCAPED"],
  ["Kimi MU-11 remove-comparison-field", "R02 MU08 omit field", "DETECTED / DETECTED"],
  ["Kimi MU-12 alter-summary-count", "R02 MU12 summary zeroed", "ESCAPED / ESCAPED"],
  ["Kimi MU-14 suppress-closure", "R02 MU17 closure always consistent", "DETECTED / DETECTED"]],
 "kimi_only": {"MU-02 always-uncertain": "DETECTED", "MU-04 ignore-contradictory-evidence": "DETECTED", "MU-09 inflate-recovery-effort": "ESCAPED", "MU-13 drop-test-from-comparison": "ESCAPED"},
 "r02_only": {"MU03 ignore missing evidence": "ESCAPED", "MU09 skip execution report success": "ESCAPED", "MU11 suppress exceptions": "ESCAPED", "MU13 drop IN_TREE_ONLY flag": "ESCAPED", "MU14 rule always UNSOUND": "DETECTED", "MU16 search ignores want_anchor": "ESCAPED"},
 "union_of_escaping_behaviours": 11,
 "id_collisions": "Same id, different behaviour: MU-02..MU-09, MU-11, MU-13, MU-14 (Kimi) vs MU02..MU09, MU11, MU13, MU14 (R02). Same id and same behaviour only for MU-01/MU01, MU-10/MU10, MU-12/MU12.",
 "note": "Every escape and every detection is relative to the RESILIENCE-01 harness as detector; neither battery tests a second detector."})

dump("ASSESSMENT_CLAIM_CHECK.json", {"input": "PR #50 KIMI RESILIENCE-02 PRELIMINARY RECONCILIATION ASSESSMENT, supplied by the user in task 454d2f38 on 2026-12-01 (author not stated in the text)",
 "checks": [
  ["archive contains 54 entries", "CONFIRMED: 53 package files + 1 tarball; tarball identical to the unpacked directory", "raw/kimi_package_verification.log"],
  ["SHA-256 manifest", "CONFIRMED: 52/52 OK, no unlisted files, no missing files", "raw/kimi_package_verification.log"],
  ["frozen revision d7009ef", "CONFIRMED: matches Perplexity's independently resolved target", "R02 PROVENANCE.md"],
  ["22 findings", "CONFIRMED (FINDINGS_REGISTER.json has 22 entries)", "Kimi FINDINGS_REGISTER.json"],
  ["122 independent probe cases", "NOT REPRODUCED: 119 case records in the 7 logs", "raw/kimi_rerun_comparison.log; D-03"],
  ["anchor derivation 32/32", "CONFIRMED by rerun (py3.14.8 and py3.12.15)", "raw/kimi_probe_reruns/"],
  ["repository tests 230/230", "CONDITIONAL: 230/230 on Python 3.12.15 here; 227/230 on 3.14.8. Cause established: tools/fitness_bin_self_test.py:754 help text '60%' is an unescaped % that Python 3.14 argparse rejects when add_argument is called. Line introduced in e9fbfe9 (PR #19, 2026-10-14, on main). Same result at 79e775c", "raw/u09_*.log"],
  ["Python 3.12.12", "NOT VERIFIABLE here (self-reported); 3.12.15 used for the rerun", ""],
  ["14 mutation classes, 9 detected, 5 escape", "CONFIRMED by rerun on both Python versions", "raw/kimi_probe_reruns/kimi_mutation_extended_*.log"],
  ["D = 9/14, E = 5/14", "arithmetic correct; scope statement in the assessment is accurate", ""],
  ["1,352-file pre-existing tree", "CONFIRMED: git ls-tree -r at 79e775c lists 1352 files; 79e775c..d7009ef is 32 A + 1 M", "git objects"],
  ["178 verified, 177 unchanged, 1 append-only, 0 deletions", "CONFIRMED (also R02-F37)", "R02 raw/preservation_verify.log"],
  ["K2-F-16 comparator self-blinding", "CONFIRMED by Kimi probe rerun and by R02 MU10 (separate battery, same harness)", "MUTATION_CORRESPONDENCE.json"],
  ["section 7 L0 discrepancy", "PARTLY ESTABLISHED: see D-01", "FINDING_CORRESPONDENCE.json"],
  ["five references", "DOI metadata CONFIRMED (title, authors, year) via Crossref; full text NOT checked", "raw/doi_crossref_check.log"]],
 "protocol_items_AP_R01_to_AP_R09": "Not adopted or evaluated as protocol. Execution evidence bearing on them: AP-R01/AP-R03 X10, R02 MU10; AP-R05 X04/X05; AP-R06 X09; AP-R09 X01-X03, R02-F01. Bearing is not validation."})

dump("CORRECTIONS_TO_R02.json", {"rule": "Dated notes beside the RESILIENCE-02 record at 934a6b1; that record is not edited.", "notes": [
 {"id": "RC-01", "date": "2026-12-01", "target": "R02-F25 ('invalidation is special-cased by anchor id (CA-01, CA-03)')",
  "note": "The CA-01 branch (anchors.py:145) is identical to the else branch (line 147), so CA-01 is not behaviourally special-cased. Only CA-03 is (domain at line 144, axioms at line 146). Found through Kimi K2-F-22, confirmed by reading the frozen source. The author-dependence point stands for CA-03.", "source": "K2-F-22; frozen anchors.py lines 144-147"},
 {"id": "RC-02", "date": "2026-12-01", "target": "R02 UNRESOLVED_CONTINUITY UC-02 / COVERAGE_REGISTER 'U-09 at 79e775c NOT_TESTED'",
  "note": "Now tested: 3 failures at 79e775c on Python 3.14.8, 0 on 3.12.15. Cause: tools/fitness_bin_self_test.py:754 unescaped % in argparse help, introduced e9fbfe9 (2026-10-14, on main). U-09 predates PR #50 and depends on the Python version.", "source": "raw/u09_at_79e775c.log, raw/u09_py314_frozen_offline.log, raw/u09_py312_frozen.log"},
 {"id": "RC-03", "date": "2026-12-01", "target": "R02 REPORT attestation 13 and coverage lists",
  "note": "R02 did not test path traversal, duplicate JSON keys, empty support paths, the provenance CLI exit code, temporal applicability, or matched implementation+expectation change. These were not negative detections. Kimi's package and the X-probes here now cover them.", "source": "FINDING_CORRESPONDENCE.json"}]})
print("ok")
