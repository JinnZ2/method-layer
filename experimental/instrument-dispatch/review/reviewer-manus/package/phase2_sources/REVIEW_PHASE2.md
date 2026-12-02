# REVIEW PHASE 2 -- comparison with the implementer's report

**REVIEW_PHASE1.md sha256: `6ee299a7b713975e50a7d844007f2aa97920b00ddb928e816da8d91c85a385e2`**
That hash was computed before README.md, samples/ or selftest.py were opened,
at 2026-12-01T01:19:20Z (UTC; 2026-11-30 local). Phase 1 has not been edited
since.

Read for this phase:
- README.md (sha256 7427967078c0f29789b12fad3ad42655f4c86994e546c6260a737d6453df81c3),
  sections 1 and 8, plus section 2 and the section 7 count, read in passing.
- samples/: `correspondence.sample.txt` (d64b7645...), `selftest.sample.txt`
  (c66384e1...) and `dispatch_syn10.sample.json` (92a53db4...).
- selftest.py (cdf598a2...).
- DISPATCH_PROCEDURE.md, grepped once to check a claim.

The implementer's selftest was re-run with `python3 -B` so no bytecode was
written:
- With Simulators reachable: `exec 70 / detect 19 / skipped 0 / failed 0`,
  which matches the sample.
- With `SIMULATORS_PATH=/nonexistent`: `exec 56 / detect 13 / skipped 11 /
  failed 0`.
- Both worktrees were still clean afterwards.

## Agreements

| # | Implementer says | My finding | Basis |
|---|---|---|---|
| A1 | RI-01: deriving shared origin from records is unbuilt (README section 1 row 2, section 8) | Agree for the routed set | P1-01: identical citation records with no declaration read ESTABLISHED_ABSENT |
| A2 | RI-07: PROPOSED-as-premise is NOT_COVERED in the tested set | Agree for the routed set | P1-05: no clause or requirement reads a status field |
| A3 | decompose is a located candidate, not adapted | Agree, and stronger | P1-07: it runs and separates ambiguous from unambiguous splits; only the routing is missing |
| A4 | category-weld is a located candidate, not adapted | Agree, with a qualifier (see D5) | P1-08 |
| A5 | Some routed instruments have no finder entry | Agree on the fact (count differs, D6) | P1-09 |
| A6 | Adapter failure gives EXECUTION_FAILED with no finding and no outcome, and siblings run | Agree | P1-11 |
| A7 | Recursion is blocked per instrument per event type, depth-capped | Agree | P1-17: self-loop and a 2-cycle are blocked; a linear chain stops at DEPTH_LIMIT |
| A8 | Revalidation: age alone never invalidates; acceptance alone gives UNRESOLVED; crossed-unmeasured gives REQUIRES_REVALIDATION; merged procurement is refused; invalidation emits the dependent follow-up | Agree on every arm I ran | P1-18, main rules |
| A9 | Insufficient input and missing dependency are reported as applicable-unexecuted with a reason | Agree | P1-19 |
| A10 | Missed or unnecessary activation is detectable only against a labelled expectation (section 8) | Agree. I reached it independently. | P1-20 |
| A11 | The native tamper check works | Agree | P1-14: `native_intact` False after an edit, True when untouched |
| A12 | `activation_index.json` equals the `--index` render, and every registry pin matches its file | Agree | Phase 1 setup; P1-10 |

## Differences

**D1. Routing failure isolation is narrower than claimed.**
- README section 7 lists "routing failure isolation" as covered. The selftest
  covers it only as an adapter that raises.
- A malformed activation clause (unknown op, or an `in` with a non-container)
  raises out of `dispatch()` and loses the whole record (P1-12).
- `applicability()` runs outside the try block.

**D2. "No write path" holds for files, not for inputs.**
- Selftest section 13 checks for write-mode `open` only.
- Nothing stops an adapter mutating the shared payload. The next instrument
  and the caller then see the mutation (P1-13).
- The real adapters do not do this today.

**D3. A false positive in the RI-01 adapter that the fixtures cannot reveal.**
- `syn-01-lineage` uses one shared node name, so it passes.
- With distinct declared nodes (`lab-K`, `lab-Z`) the adapter reports a
  shared origin (P1-03). `Case.n_eff` lumps every non-surviving channel into
  one, and the adapter throws the node names away.

**D4. Absence states are less separated than the envelope documentation
claims.**
- The README says "five absence states + PRESENT", and the selftest checks
  the five constants are distinct. My tests found four problems.
- ri01 reports ESTABLISHED_ABSENT while its own stated limit says undeclared
  shared nodes are invisible (P1-04).
- `evidence_basis`, `measurement_validity`, `revalidation_requirements` and
  `evidence_provenance` are constant defaults in every executed envelope I
  produced. `evidence_basis` is "UNMEASURED" even on a MEASURED_ABSENT layer
  (P1-15).
- ri06 returns ESTABLISHED_ABSENT for an unvalidated `asserted="maybe"`
  (P1-16).
- The constants are distinct; the states written into envelopes are not
  always correct.

