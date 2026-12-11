# REVIEW PHASE 1 -- method-layer PR #50 (instrument-dispatch) at 9bdf54c

Reviewer: a fresh session, run 2026-11-30. I read WORK_ORDER.md and the code
only. I did not read README.md, samples/, DISPATCH_PROCEDURE.md, selftest.py,
correspondence.py's module docstring (lines 1-29 were skipped by an AST print)
or the PR description. I did read correspondence.py's function bodies, because
the order says to read the code. Those bodies hard-code some of the
implementer's judgements: `op_ri07_status_promotion` returns NO_CANDIDATE and
`op_ri03_split_crosswalk` / `op_ri04_consolidation` return UNTESTED_CANDIDATE.
So my reading of gaps 2-4 was not blind to the implementer's position on them.

## Setup (all findings)

- Worktrees: method-layer at `9bdf54c6bdf63141eb0d1882ddd0742242f4e6af`, and
  Simulators at `b40dfdee8ee70310c62b712d8c2dc5c172c3f30e`. `git rev-parse
  HEAD` confirmed both. `git status --short --ignored` was empty in both
  before and after every run, so nothing was written to either worktree. I
  set `sys.dont_write_bytecode` and `PYTHONDONTWRITEBYTECODE=1` so no
  `__pycache__` was created.
- Python 3.13.18. Stdlib only. No network.
- Tests are in `REVIEW_ROOT/tests/`:

  | file | sha256 |
  |---|---|
  | common.py | 1d78b3201214dc229823774c05fceb976c3f6ab3e81f67655cbb21ed8bbca921 |
  | t_gaps.py | 89e7e28e56f28ecc49a9e746dfb25010a49ef674e04d27a5fb67005c520587b8 |
  | t_extra.py | 1d4c972910561a35fb781e8a13b002c84f3d410b7d5f9b979aa74829c3353deb |
  | t_clock.py | b433cb6e01e155e391dba87721433f4a2715b0368ac4381f27c0a03e220da025 |

- Commands: `cd REVIEW_ROOT/tests && PYTHONDONTWRITEBYTECODE=1 python3
  t_gaps.py`, then the same for `t_extra.py` and `t_clock.py`. `common.py`
  sets `SIMULATORS_PATH=REVIEW_ROOT/Simulators-b40dfde`. Per-arm output is in
  `tests/out_gaps.json` and `tests/out_extra.json`.
- Each arm records execution success (`exec`: ran without an exception) apart
  from detection (`match`: observed equals what I wrote down in advance). An
  arm with `expect=None` is observational, with no prediction, so its match
  column is not meaningful.
- A refusal raised as an exception shows `exec=False` in the raw log. The
  tables below call that a detection where the refusal is the thing under
  test.
- File hashes at the frozen commit:

  | file | sha256 |
  |---|---|
  | instrument-dispatch/dispatcher.py | 0528ad3b9c5ac8c3b24d3b6963c62270310d302f52fc092fd6766090b5eecd0e |
  | instrument-dispatch/registry.py | ea208aebc6c1f50e554e41abd267bf84eb9071f103034f2f002875e2012656eb |
  | instrument-dispatch/envelope.py | cbf631ce7a9867f4e07291dc0e24a2197ba1ffe7a093f317b288013f0a158f01 |
  | instrument-dispatch/revalidation.py | 4af68aedd2d447929cb0e9ecb2ef7172710c586426e6b51f87c02f087f5451e4 |
  | instrument-dispatch/locate.py | 422ec21530d13437511ad53ddc452c15f1e5d4e3a804865982daac7ba64debc9 |
  | instrument-dispatch/correspondence.py | 3fe5641e5bd22aa2b319f12f07d4828b7e6309c5ddb61ae5a867bedb1bd7e93b |
  | instrument-dispatch/activation_index.json | acae4eecc39f20387bec41ecf1bffaa27d4a744016284f91a5d573d1e774dcb9 |
  | instrument-dispatch/WORK_ORDER.md | 8aaba1537aee1b856989a153377efdbbc58bc2fbf4e5262d9ae35943a95db94b |
  | Simulators effective-redundancy-audit/effective_redundancy.py | 6df8aeaa...c6d6f8 (= registry pin) |
  | Simulators labor-instrument/decompose.py | f2f33114b29ccf806492ddafa129e82353f9e18283284756559d04c973f51a45 |
  | Simulators category-weld/weld.py | e405ca7d8a291254f71622df04632d8e1cd07bbd52b1a8023712b6f540dd2290 |
  | Simulators loop-weight/loop_weight.py | (read and run; not routed) |
  | Simulators route-independence/tax_step.py | (read and run; not routed) |
  | Simulators TOOL_FINDER/finder.json | c85e55f9e0c636d1518c56c6a4041760c077d205e513417a13a4b90c6e999276 (= sha256_at_build in activation_index.json) |
  | method-layer premise-traceability/register_map.py | e6e48f5a...e0f6fc (= registry pin) |

  Every registry pin matches the file at b40dfde / 9bdf54c.

