# CHECK-02: Perplexity check of the new work at 5fca36d — 2026-12-01

Reviewer: Perplexity Computer, declared model Claude Opus 5.5 (Anthropic) — **the same model as the implementer.** NEXT_ROUND.md names this as the fixable same-model problem, and it applies here. This check is not independent on the model or builder dimensions, and it is not blind: I had read all earlier rounds and wrote PROPOSAL-01, on which PX-1 and PX-2 are built.
Targets: method-layer `claude/instrument-dispatch` @ `5fca36d`; Simulators `b40dfde` for execution and `97b1c1e` (main, PR #344 merged) for TOOL_FINDER.
Added on the user's instruction ("Check then add"). Nothing outside `review/` is modified.

Raw material in this folder:
- `probes_check02.py`
- `raw_probes_check02.log` (full stdout)
- `raw_grok_F1_corrupt_manifest.log` and `raw_grok_F1_missing_manifest.log`
- `SHA256SUMS.txt`

## Suites as landed

All of these pass when run here, with SIMULATORS_PATH set to b40dfde:

- `selftest.py`: 92 checks, 0 failed, 0 skipped
- `baseline_check.py`: 9/9 CORRECTED; controls (a), (b) and (c) OK; source GIT_LOCAL, 10/10 files verified
- `contracts/selftest_register.py`: 11/0
- `contracts/check_register.py`: 16 entries (15 OPEN, 1 SETTLED), 0 refused
- `selftest_trace.py`: 12/0

The anchor files `anchors/9bdf54c/files/**.anchor` and their `MANIFEST.json` hashes all equal the real `git show 9bdf54c:<path>` blobs, 10/10. The C-01 obligation quotes are accurate: `REVIEW_ORDER_2.md:35-36` (wrapped across two lines) and `HANDOFF_2026-11-30_CHATGPT.md:41`.

## 1. Tracer: can an unreachable baseline read as a pass?

| Probe | Input | Expected | Observed |
|---|---|---|---|
| T1 | shallow clone, network available | rc 0 | rc 0, GIT_FETCH. **Side effect:** the tracer fetches 9bdf54c into the caller's clone (T1b) |
| T2 | shallow clone, remote unreachable | rc 0 via ARCHIVE | rc 0, ARCHIVE, 10/10 |
| T2b | as T2, Simulators withheld | record | rc 0, 7 corrected / 2 not executed. This is C-02 (OPEN), not a new finding |
| T3 | one `.anchor` file altered | rc 3 | rc 3, UNRESOLVED |
| T4 | `.anchor` file **and** `MANIFEST.json` altered together | refuse | **rc 0, ARCHIVE, 10/10, 9/9 CORRECTED** |
| (Grok F1) | git-less copy with a corrupt or missing MANIFEST | rc 3 | rc 3 both times |

On the question as asked, a baseline that is genuinely unreachable does not read as a pass in any probe run here. T4 shows the limit of that answer:
- the trust root, `MANIFEST.json`, sits in the same tree as the code under review, so one later commit can change the baseline bytes and their hashes together and still read CORRECTED;
- the manifest's sha256 at 5fca36d is `97f5bdca4c9a29408064a4f2f31367c1a3174333a7be6810e2369dfb46ccafc9`, recorded here so that an out-of-tree copy exists.

Class: methodological contract question (where the trust root lives). It is not a defect against the docstring, which only promises that every file matches the manifest.

## 2. baseline_check: is CORRECTED reachable without both conditions?

No. `classify()` (`baseline_check.py:69-71`) requires BASELINE_DEFECT_REPRODUCED and EXPECTED_OUTPUT_ESTABLISHED together, and controls (a)–(c) exercise this.

**But the expected outputs of P1-03 and P1-04 rest on an OPEN register entry.** Both cases count EXPECTED_OUTPUT_ESTABLISHED as `state == EXCLUDED` (`corrective_cases.py`; probes X-03 and X-04). What EXCLUDED means is register entry C-03, and C-03 is OPEN. Until C-03 settles, 2 of the 9 CORRECTED results are conditional on an unsettled reading. This is the PX-3 condition ("expected output taken from a settled contract or an unambiguous obligation") applied to the existing cases. I did not check whether other cases depend on C-04, C-08 or C-13.

Class: methodological contract question (a dependency of results on an open entry).

## 3. Register gate: does SETTLED refuse void fields, non-discriminating fixtures and majority bases?

Partly. It refuses null fields, the literal word "majority", and expected outcomes that are identical as strings across all readings. It **accepts** each of the following (`raw_probes_check02.log`, G2–G10):

| Probe | Accepted input |
|---|---|
| G2, G3 | "consensus of all three reviewers", "2 of 3 reviewers agreed on C" — majority without the word |
| G4–G6 | whitespace-only `basis_for_choice`, `obligation_quote`, `discriminating_fixture` |
| G7 | `expiry_condition: "n/a"` |
| G8 | expected outcomes that differ only by a trailing space |
| G9 | SETTLED on C when the fixture's expected outcome for C equals A's: it separates C from B but not from A |
| G10 | `readings` given as a string → AttributeError crash rather than a REFUSED line (exit is still non-zero) |

Class: remaining implementation defects against `check_register.py`'s own docstring ("A SETTLED entry with any required field null is refused"; "'majority' in a basis is refused"; "a discriminating fixture"). G2/G3 and G9 go furthest. G9 matters because the register's rule is that the fixture separates the chosen reading from each alternative, not just that at least two expected strings differ.

The live entry C-01 passes, and its fixture does separate C from A (arm 6) and from B.

## 4. C-01 settled on reading C: argued from the entry's obligation quotes?

Half of the basis rests on the obligation quotes: "B contradicts the quoted obligation (an unreachable baseline would exit 0)". That holds.

The step from A to C does not. "A and C both satisfy it; C additionally recovers when hash-verified bytes exist" argues from added capability, not from either quoted obligation. Neither quote requires recovery. Three points against the settlement as written:

1. **A and C are not exclusive readings.** C is A plus a recovery path. The fixture separates them only because A's expected outcome in arm (c) is written as "archive not consulted", a property A's own text does not state.
2. **Choosing between them is a choice to add functionality.** That can be argued for, but it is a proposed expansion. By the register's own rule ("where evidence cannot pick, status BRANCHED"), A-vs-C would stay BRANCHED unless an obligation that favours recovery is quoted. INTAKE_01 §3 mentions "the review order's reproduction requirement", which might be such an obligation, but it is not quoted in the entry.
3. **C brings in the trust-root question from §1 (T4).** The expiry condition already covers regeneration of the manifest, but not an in-tree edit to the manifest and the bytes together.

None of this shows C is wrong. It shows the stated basis does not reach C from the quoted obligations alone.

## 5. NEXT_ROUND.md: constraint vs fixable

| Row | Assessment |
|---|---|
| no fully blind reviewer = CONSTRAINT | Partly. Exposure to the public corpus is a constraint, but how much repo-specific exposure a reviewer has is partly controllable: send only the frozen code and the order, and record it. The prior-exposure field is the right tightening |
| no real-world event data = CONSTRAINT | Not established either way. It is a constraint on the project's data, not on the review process, and it is not argued in the file |
| same-model reviewer = FIXABLE | Holds; applies to this reviewer. A refusal based on a *declared* model is only as good as the declaration: Gemini could not state its build, and Grok declared a "Fast" mode |
| rationale leak into sub-sessions = FIXABLE | Holds as a process rule |
| missing raw logs = FIXABLE | Holds. This round's Gemini and Grok packages are both INCOMPLETE under it (their PROVENANCE.md files) |
| **not listed: reviewer capability** | Gemini, chosen as a different builder, could not read or execute the target. Grok could fetch files but did not execute them. A capability check before the order is sent (can the reviewer clone, run Python, and return files?) would have caught both. **Proposed addition**, not a decision |

## 6. Simulators PR #344: the seven PROPOSED tools (`finder.json` gaps 7–13, main 97b1c1e)

| Gap | Is the gap real? | Candidate fit | Cheapest falsifier (proposed) |
|---|---|---|---|
| RI-01: derive shared origin from provenance/citation records | yes. `_ri01` takes declared shared_nodes; REC-03/04/05 show it trusts declarations | loop-weight named, routing held — consistent with PR #50 scope | two sources with distinct ids, citing one upstream record, and no declared shared node; the tool must report shared origin; a control with distinct upstreams must not |
| RI-03: quantity split across a reclassified boundary | plausible; not checked against register_map/declared-frame code | decompose: NOT_TESTED, as the row says | one series whose code is reassigned midway; the totals must reconcile across the boundary, and a control with no reassignment must show no split |
| RI-04: detect an undeclared merged term | **holds.** `category-weld/README.md` scores per-term JSON with caller-declared components, so it cannot find undeclared welds | no candidate named; correct | two corpora using one term for two measurands that diverge; the detector must flag the term, and a control term with one measurand must not |
| RI-07: refuse a PROPOSED item used as a premise, any row type | holds for tax_step's single row type (`route-independence/tax_step.py:10-12` refuses REGISTERED on a PROPOSED row) | tax_step: partial fit, as stated | chain with a PROPOSED premise in a non-tax row type; refusal expected; OBSERVED premise control accepted |
| backtrace (generalised past files) | **possibly overstated.** `grounding-layers/inverse_knowledge_tree.py` already "trace[s] a capability backward through every node it rests on". It is not among finder.json's 71 entries, so the finder could not report the overlap | first instance trace_baseline.py, correctly limited to files | run inverse_knowledge_tree on a claim chain with one unverified node; if it locates the last verified point, the gap narrows to unifying the two tools |
| pathfinder (provisional anchor by triangulation) | consistent with reasoning-toolkit card 18 (missing-wand, PROPOSED), which stops at UNRESOLVED | none named | three independent partial sources that agree on a value; the tool marks it PROVISIONAL and propagates the label; a control with two disagreeing sources must not produce an anchor |
| root / base common denominator | **possibly overlaps** inverse_knowledge_tree (walks prerequisite nodes) and register_map (layers); not checked in depth | none named | two claims with a known shared physics-layer premise; the tool must return that layer; a control with disjoint stacks returns none |

Also noted: finder.json's 71 entries do not index `grounding-layers/`, `anchor-interval/`, `tax_step` or `loop-weight`. Gaps are filed against an index that does not cover every folder, so a gap reads as "not found in the index", not "absent from the repo".

## Contract questions raised here (separate list)

1. Where the baseline trust root lives: in-tree manifest vs a hash recorded outside the tree under review (§1, T4).
2. Whether a CORRECTED result may rest on an OPEN register entry (§2, P1-03/P1-04 on C-03).
3. Whether C-01 A-vs-C is decidable from the quoted obligations, or should be BRANCHED or carry a further quote (§4).
4. Whether the tracer may fetch objects into the caller's clone (§1, T1b).

## What this check does not establish

- Independence: same model as the implementer, and not blind.
- That the G-probe inputs are likely in practice. They test the gate against its own docstring.
- Completeness: I did not enumerate all cases' dependencies on OPEN entries, did not check RI-03 in code, and did not run inverse_knowledge_tree.
- Anything about routing of decompose, loop-weight or tax_step, which is out of scope.
