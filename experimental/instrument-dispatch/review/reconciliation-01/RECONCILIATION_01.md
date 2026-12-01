# PR50-RECONCILIATION-01 (first pass) -- 2026-11-30

Stage proposed in INTAKE_03 section 13. All three review packages (Perplexity,
Manus, Kimi) were frozen and landed before this pass. The target is unchanged:
method-layer 4d62424, Simulators b40dfde. No implementation file is modified.

## Who ran this, and what it can show

Reproduction by the IMPLEMENTER (Claude Opus 5.5), in an isolated worktree of
4d62424. The worktree read clean (`git status` empty) after the run. On the
independence dimensions this is the weakest possible check: same author and
same model as the code. It shows that the reported behaviour exists at the
frozen commit. It does not decide whether that behaviour is a defect; that is
the contract column. Kimi's 57 probes were not in its package, so Kimi
findings are reproduced from their written descriptions only.

`reproduce.py` states EXPECTED and OBSERVED for each probe. Run:

    SIMULATORS_PATH=<Simulators@b40dfde> python3 reproduce.py <4d62424>/experimental/instrument-dispatch

Probe limit: REC-11 reads REPRODUCED whenever revalidate() returns without
raising. A refusal would surface as PROBE_ERROR, not NOT_REPRODUCED, so that
probe cannot read NOT_REPRODUCED.

## Register: reproduced at 4d62424 (18 of 18 probed)

```
probe   reviewer IDs (original)                 observed at 4d62424                          class (proposed)
REC-01  P:F02  M:IR-01-F3                         unreachable baseline exits 0                 defect vs order; contract (CI) question
REC-02  P:F04                                     baseline side cannot find sibling Simulators; defect
                                                  2 cases SKIPPED although fix side can run
REC-03  P:F16                                     shared_nodes:null -> EXCLUDED (treated as     defect
                                                  declared-empty)
REC-04  P:F17                                     duplicate source id -> one group, PRESENT     defect
REC-05  K:F-06                                    bare string iterated per character ->         defect
                                                  'lab-K','lab-Z' grouped, PRESENT
REC-06  M:IR02-F1  M:IR-06-1  (P:F11 related)      malformed follow-up -> parent EXECUTION_FAILED defect
REC-07  P:F11                                     invalid adapter state -> native output lost    defect
REC-08  M:IR-05-F1                                ri07_join with a relation -> AttributeError    defect
                                                  (Relation.from_dict does not exist)
REC-09  P:F20  M:IR-04-F1                         last_verified 2030 > as_of 2025: no flag       defect
REC-10  M:IR-04-F1                                last_verified after cal_end: evidence older    defect
                                                  than last_verified counted fresh -> APPLICABLE
REC-11  M:IR-04-F2                                inverted calibration interval accepted         defect
REC-12  M:IR-07-F3                                NaN observation -> APPLICABLE                  defect (Python API scope)
REC-13  K:F-08                                    MEASURED_DISCARDED invalidates                 contract question
REC-14  K:F-11                                    duplicate registry id runs twice; evaluate()   defect
                                                  scores it 'correct'
REC-15  P:F30                                     item missing the key counts as distinct value  defect (latent; no
                                                                                                registered user)
REC-16  P:F25  M:IR-05-F3  M:IR-07-F4  K:F-10       REQUIRES_REVALIDATION with empty                defect
                                                  revalidation_requirements; provenance empty
REC-17  P:F37                                     undeclared operating_boundaries -> UNKNOWN     defect (same shape as
                                                                                                P1-15 evidence_basis)
REC-18  M:IR02-F2                                 failed execution may carry an absence finding  contract question
```

## Accepted without a probe (implementer agrees on reading)