---

## Gap 1 -- RI-01: shared origin derived from records, or only declared?

P1-01. **The dispatcher only takes declarations; it does not derive shared
origin from records.**
- File: `registry.py` (`_ri01`) over `effective_redundancy.py` (`Channel`,
  `Case.n_eff`).
- Command: `t_gaps.py`, arms G1.
- Two sources carry the same citation record (`cites: ["doc-X"]`) and empty
  `shared_nodes`. The result is ESTABLISHED_ABSENT. A record-deriving
  instrument would return PRESENT.
- The negative arm (distinct records) gives ESTABLISHED_ABSENT.
- The control (declared shared node) gives PRESENT. So the probe can return
  PRESENT, and the not-derived result is a property of the instrument.
- `Channel` fields are `['name', 'survives_all_shared_nodes']`. There is no
  record input.
- Execution OK on all arms. Detection: the test separates the two cases.
- Note (2026-11-30): this agrees with what the code of `op_ri01_derive_from_records` asserts.

P1-02. **A record-deriving candidate exists in Simulators and is not routed:
`loop-weight/loop_weight.py`.**
- `_independence_classes` merges records that share a hop id (union-find over
  record contents). A shared hop gives 1 class (positive); disjoint hops give
  2 (negative).
- `calibration_c1` reports an asserted independence contradicted by a shared
  hop: 1 contradiction for a shared hop, 0 for disjoint hops.
- `any("loop-weight" in path for registry)` returns False.
- The hops are still declared per record, but shared origin is computed from
  overlapping records rather than set by a coder's boolean. That is closer to
  the RI-01 operation than `Channel`.
- Execution OK; detection OK both arms.
- Note: the gap is narrower than "nothing exists anywhere". A candidate exists
  outside the tested set.

P1-03. **Defect: the RI-01 adapter reports a false shared origin.**
- `_ri01` builds `Channel(id, not s.get("shared_nodes"))`. Any source with a
  non-empty node list counts as non-surviving.
- `Case.n_eff` then collapses all non-surviving channels into one, whatever
  the node names.
- Input: sources with nodes `["lab-K"]`, `["lab-Z"]` and `[]`, so no node is
  shared. Observed: PRESENT ("3 nominal sources carry 2 independent").
  Expected: ESTABLISHED_ABSENT.
- The adapter receives the node names and discards them. A one-line fix is
  available: group by node intersection.
- Execution OK; detection: false positive.

P1-04. **Absence state conflict.**
- When every source declares `shared_nodes: []`, `_ri01` returns
  ESTABLISHED_ABSENT.
- The envelope's own definition of ESTABLISHED_ABSENT is "looked, with an
  instrument able to see it". The same envelope's `operating_boundaries`
  says "an undeclared shared node is invisible".
- An instrument that cannot see the quantity is reporting established
  absence. That contradicts work order 4 (keep unknown and established
  absence apart).
- Command: `t_extra.py` X3, "ri01 'no collapse' state". Observed:
  `('ESTABLISHED_ABSENT', {'limits': [... invisible]})`.

## Gap 2 -- RI-07: anything refuse a PROPOSED item used as a premise?

P1-05. **Nothing in the dispatcher refuses a PROPOSED premise.**
- Across all ten registry entries, the union of clause fields and `requires`
  contains no status, provenance or tag field (G2 arm prints the full list).
- A PREMISE_PROMOTION whose layers carry `status: PROPOSED` returns
  EXECUTION_FAILED with `ValueError: unknown layer field(s): status`. The
  refusal comes from `register_map._check_keys` (line 101), which rejects any
  extra key.
- The negative arm (`status: OBSERVED`) fails identically.
- So this is not a status refusal. register_map cannot carry a status tag at
  all.
- The two arms do not separate. Detection of a PROPOSED-specific refusal: none.

