Status: v0, co-authored (Claude Opus 5.5 with Kavik), 2026-11-30. Built to the revised work order `WORK_ORDER.md` (landed verbatim, sha256 8aaba153...db94b). Implemented: tested correspondence matrix, event dispatcher, shared output envelope, assumption revalidation, activation index + finder query CLI, synthetic fixtures. Reviewed once (same-model fresh session, `review/`, 2026-11-30); 9 defects corrected, each shown failing on the frozen baseline 9bdf54c before passing (`baseline_check.py`). NOT established: any finding about real research (all fixtures CONSTRUCTED); a review by a differently built reviewer (owed before merge).

# instrument-dispatch

Routes structured research events to instruments that ALREADY EXIST, wraps their output in one envelope without replacing it, and adds the one operation the inventory found missing: condition-triggered assumption expiry. No instrument is copied. Each is imported from its own repository and pinned by sha256 (Simulators main `b40dfde`, method-layer main `6dfb106`).

```
event --> dispatcher.applicability (declarative clauses, all must hold)
            |-- NOT_APPLICABLE (failing clause named)
            |-- NOT_EXECUTED: INSUFFICIENT_INPUT | DEPENDENCY_NOT_PRESENT | NO_ADAPTER
            |                 | RECURSION_BLOCKED | DEPTH_LIMIT     (reported, never silent)
            |-- EXECUTED -> envelope{finding state, native verdict verbatim, native output + sha256}
            |-- EXECUTION_FAILED -> envelope with NO finding and NO outcome; siblings untouched
            '-- follow-up events (e.g. ASSUMPTION_INVALIDATED) -> recursive dispatch, chain-guarded
```

## 1. Correspondence matrix (tested)

`python3 correspondence.py`. Each proposed instrument split into operations from its definition; each operation run against the named tool on a two-arm synthetic input (known-positive, known-negative). `exec_ok` and `detect_ok` recorded apart.

```
RI   operation (abridged)                               tested against          before        after this build
01   collapse shared-origin sources                     effective-redundancy    COVERED
01   derive shared origin FROM records                  Channel (coder bool)    NOT_COVERED   (still open; candidate below)
02   value current as of a date                         VintageStore.as_of      COVERED
02   mixed vintages inside one calculation              VintageStore            NOT_COVERED   COVERED (adapter)
02   claim expiry from time terms                       claim-record clock      COVERED
03   differing declared boundaries                      declared-frame compare  COVERED
03   differing range / measurand                        register_map can_join   COVERED
03   quantity across reclassified boundary (split)      decompose (candidate)   NOT_TESTED
04   referent changed between measurement and use       Citation.transfers      COVERED
04   distinct concepts consolidated under one term      category-weld (cand.)   NOT_TESTED
05   expiry on time terms                               claim-record clock      COVERED
05   expiry on a measured condition crossing            claim-record clock      NOT_COVERED   COVERED (revalidation)
05   purchasing / procurement / completion apart        (none located)          NOT_COVERED   COVERED (revalidation)
06   unmeasured vs measured-absent                      register_map Grade      COVERED
06   exists-unmeasured vs measured-nothing per cell     register_map Blank      COVERED
06   capability claim resting on documentation          register_map            NOT_COVERED   COVERED (adapter)
07   join between measurands with no declared relation  register_map can_join   COVERED
07   value entering scoring without its source          sourced.gate            COVERED
07   PROPOSED item used as a premise                    (none routed)           NOT_COVERED   (still open; candidate below)

per proposed instrument, before this build: all seven PARTIALLY_COVERED
```

Candidates the review found outside the routed set (P1-02, gap 2), not yet routed: `Simulators/loop-weight` derives independence classes from shared hop ids in records (RI-01); `Simulators/route-independence/tax_step.py` refuses promoting a PROPOSED row, for one row type only (RI-07). Section 8's earlier "RI-07 has no instrument" was wrong.

**This corrects my own inventory.** It said six of seven had strong overlap. Tested, every one of the seven is partial: the existing tools carry the core check and lack one operation each. NOT_COVERED is relative to the tool named in its row, not a claim that nothing anywhere does it.

## 2. Architecture (confirmed)

