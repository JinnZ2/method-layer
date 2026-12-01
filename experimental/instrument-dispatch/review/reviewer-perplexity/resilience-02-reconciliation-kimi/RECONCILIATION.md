# RESILIENCE-02 reconciliation: Perplexity × Kimi

Status: PROPOSED reviewer record. Perplexity, 2026-12-01. HOLD MERGE. CC0.
Frozen target: d7009efa285d16213b697de2a996ce2ed1de05ad (both reviewers).
Inputs:
- Kimi's RESILIENCE-02 package: zip sha256 cf389ba05a3375c074d36c2537c6deab0e34fb57bd41f844a07e725c9eb441ec.
- Perplexity's RESILIENCE-02 record: commit 934a6b1557fafc63eb35e845c9e5a625fa9d8e3f.
- The preliminary reconciliation assessment the user supplied (no author stated).

This record does not establish that PR #50 is correct or that either reviewer is right. It also does not establish anything about other substrates. Reviewer agreement is not treated as evidence of correctness. No defect is repaired, and neither package is edited.

## Exposure and order

- Perplexity's RESILIENCE-02 was committed at 2026-12-01T15:06:54Z.
- Kimi's package was opened at 15:26:35Z, after that commit.
- Kimi's registers record 15:01:23Z (self-reported), which is before 934a6b1 existed.
- Kimi's Phase 3 read RESILIENCE-01, not Perplexity's RESILIENCE-02.

As far as the records show, the two RESILIENCE-02 packages were produced without either seeing the other. Both were exposed to the same RESILIENCE-01 record, the same instrument docstrings and the same harness, so their agreements share those dependencies. Both mutation batteries use the RESILIENCE-01 harness as the detector.

## Package verification

- The zip holds 54 entries: 53 package files plus a tarball that is identical to the unpacked directory.
- Kimi's SHA256SUMS: 52 of 52 entries verify, with no unlisted or missing files.
- The frozen target matches mine.

## Re-execution of Kimi's probes

I ran all 7 of Kimi's suites offline against my own d7009ef worktree, under Python 3.14.8 and Python 3.12.15. After normalising temp paths, every log matches Kimi's raw log exactly. The only raw difference is one timing note (0.09 s vs 0.10 s).

- The logs hold 119 case records. Kimi reports 122 (D-03, unresolved).
- 32 of 32 anchor cases match.
- 9 of 14 mutations are detected and 5 escape.

These are reruns of Kimi's own code. Reproducing them shows the code is deterministic across these environments. It does not independently confirm the claims the code makes.

## Independent reproduction (my own probes, no Kimi code)

probes/k2_reconcile_probes.py: 14 cases. Expectations were hashed before the first run (raw/k2_expectations.sha256). All 14 match on both Python versions.

- K2-F-01: the provenance CLI exits 0 while it prints CONTRADICTED.
- K2-F-03: manifest entries escape files_root through "../", through an absolute path, and through a symlink. All three read AGREE. Kimi could not test symlinks; they are tested here.
- K2-F-04: with a duplicate manifest key, the verdict depends on key order: wrong-then-right reads AGREE, right-then-wrong reads DISAGREE. A duplicate AR-12 block in ar_expected.json passes with rc 0.
- K2-F-10: an empty support path counts as one of 2 independent paths.
- K2-F-15: a file altered together with its ai_entry.json checksum gives 0 navigation problems and rc 0.
- K2-F-19: against the old pin, a legitimate later commit and a tamper give identical verdict fields (CONTRADICTED).
- K2-F-21 was DERIVED in Kimi's record and is now executed. I planted a defect in reconstruct.py (keep only the first admissible state, the same class as Kimi's MU-08 and my MU07) and appended matching corrections. With both in place:
  - resilience_tests gives rc 0 with 0 corrected mismatches, and H-1 stays true.
  - check_entry gives rc 0, and mutation_check gives rc 0.
  - Only git diff against the pinned commit detects the change.
  - For AR-03 and AR-12, the defect outputs UNIQUE, which is the original RESILIENCE-01 expectation that was later corrected.
- K2-F-22: from the source, the CA-01 branch in anchors.py duplicates the else branch. This corrects the CA-01 part of my R02-F25 (CORRECTIONS_TO_R02.json RC-01).

## Correspondence

- 12 Kimi findings match behaviour that my RESILIENCE-02 had already found: F-02, F-05, F-06, F-07, F-08, F-11, F-12, F-13, F-17, F-18, F-20, and F-09 in part.
- 8 were new to me and are reproduced here: F-01, F-03, F-04, F-10, F-15, F-19, F-21, F-22.
- F-14 and F-16 are partial matches.
- 22 of my findings have no Kimi counterpart. The most consequential is R02-F01: the fallback picks up a foreign manifest, so a navigation event becomes an integrity verdict.

Full map: FINDING_CORRESPONDENCE.json. The ids are kept separate and nothing is merged.

## Mutations

Mapped by behaviour (MUTATION_CORRESPONDENCE.json):
- 10 behaviours were tested in both batteries, and the outcomes agree except at one fixture boundary. My MU07c (drop states beyond the second) escapes because no fixture has more than 2 states.
- Across both batteries, 11 distinct escaping behaviours.
- Ids collide. For example, Kimi's MU-05 and my MU05 are different mutations.

## U-09

U-09 is resolved by test. tools/fitness_bin_self_test.py:754 has an unescaped "%" in an argparse help string ("40/50/60% pairwise-distance readings"). Python 3.14 rejects it when add_argument is called; Python 3.12 does not check it there.

- At d7009ef and at 79e775c: 3 failures on 3.14.8, 0 failures on 3.12.15.
- The line was introduced in e9fbfe9 (PR #19, 2026-10-14, on main).

So Kimi's "version-dependent" reading and RESILIENCE-01's "predates" reading are both confirmed. It is not a PR #50 defect.

## Discrepancies (preserved, not settled)

- D-01, L0: Kimi reports "L0 supported everywhere". Yet K2-F-04, F-05 and F-22 are tagged L0 within capabilities marked L0 SUPPORTED. K2-F-18 is in selftest.py, which is outside the 8 listed capabilities, so explanation 2 from the assessment (a different capability boundary) holds for that finding only. The package names L0 "lexical_structural" but never defines it. The definition (Kimi work order KIMI-16) is needed. Unresolved.
- D-02: Kimi attestation 17 ("never silently resolved") is broader than its own K2-F-11 and F-12, and than my R02-F14 case RS13. Unresolved.
- D-03: 122 reported cases vs 119 found in the logs. Unresolved.
- D-04: Kimi's statement that the four provenance fields survive "every corruption class tested" sits beside my R02-F01. This is a coverage difference, not a contradiction.

## The preliminary assessment's claims

Checked item by item in ASSESSMENT_CLAIM_CHECK.json.
- Confirmed: 54 entries, the manifest, the target, 22 findings, 32/32, 9/14 and 5/14, 1352 files, 178/177/1/0, and the five DOIs (metadata only).
- Conditional: 230/230 holds on Python 3.12 only.
- Not reproduced: 122 cases.
- Not verifiable: Python 3.12.12.

The AP-R01..AP-R09 protocol items are not adopted or evaluated. The execution evidence that bears on them is listed there.

## What remains

- Kimi's L0 definition and its counting rule for the 122 cases.
- A detector other than the RESILIENCE-01 harness, for both mutation batteries.
- The Manus package, opened only after this record.
- Settling or refusing C-02, C-05, C-08 and C-12, plus my CQ-01..CQ-07.
- Corrections made in a separate revision, then a re-run of both reviewers' probes.
- Full-text checks of the references.