P1-06. **A narrow candidate exists and is not routed:
`route-independence/tax_step.py`.**
- `tax_row(..., provenance="PROPOSED", status="REGISTERED")` raises
  TaxRowError ("REGISTERED requires OBSERVED provenance or a VERIFIED
  source"). That is the positive arm, a refusal.
- `provenance="OBSERVED"` is accepted (negative arm).
- Its scope is one row type, so it is a promotion refusal, not a general
  premise check. The dispatcher's NO_CANDIDATE position (in code) holds for
  the tested set, not for the tree.
- Note: one ecosystem precedent exists for status-gated promotion.

## Gap 3 -- quantity split across a reclassified boundary (decompose)

P1-07. **`labor-instrument/decompose.py` performs the operation and is not
routed.**
- Fixture: a two-vintage store, a span crossing the 2012 NAICS change, and
  the seed `InstrumentRegistry`.
- Ambiguous crosswalk `(20, 60)`: boundary band (20, 60), real change band
  (40, 80), ambiguous True, and `as_point` raises AmbiguousPoint.
- Unambiguous crosswalk `30`: point (30, 30), real change 70.0, ambiguous
  False.
- The two arms separate. Execution OK; detection OK.
- The dispatcher has no decompose entry (`False`). A BOUNDARY_TRANSFER event
  carrying a crosswalk activates only `ri03.declared_frame`, which never
  reads the crosswalk.
- Note: the instrument exists and works on synthetic input. Routing to it is
  the missing piece.

## Gap 4 -- distinct concepts consolidated under one term (category-weld)

P1-08. **`category-weld/weld.py` quantifies a consolidation that is already
declared. It does not detect an undeclared one. It is not routed.**
- Two declared components that diverge give `max_spread` 5.0. I predicted
  2.0, which was my own arithmetic slip: spread is a ratio of after/before
  ratios, 1/0.2. Detection still separates the arms.
- Components moving together give 1.0.
- A term with one declared component gives `max_spread` None. The weld must
  already be decomposed by an author before the tool sees it.
- The dispatcher has no weld entry. A TERM_RENAME event that merges two terms
  activates only `ri04.citation_transfer`, which checks referent drift of one
  term, not consolidation of two.
- `tools/check_term_collision.py` (finder: "same phrase two meanings") is a
  further candidate. I did not run it.
- Note: "detect" overstates what weld.py does. It measures declared
  components and does not discover welds.

## Gap 5 -- are routed instruments in TOOL_FINDER/finder.json?

P1-09. **Five of ten routed instruments have no finder entry, matched by repo
and path.**
- Absent: `ri01.effective_redundancy` (effective-redundancy-audit),
  `ri02.vintage_as_of` (labor-instrument), `ri04.citation_transfer`
  (term-drift-citation), `ri05.assumption_revalidation` and
  `ri05.dependent_review` (both local, new).
- Present: declared-frame, claim-record, register_map (x2) and sourced.
- Controls: a planted absent path returned False and `tools/sourced.py`
  returned True, so the matcher can return both values.
- Finder has 71 entries; sha256 matches the pinned `sha256_at_build`.

P1-10. **The index reports `null`, not `false`, for the missing five.**
- `build_index()` gives `finder_entry_found` = None for the five because
  their `finder_entry` is declared None. "No entry exists" therefore renders
  the same as "not checked".
- `activation_index.json` equals a fresh `build_index()` (True), so the
  committed file is not stale.
- Work order 6 asks to "add versioned activation metadata" to the canonical
  index. finder.json itself was not modified, and the metadata lives in a
  separate file in method-layer.

## Load-bearing extras

P1-11. **Adapter failures are isolated.**
- Of three instruments, the middle adapter raises. The others are EXECUTED;
  the failed one is EXECUTION_FAILED with finding None and outcome None.
- With no failing adapter, both run.
- `envelope.validate` refuses an outcome on a non-executed envelope.
- Detection OK.

P1-12. **Routing-layer failures are not isolated.**
- One registry entry with an unknown op `~=` makes `dispatch()` raise
  `ValueError: unknown op '~='`.
- An `in` clause with an int value raises `TypeError`.
- In both cases the whole record is lost, including instruments that would
  have run. `applicability()` is called outside the try block.
- This touches work order 3: "a routing failure must not silently alter an
  instrument's findings". The failure is not silent, but it is not isolated.

P1-13. **The payload is shared by reference and nothing stops an adapter
writing to it.**
- A synthetic adapter sets `payload["x"]="TAMPERED"`. The next instrument
  sees TAMPERED, and so does the caller's event after `dispatch()` returns.
- The real adapters did not mutate a real INHERITED_ASSUMPTION event (byte
  comparison True).
- The docstring says the dispatcher "has no write path to any input". That
  holds for the dispatcher's own code and is not enforced against adapters.

P1-14. **Native output: verbatim for some instruments, adapter-built for
others.**
- `ri04` native equals `Citation.transfers()` exactly, and `native_intact`
  is True.
- `native_intact` catches a post-wrap edit (False) and passes an untouched
  envelope (True), so the hash check can fail.
- For `ri01`, `ri02`, `ri06` and `ri07_sourced`, `native_output` is a dict
  the adapter assembled. The instrument's own return is an int, an
  Observation or a Layer object.
- For `ri05_clock`, non-JSON values and `findings` are `repr`'d. I could not
  trigger a findings-bearing clock (`t_clock.py`), so that branch is
  untested.
- "Native output carried unaltered" therefore holds strictly only where the
  instrument returns a JSON-able dict.

P1-15. **Several WP-B envelope fields are constant defaults.**
- I collected executed envelopes from three instruments (ri01, ri04, ri06).
- Each field took a single value: `evidence_basis` "UNMEASURED",
  `measurement_validity` `{"state":"UNKNOWN"}`, `revalidation_requirements`
  `[]`, `evidence_provenance` `{"gate":[],"items":[]}` and
  `unresolved_conditions` `[]`.
- ri06 knows the layer grade (`MEASURED_ABSENT` in one arm) but still writes
  `evidence_basis: "UNMEASURED"`. The dispatcher never passes `evidence=`,
  `evidence_basis=`, `measurement_validity=` or `revalidation=` to
  `E.wrap`.
- So the contract defines these fields and the dispatcher does not fill them.
- One consequence: every executed envelope claims an UNMEASURED evidence
  basis, which is false for measured layers.

P1-16. **The RI-06 adapter keeps the absence states apart in native output
and folds them in the finding.**
- With `asserted=absent`, the finding state is PRESENT (a discrepancy) for
  UNMEASURED, UNDERPOWERED, IMPOSED and MEASURED_DISCARDED.
- It is ESTABLISHED_ABSENT only for MEASURED_ABSENT.
- `native_output.layer_state` keeps the distinction (UNMEASURED /
  BELOW_DETECTION_FLOOR / EXCLUDED / EXCLUDED). That is defensible: the
  finding means "discrepancy", and the detail is preserved.
- Defect: `asserted="maybe"` on an UNMEASURED layer returns
  ESTABLISHED_ABSENT ("assertion matches layer grade"). An unvalidated input
  yields a clean result. It should be refused or reported UNKNOWN.

P1-17. **The recursion guard works.**
- An instrument re-emitting its own type is RECURSION_BLOCKED at depth 1.
- A two-instrument cycle T1->T2->T1 is blocked at depth 2.
- A follow-up of the same type lets a *different* instrument (b) run, while
  the emitter (a) is blocked. That is per-(instrument, type) as designed.
- A linear chain of eight distinct types executes depths 0-3, and depth 4
  reads DEPTH_LIMIT. The "MAX_DEPTH=3" name means four executing levels,
  because the check is `depth > MAX_DEPTH`.

P1-18. **Revalidation rules (work order 5).** These hold:
- Old with fresh measured in-bounds evidence gives APPLICABLE.
- Old with only stale in-bounds evidence gives REQUIRES_REVALIDATION, not
  INVALIDATED. Age alone never invalidates.
- No expiry conditions gives UNRESOLVED. Acceptance alone never retains.
- Crossed on measured evidence gives INVALIDATED.
- Crossed on UNMEASURED evidence, on no grade, or with an empty source gives
  REQUIRES_REVALIDATION.
- A merged "procurement" category is refused.
- An invalidation emits a dependent-review follow-up that runs.

Two defects:
- Crossed, measured evidence dated **2018-01-01**, before the 2022-06-01
  last verification, gives INVALIDATED. Evidence that the later verification
  superseded still invalidates. Freshness is checked only on the in-bounds
  branch.
- Evidence dated **2030**, after `as_of` 2022-08-01, gives INVALIDATED.
  Future-dated observations are not refused.

Both are on `revalidate()`'s crossed-and-measured branch, which is reached
before the freshness test.

P1-19. **Insufficient input and missing dependencies are reported.**
- A missing `frame_b` gives INSUFFICIENT_INPUT.
- With Simulators unreachable, the result is DEPENDENCY_NOT_PRESENT with
  version state NOT_PRESENT. Both are listed under applicable-unexecuted.

P1-20. **Some activation clauses are type-free.**
- `ri07.sourced_gate` (`payload.evidence` len>=1) and `ri05.claim_clock`
  (`payload.clock` exists) activate on any event type.
- An UNRELATED event carrying an `evidence` key ran sourced_gate.
  `evaluate(rec, [])` flagged it as unnecessary.
- So "unnecessary activation" is scored only against hand-authored labels.
  Nothing in the dispatcher detects missed or unnecessary activation on an
  unlabelled event. Work order 3 asks for detection of both.

## Phase-1 tally

- **Gaps:** 1 partly (no derivation in routed set; candidate exists),
  2 (no refusal in routed set; narrow candidate exists), 3 (candidate works,
  unrouted), 4 (candidate quantifies declared welds only, unrouted), 5 (5/10
  absent).
- **Defects found:** P1-03, P1-04, P1-12, P1-13, P1-15, P1-16 (garbage
  input), P1-18 (two), and P1-20 (scoring is label-only).
- **Held:** P1-11, P1-14 (partly), P1-17, P1-18 (main rules), P1-19.