- Canonical index: `Simulators/TOOL_FINDER/finder.json` (sha256 c85e55f9...9276). Read in place, not edited here.
- Activation metadata: `activation_index.json`, generated (`dispatcher.py --index`), one row per routed instrument, carrying the finder entry it maps to and whether that entry exists. Five routed instruments (effective-redundancy, vintage store, citation, the revalidation module, the dependent-review lister) have NO finder entry -- the README said four until the review counted five; that is listed as a gap, not added to the finder without review.
- AI-readable procedure for models without execution: `DISPATCH_PROCEDURE.md`, generated (`dispatcher.py --procedure`), asserted equal to the render.
- Search CLI gap (finder's own posted gap): `find.py WORD...` searches the finder; `find.py --event EV.json` lists applicable instruments WITHOUT running them. Same clause evaluator as the dispatcher, so discovery and routing cannot disagree.
- Placement in method-layer/experimental is provisional, as the order says. The instruments stay in their home repos.

## 3-5. Modules

```
dispatcher.py    Work Package A   routing, execution records, recursion guard, evaluate()
envelope.py      Work Package B   shared envelope; five absence states + PRESENT; native verdict
                                  verbatim (no common scale); native output + sha256
revalidation.py  Work Package C   condition-triggered expiry; extends claim-record derive_clock
                                  (time axis) and register_map Grade (evidence axis)
registry.py      instruments as data + thin adapters (verdict -> finding state, printed in the
                 procedure so each mapping can be disagreed with)
locate.py        resolves and version-pins canonical files; NOT_PRESENT is a state
correspondence.py  deliverable 1      find.py  index query      fixtures.py  synthetic events
```

Revalidation rules, enforced and tested: age alone never yields INVALIDATED_BY_EVIDENCE; acceptance alone never yields APPLICABLE (no expiry condition declared -> UNRESOLVED); a crossing on unmeasured evidence is REQUIRES_REVALIDATION, not INVALIDATED; past the calibration interval only an observation dated after it counts as fresh. Procurement is three separate categories (`economic_purchasing_authority`, `physical_industrial_capacity`, `functional_completion`); a merged `procurement` category is refused and `procurement_axes()` returns the three side by side with no combined key.

## 7. Validation

`python3 selftest.py` (also run by `tests/test_instrument_dispatch.py`). Execution checks and detection checks are counted apart. With Simulators reachable: 71 exec + 21 detect, 0 failed (was 70 + 19 before the corrections). Without it (method-layer CI): Simulators-backed checks skip and the skip count prints; 0 failed. Covered: correct / missed / unnecessary activation (missed and unnecessary shown detectable on a deliberately mis-built registry), multiple triggers, insufficient input, changed-but-still-valid, changed-and-invalidated with follow-up to dependents, envelope fidelity, native tamper detection, routing failure isolation, recursion prevention, no write-mode `open` in any routing module.

One defect in my own test, found by running: the clock-extension check used a shelf life that had not yet expired at the test date, so it failed for the wrong reason; corrected (coupling 1.0, shelf life 3 years).

## 8. Remaining gaps and blind spots

- RI-01 shared origin is coder-declared; deriving it from records is unrouted (candidate: loop-weight).
- RI-07 status promotion is unrouted (candidate: route-independence/tax_step, one row type).
- labor-instrument/decompose runs and separates ambiguous from unambiguous splits (review gap 3); only routing is missing.
- category-weld measures welds an author already declared; it cannot DETECT an undeclared consolidation, so adapting it would not close RI-04's second operation (review gap 4).
- Activation is scored only against hand labels: a type-free clause (sourced_gate, claim_clock) runs on any event carrying the field, and nothing detects missed or unnecessary activation on an unlabelled event (review P1-20). Open.
- Native output is verbatim only where the instrument returns a JSON-able dict; for ri01, ri02, ri06, ri07_sourced it is adapter-assembled (review P1-14). Open, stated.
- Adapter finding-state mappings and `absence_observable` declarations are one author's reading; printed in the procedure, not validated by a second reader.
- Revalidation expiry conditions are declared by the record author; a wrong threshold passes.
- Five routed instruments lack finder entries.
- Software success is not methodological validation: the corrective cases were written by the implementing session, after reading the review.

## 8a. Independent review and corrections (2026-11-30)

Record: `review/` (order, Phase 1, Phase 2, reviewer tests), landed verbatim; Phase 1 sha256 6ee299a7...85e2 recorded in Phase 2 before the README was opened. Tally: 12 agree, 11 differ, 7 untested.

Corrected, each case DEFECT on 9bdf54c then CLEAN (`python3 baseline_check.py`):

```
P1-03  ri01 grouped any non-empty node lists together (lab-K + lab-Z = one origin)  -> union-find on node names
P1-04  ri01 returned ESTABLISHED_ABSENT while its own limit says undeclared nodes are invisible -> EXCLUDED
P1-12  a malformed activation clause raised out of dispatch() and lost every record  -> ROUTING_FAILED, others run
P1-13  adapters shared the payload by reference; a write reached the next adapter and the caller -> deep copy per adapter
P1-15  evidence_basis defaulted to UNMEASURED on every envelope, including measured layers -> NOT_DECLARED default; ri06 fills the grade
P1-16  ri06 asserted="maybe" returned a clean ESTABLISHED_ABSENT -> refused (EXECUTION_FAILED, no finding)
P1-18a crossed measured evidence dated before the last verification invalidated -> REQUIRES_REVALIDATION
P1-18b evidence dated after as_of invalidated -> refused (UNRESOLVED)
P1-21  README said the verdict->state mappings were printed in the procedure; they were not -> state_map per entry, printed
```

Generalised from P1-04 (methodological, not only software): every registry entry declares `absence_observable` with a reason, and the dispatcher downgrades ESTABLISHED_ABSENT to EXCLUDED for an instrument that cannot observe what it would report absent, writing OBSERVABILITY_GUARD into `unresolved_conditions`. Declared False: ri01 (coder-declared nodes), ri04 (reader-declared answers). Selftest section 14 shows the guard firing and not firing.

Reviewer independence, by dimension (GPT requirement 3) -- separate variables, not one score:

```
dimension             this review                                    a differently built model would change it?
session/context       fresh, no access to the build conversation      no (already separate)
model architecture    SAME family and builder                         yes
evidence access       frozen worktrees + work order; README withheld   no, unless given different evidence
                      in Phase 1, but correspondence.py code carried
                      the implementer's positions on gaps 2-4
fixture selection     own tests; gap list chosen by the implementer   only if it also picks its own targets
prior exposure        none to this repo                               depends on its training corpus
fix authorship        corrections written by the implementer, after   no; a second review must re-run baseline_check
                      reading the review                              and its own cases against the fix
```

## 8b. Second corrective round (2026-12-28)

Claude (Anthropic family), the implementer's own model family. Answers `review/reconciliation-01` and `contracts/register.json`; no file under `review/` or `anchors/` is changed. `rec_cases.py` was written first and run on the unfixed code: 32 cases showed the defect, 15 controls held. After the fixes all 32 give the expected output and the 15 still hold.

```
REC-01        answered earlier by C-01 (c320eaf)
REC-02        both sides of baseline_check are told which Simulators was found
REC-03 04 05  ri01: null is undeclared; a repeated source id and a shared_nodes that is not a list are refused
REC-06        a follow-up that cannot be dispatched is listed in followup_failures; the parent keeps its result
REC-07        the native output stays in the failure record when the adapter's state is refused
REC-08        a declared Relation reaches can_join
REC-09 10 11  revalidation: last_verified after as_of, inverted or half-missing calibration interval refused;
              evidence older than the last verification is not fresh
REC-12        a NaN observation decides nothing; a NaN threshold is refused
REC-14 15     a duplicate registry id is refused; an item without the key is not a distinct value
REC-16        evidence and revalidation requirements reach the envelope
REC-17 18     undeclared boundaries read NOT_DECLARED; a record that did not execute carries no finding
REC-13        NOT changed: contract question C-13, branched
SETTLED       C-02 C-03 C-04 C-06 C-10 C-14 C-15 C-16   (C-01 before)
BRANCHED      C-05 C-07 C-08 C-09 C-11 C-12 C-13        the readings stay open; each note says what the code does meanwhile
```

Not touched, still open: adapter-assembled `native_output` in ri01, ri02, ri06 and ri07_sourced (P1-14, P:F24, M:IR-05-F2); UNMEASURED used both for missing and for explicitly unmeasured observations (M:IR-07-F1); no CI job for these checks (P:F06); the RESILIENCE-02 findings on `anchor-provenance/`. Owed: a review by a different model family.

## 9. Change manifest

All new, in `experimental/instrument-dispatch/`: WORK_ORDER.md (verbatim), README.md, locate.py, envelope.py, revalidation.py, registry.py, dispatcher.py, correspondence.py, find.py, fixtures.py, selftest.py, corrective_cases.py, baseline_check.py, DISPATCH_PROCEDURE.md (generated), activation_index.json (generated), samples/, review/ (verbatim review record). Plus `tests/test_instrument_dispatch.py`. No existing file in method-layer, Simulators or study-aperture is modified. Independent of BAEA-003 PR #3.

Stdlib only, no network at runtime, parses under 3.9, CC0.
