Status: v0, co-authored (Claude Opus 5.5 with Kavik), 2026-11-30. Built to the revised work order `WORK_ORDER.md` (landed verbatim, sha256 8aaba153...db94b). Implemented: tested correspondence matrix, event dispatcher, shared output envelope, assumption revalidation, activation index + finder query CLI, synthetic fixtures. NOT established: any finding about real research (all fixtures CONSTRUCTED, `syn-` prefix); independent review (owed before merge, per the order).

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
01   derive shared origin FROM records                  Channel (coder bool)    NOT_COVERED   (still open)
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
07   PROPOSED item used as a premise                    (none located)          NOT_COVERED   (still open)

per proposed instrument, before this build: all seven PARTIALLY_COVERED
```

**This corrects my own inventory.** It said six of seven had strong overlap. Tested, every one of the seven is partial: the existing tools carry the core check and lack one operation each. NOT_COVERED is relative to the tool named in its row, not a claim that nothing anywhere does it.

## 2. Architecture (confirmed)

- Canonical index: `Simulators/TOOL_FINDER/finder.json` (sha256 c85e55f9...9276). Read in place, not edited here.
- Activation metadata: `activation_index.json`, generated (`dispatcher.py --index`), one row per routed instrument, carrying the finder entry it maps to and whether that entry exists. Four routed instruments (effective-redundancy, vintage store, citation, the revalidation module) have NO finder entry; that is listed as a gap, not added to the finder without review.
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

`python3 selftest.py` (also run by `tests/test_instrument_dispatch.py`). Execution checks and detection checks are counted apart. With Simulators reachable: 70 exec + 19 detect, 0 failed. Without it (method-layer CI): Simulators-backed checks skip and the skip count prints; 0 failed. Covered: correct / missed / unnecessary activation (missed and unnecessary shown detectable on a deliberately mis-built registry), multiple triggers, insufficient input, changed-but-still-valid, changed-and-invalidated with follow-up to dependents, envelope fidelity, native tamper detection, routing failure isolation, recursion prevention, no write-mode `open` in any routing module.

One defect in my own test, found by running: the clock-extension check used a shelf life that had not yet expired at the test date, so it failed for the wrong reason; corrected (coupling 1.0, shelf life 3 years).

## 8. Remaining gaps and blind spots

- RI-01 shared origin is still coder-declared; deriving it from citation records is unbuilt.
- RI-07 status promotion (PROPOSED item used as a premise) has no instrument; tags are prose convention.
- Two candidates located and not adapted: labor-instrument/decompose (split crosswalk), category-weld (consolidated terms).
- Activation clauses are written by hand; a missed activation is detectable only against a labelled expectation, so an event type nobody anticipated routes nowhere and nothing says so beyond NOT_APPLICABLE rows.
- Adapter finding-state mappings are one author's reading (printed, not validated by a second reader).
- Revalidation expiry conditions are declared by the record author; a wrong threshold passes.
- Four routed instruments lack finder entries.
- Software success is not methodological validation: every fixture is constructed by the same session that wrote the adapters.

## 9. Change manifest

All new, in `experimental/instrument-dispatch/`: WORK_ORDER.md (verbatim), README.md, locate.py, envelope.py, revalidation.py, registry.py, dispatcher.py, correspondence.py, find.py, fixtures.py, selftest.py, DISPATCH_PROCEDURE.md (generated), activation_index.json (generated), samples/. Plus `tests/test_instrument_dispatch.py`. No existing file in method-layer, Simulators or study-aperture is modified. Independent of BAEA-003 PR #3.

Stdlib only, no network at runtime, parses under 3.9, CC0.