- P:F05 (and Manus' reproduction qualification). CLEAN means the old wrong
  output is gone. It does not mean the expected output was established.
  `baseline_check` overstates "9 of 9 CORRECTED".
- P:F24, M:IR-05-F2, K:F-09. Four adapters (ri01, ri02, ri06,
  ri07_sourced) assemble their own representation and store it under
  `native_output`.
- K:F-03, M:IR-06-3, P:F27. These name the contract wording (MAX_DEPTH
  counts levels 0-3) and routing scoring that counts non-execution as correct.

## Not yet reproduced here (open; no verdict)

```
P:F03 F06 F08 F09 F12 F13 F15 F21 F23 F26 F28 F29 F31 F33 F35 F36   F22 (proposed expansion)
M:IR-03-F1 IR-04-Q1..Q3 IR-05-F4 IR-06-2 IR-06-4 IR-07-F1 IR-07-F2 IR-07-F5
K:F-04 F-12 F-13 (+ unmeasured list)
```

Most of these are contract questions: an identity contract for node names,
evidence grade versus demonstrated support, what EXCLUDED means, and how
routing completeness is measured. M:IR-07-F2 (an invalid clock instant
yielding ESTABLISHED_ABSENT) and P:F21 (imprecise dates terminating
execution) are reproducible defect claims that are not yet probed.

## Correspondence notes

- REC-16 is one code path (`dispatcher` never passes `evidence=` or
  `revalidation=` to `E.wrap`). It sits under four reviewer IDs across three
  reviewers.
- REC-03, REC-04 and REC-05 are three different input-integrity gaps in the
  same `_ri01` adapter. Each reviewer found a different one, and none found
  all three.
- REC-06, REC-07 and M:IR-06-1 share one structure: anything raised after the
  parent envelope is built (follow-up dispatch, finding validation) is caught
  by the parent's own `except` and erases a completed result.
- A finding missing from one reviewer's package does not mean that reviewer
  tested it and rejected it.

## Before any correction

Per INTAKE_03 section 13, each corrective fixture must reproduce the defect on
4d62424 AND establish the expected output, with must-accept controls for
unaffected behaviour. Contract questions are settled by written contract
reasoning against the work order before any code changes, not by this register.
Where the evidence cannot decide one, it branches into separate options rather
than being picked. decompose, loop-weight and tax_step stay
outside this boundary.

## Dated corrections (2026-12-01, owner note; original text above unchanged)

- "Each reviewer found a different one, and none found all three" is wrong.
  Perplexity found two (F16 = REC-03, F17 = REC-04), Kimi found one (F-06 =
  REC-05), and Manus found none of the three. Raised by Perplexity diligence-01
  section 3, with GPT, Kimi and Manus concurring.
- P:F21 is listed above as a "reproducible defect claim". The reviewer's own
  Phase 1 classes it as a methodological contract question, and that class is
  restored. Its effect is that the ri05 envelope becomes EXECUTION_FAILED; the
  dispatch as a whole does not stop. It is now register entry C-07.

## Errata (2026-12-01, from the reciprocal investigation; original text above unchanged)

Sources: reciprocal-investigation-01/ (Kimi K3 record + rv_*.py, Manus
INVESTIGATION_RESULT + evidence zip, GPT RECIPROCAL_INTAKE and RECONCILIATION_REVIEW).

```
E-01 counting      the 18 entries are 15 active defect-labelled + 1 latent (REC-15) +
                   2 contract questions (REC-13, REC-18); REC-01 also carries an
                   open contract qualification (register C-01). These are register
                   entries, not counts of root causes.                     raised: GPT, Kimi, Manus
E-02 attribution   REC-03/04 = Perplexity, REC-05 = Kimi; Manus found none of the
                   three. The complementary cluster spans two reviewers.    (also in dated corrections)
E-03 REC-16        "dispatch never passes evidence= / revalidation=" is half wrong.
                   evidence_provenance is empty because the dispatcher never passes
                   evidence=. revalidation_requirements is empty because no adapter
                   returns that field; the dispatcher DOES forward it (added in
                   4d62424). Two mechanisms, not one code path.            raised: Manus; Kimi self-corrected
E-04 REC-06/07     "one structure" is too coarse. REC-06: an accepted parent
                   envelope is built, then lost during follow-up. REC-07: native
                   output exists but validation fails before an envelope is built.
                   Shared except-handler, two execution stages.            raised: Manus
E-05 RI-01 cluster REC-03/04/05 share a location, not a root cause: declaration
                   recognition / identity keying / sequence interpretation.  raised: GPT, Manus
E-06 unprobed      M:IR-07-F2 (invalid clock instant -> ESTABLISHED_ABSENT) and
                   P:F21 (year-only date -> ri05 EXECUTION_FAILED) are reproduced by
                   Kimi and Manus. IR-07-F2 is an observability violation. F21 stays
                   a contract question (register C-07).                     raised: Kimi, Manus
E-07 REC-02        Manus first reproduced 17/18; its own SIMULATORS_PATH restriction
                   hid REC-02. With the restriction removed: 18/18, both stages kept.
                   An environment workaround is not a correction.           raised: Manus
E-08 REC-12        NaN acceptance also reaches the CLI boundary, not only the
                   Python API.                                               raised: Kimi
```