**D5. "Detect distinct concepts consolidated" is not what category-weld does.**
- The README calls weld the candidate for consolidation detection.
- It measures divergence among components an author has already declared. A
  single-component term returns None (P1-08).
- So adapting it would not detect undeclared consolidation.

**D6. The finder-gap count is four in the README, five in my count.**
- The README names effective-redundancy, the vintage store, citation and "the
  revalidation module".
- `ri05.dependent_review` (registry.py) is a fifth routed entry with no
  finder entry (P1-09).
- The selftest check "every named finder entry exists" uses
  `is not False`, so a declared-None entry passes. That check cannot fail
  for the missing five (P1-10).

**D7. Revalidation freshness: the README claim is too broad.**
- The README says "past the calibration interval only an observation dated
  after it counts as fresh". That holds on the in-bounds branch only.
- A crossed, measured observation invalidates even when dated before the
  last verification, or after `as_of` (P1-18, two defects).
- The selftest has no arm for either case.

**D8. The RI-01 and RI-07 gaps are narrower than "no instrument" anywhere.**
- The README says "RI-07 ... has no instrument". Its section 1 note limits
  NOT_COVERED to the named tool, but section 8 does not.
- `route-independence/tax_step.py` refuses a PROPOSED row being REGISTERED
  (P1-06). It is narrow, one row type, but it is a status-gated promotion
  refusal.
- For RI-01, `loop-weight/loop_weight.py` merges sources sharing a hop id in
  their records, and reports an asserted independence that its records
  contradict (P1-02).
- Neither is in the tested set.

**D9. Native output is verbatim only for some instruments.**
- The README says the native output is "carried whole", and section 7 says
  "native output intact".
- That intact check is integrity after wrapping, not equality with the
  instrument's return.
- For ri01, ri02, ri06 and ri07_sourced, `native_output` is a dict the
  adapter built. For ri05_clock, non-JSON values are `repr`'d. Only ri04 was
  verified equal to the raw return (P1-14).

**D10. A claim not supported: the finding-state mappings are not printed in
the procedure.**
- The registry docstring says "every mapping is printed in
  DISPATCH_PROCEDURE.md so it can be disagreed with", and README section 3-5
  repeats it.
- `grep` of DISPATCH_PROCEDURE.md finds no verdict-to-finding-state table.
  Each entry prints the vocabulary name and "carried verbatim, not mapped to
  a shared scale".
- The mappings exist only in `registry.py` code.

**D11. Depth semantics, minor.**
- `MAX_DEPTH=3` lets four levels execute (depths 0-3), because the check is
  `depth > MAX_DEPTH` (P1-17).
- The selftest's "stopped within MAX_DEPTH" is measured on a self-loop that
  stops at depth 1 by the recursion guard, so it does not exercise the depth
  cap.

## Claimed by the implementer and not tested by me

- **U1.** Matrix rows I did not re-run as two-arm tests: RI-02 as-of retrieval;
  RI-02 mixed-vintage adapter; RI-02/05 claim-record clock expiry; RI-03
  declared-frame and register_map range/measurand blocks; RI-06 Blank
  states; RI-07 unlicensed join and sourced.gate. RI-04 referent drift I
  touched only through dispatch.
- **U2.** The per-instrument rollup "all seven PARTIALLY_COVERED", and the
  README's statement that this corrects the earlier inventory.
- **U3.** `find.py` word search and `find.py --event`.
- **U4.** "Parses under 3.9". I ran only 3.13.
- **U5.** The method-layer CI test `tests/test_instrument_dispatch.py`. I did
  not read or run it.
- **U6.** The claim-record clock extension inside `revalidate()` (selftest
  section 10). I could not produce a findings-bearing clock to test the
  `repr` path either.
- **U7.** The change manifest's statement that no existing file in method-layer,
  Simulators or study-aperture is modified. I did not diff against the
  parent commit.

## Not in either report

- I did not run `tools/check_term_collision.py`, a further consolidation
  candidate.
- Neither party tested routing on a real (non-synthetic) event. Every fixture,
  mine included, is constructed.

## Independence statement

- What this setup gives: I am a fresh session with no access to the
  implementing conversation or its transcripts. I wrote and hashed Phase 1
  before reading the implementer's README, samples and selftest. My tests are
  my own constructions, in a separate directory, and they found defects the
  implementer's fixtures do not reach (D1-D3, D7).
- What it does not give:
  - I am the same model family as the implementer, from the same builder, so
    shared blind spots are likely and would not show up as disagreement.
  - I read the same work order. I also read correspondence.py's function
    bodies in Phase 1, and they encode the implementer's positions on gaps
    2-4 (NO_CANDIDATE, UNTESTED_CANDIDATE). So Phase 1 was not blind on
    those three.
  - The implementer chose the frozen commit and wrote this review order's gap
    list. The five gaps I was pointed at are the ones the implementer already
    listed as open, so agreement there (A1-A4) is close to guaranteed and is
    weak evidence.
  - The places where we differ are the more informative result.
  - Agreement between us is weaker evidence than agreement with a reviewer
    built differently (another model family, or a human domain reviewer).

Stdlib only; no network. Neither worktree or repository was modified, merged
or pushed.
