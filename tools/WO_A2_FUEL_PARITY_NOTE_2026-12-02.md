# WO-A2 — fuel-needed mirror correction, 2026-12-02

| Boundary | Recorded state |
|---|---|
| Existing target PR/branch | [method-layer #28](https://github.com/JinnZ2/method-layer/pull/28), `claude/reversible-loop-triage-rubric-2vu4tt` |
| Companion, unchanged | [Simulators #248](https://github.com/JinnZ2/Simulators/pull/248), head `75b5f7f879ec9136496a44eb3a67e1317efa2971` |
| Target old source commit | `335dedb66f9cb9ce53bb3ef6da1799093e486984:tools/gap_instruments.py` |
| Target old Git blob | `2d0ff2786d1f75c80e0821578334cf35b9d10b58` |
| Target old SHA-256 | `c872b81e6835a9df54b9caff0fb530f36c24854ff7b054b3fdfd697960c10bef` |
| Upstream old source commit | `ce31c207deff00b56a917dc5d6a62e95bd223a5b:tools/gap_instruments.py` (same old bytes) |
| Upstream new source/correction commit | `75b5f7f879ec9136496a44eb3a67e1317efa2971`, both `gap-instruments/gap_instruments.py` and `tools/gap_instruments.py` |
| New source Git blob, all three code copies | `601606bc44d6f19b04fdf9e02c8613c65aacbfab` |
| New source SHA-256, all three code copies | `9c20e7fbea1ac1cda6c8dc890870c37d050912ad9034271659685122bf26268f` |
| Target original PR metadata base | `365669b566b34f21ffc7ce85eee4c3b89315bbbe` |
| Target observed current main at sync | `e9a0f8c778681a71dcc5ffb72217d3a959483d6d` (observed base, not claimed ancestry) |
| Companion original PR metadata base | `0655e8be2d090030f8e568a8b68b36afdc98fbec` |
| Companion observed current main at sync | `e5daa923944c6f07e3144583bd56cba38d054e43` |
| Prior source preserved | Exact old file remains retrievable with `git show 335dedb66f9cb9ce53bb3ef6da1799093e486984:tools/gap_instruments.py`; no historical commit is rewritten |

## Authorization exception and scope

The user expressly orders this correction as its own additive commit on #28's **existing original branch**, rather than a replacement branch/PR. That authorization overrides the older default against modifying another agent's original branch and the normal new-claim branch/draft-PR step for this one change only. The branch name and original historical PR body are retained; dated before/after comments on #28 expose the scope. This is not authorization to merge either PR, repair old provenance, rename the branch, resync integration changes onto it, alter its rules, rebase, amend, force push, or rewrite history.

Tracked scope is exactly `tools/gap_instruments.py` plus this separately named note. The mirrored code gets only the exact existing upstream fuel-needed correction: no appended provenance bytes, no independent refactor, no new scoring rule. `method-layer/gap_instruments.py` is the distinct root-form instrument and is untouched. The register, other PRs and Simulators source are untouched. No replacement PR is needed under the explicit order.

## Observed failure and exact correction

OBSERVED: Before this commit, the target tools file exactly matches the earlier Simulators source, but not #248's later correction. It seeds CAL-FUEL as a tank-level `MATCH / HIT`, with no goal or buffer and `safe_side=UNSTATED`. The later upstream row instead names **fuel needed for the trip**, while its dictated gauge measurement remains **fuel tank level**. Simulators' working and tools source copies agree.

DERIVED: Porting the exact upstream delta changes only `make_seed()`'s fuel fixture and its comments, plus corresponding `selftest()` expectations. The corrected row is `TARGET_MISMATCH / NOT_SCORED`, `safe_side=OVER`; its goal and trip buffer are stated. The summary is 4 rows, 2 hits, 2 target mismatches, 2 not scored. A separate selftest construction retains the old tank-level HIT and divergent-method `NO` regression. This remains a carried regression fixture, not measured trip burn.

PROPOSED: The exact source port and dated note are the additive deliverable. Local scope checks compare every scoring/helper/class source segment to its exact old bytes, restrict changed top-level source spans to `make_seed` and `selftest`, compare every non-fuel seed, check all three mirrored files, and retain the old source via Git. Targeted selftests, existing scoped tests and final preflight are run before push. Fresh resync must show the remote original branch unchanged; push is non-force. The final SHA, actual check results and remote byte checks are recorded in the post-work #28 comment and local WO-A2 report.

## Local checks before the additive commit

| Check | Result | Boundary |
|---|---|---|
| Exact-source and fixture scope tests | 13 tests, OK | Includes a planted scoring mutation detected by the byte guard |
| Functions/methods other than `make_seed` and `selftest` | 36 of 36 exact old source bytes | Entire `CalibrationRecord` source also unchanged |
| Fuel fixture delta | Exactly five fields: quantity, instrument scope, operator buffer, goal, safe side | Measurement, predicted value and divergent-method fields unchanged |
| Non-fuel seed records, confounds, demo data, distinct root form | Unchanged | Scoped comparisons, not independent measurement |
| Simulators working/tools and target tools selftests | All three exit 0, `selftest ok` | Own regression fixtures |
| Existing method-layer scoped suite | 26 tests, OK | Includes tools selftest and distinct root-form tests |
| Full method-layer suite | 208 tests, OK; 21.190 seconds | Exceeds CLAUDE.md's ~10-second target; reported, not optimized here |
| Python 3.8 syntax, old and new source | Accepted by AST parser | Syntax compatibility, not a Python 3.8 runtime execution |
| Demo JSON and source bytes, all three copies | Byte-identical | Current scoped revisions only |
| Simulators manifest enumeration | `VERDICT: FAIL checks=1274 failed=5`, exit 1 | Existing failures: `anchor-position/normalize.py`; `archive/instrument-index/build_index.py`; `archive/instrument-index/coverage.py`; `crediting-rate/archive/f168f79/crediting_rate_v2.py`; `instrument-index/coverage.py`. Enumeration only, not whole-tree execution |

OPEN: Historical G1 remains HOLD: at sync, method-layer is 53 commits behind current main (both-side README change), Simulators 396 (both-side CLAUDE.md, DISPATCH_QUEUE.md, README.md and tools/known_answer.py). Historical G5 remains HOLD for 3 target and 6 companion commits lacking the current six trailers. Both original branch names retain the naming warning. These are reported, not repaired. Simulators' historical #249/#260/#342 index/registry/docs overlaps remain outside this correction. The preflight tool is absent on both original heads, so the latest JinnZ2 root tool is used as a read-only fallback, kept outside the repository.

The matching-name normalization, written-precision tolerance and nearest-end range-HIT choices are unchanged and not ratified by this work. The later distinct method-layer root-form port remains separate. Original PR prose contains historical parity/hash statements and other documentation drift; it is not rewritten wholesale. Current CI outcomes, the Simulators full suite, whole-tree execution, independent external citations, trip burn measurement and merge readiness are not established by these checks. No LLM calls are made.

FALSIFIER: Any changed scoring/helper/class byte, changed non-fuel fixture, unequal scoped mirror hash, targeted-check failure or incompatible remote branch movement invalidates this narrow delivery. Future drift can be checked against the explicit source commits/blobs/hashes above.

## Agent provenance

```text
Agent: Manus
Model: unknown
Session: https://manus.im/app/7CHpscabHrc1asY69WMNwg
Based-on: e9a0f8c778681a71dcc5ffb72217d3a959483d6d
Scope: tools/gap_instruments.py; tools/WO_A2_FUEL_PARITY_NOTE_2026-12-02.md; read: current routine, prior paired report, repo rules, source correction, originals and scoped tests
Not-checked: Simulators full suite; whole-tree execution; independent citations; physical trip measurements; original-history repairs; merge readiness
```
