# MANUS-06 — Dependency and independence tracing

**Phase 1 only · HOLD MERGE · Frozen `dbb7fbf4e576b0556e215f27c0a57ca7a714f050`**

## Bounded result

Executed **31 independently constructed synthetic graphs plus the frozen dependency map**, using both native CLI and direct API calls on unchanged, uniquely isolated local source copies. All eleven requested graph cases were meaningfully exercised. Every observed field comparison against the pre-frozen **declared structural model** corresponded in those bounded runs; all native commands exited 0. This is **not an aggregate pass**, not a correctness proof, and not established evidentiary independence. No discrepancy against the literal proposed grouping/classification rules was established, and no confirmed implementation defect is designated in this area.

The instrument detects direct, indirect and self cycles in the tested graphs, identifies missing dependency nodes and terminal unresolved assumptions, reports shared non-AXIOM sources, and preserves terminal subject flags under cycle precedence. The consequential limits are in what its output can mean: it counts proposed structural route groups, **not independent foundations or independently established evidence**.

## Independence and expectation provenance

Original expectations were constructed by an independent stdlib reference using transitive graph closure, closure-diagonal cycle detection, and overlap connected components. They were frozen at **2026-12-01T14:23:44.988281+00:00**, before the first subject import or run at **2026-12-01T14:25:22.788998+00:00**. Original SHA-256: `eb57bed2d36c3ec59e75cab6a910ed0ccaa6716cba59c51346b158fa19a6a6f1`. No expectation corrections were made; originals and freeze are unchanged.

Two expected models are explicitly separate: (1) the declared `deps.py` terminal-only classification and proposed non-AXIOM route rule, and (2) a **conditional** work-order model counting stipulated canonical terminal source keys and retaining common mandatory prerequisites/all reachable status nodes. Model (2) is not silently imposed as a settled implementation contract. Unique foundations, route components, viable paths, and statistical independence are different quantities.

This investigation is not fully blind or statistically independent. Before freeze I read the complete work order (including reported comparison counts, named corrections and zero-corrected-mismatch claim), the independence plan, frozen metadata, `deps.py` and `dependency_map.json`. Embedded expectations are at **deps.py:7–29**, with the complete implementation at33–102; reviewer-declared map premises/edges are **dependency_map.json:2,4–41**. Reading the allowed contract source also exposed embedded reviewer-result/errata statements at **contracts/register.json:27–38,69–71,101–103,133–135**; this is an explicit additional limitation, not a claim of full blindness. No standalone reviewer report, raw log, official expectation fixture/correction, or another investigator output was read. Shared model family, tools, source and environment do not establish statistical independence.

## Dependency findings and interpretation

**MANUS-06-F01 — Circularity/shared-source behavior.** G01/G02/G03 returned CIRCULAR with independently validated closed cycle witnesses. G05/G25 merged overlapping non-AXIOM routes to1. G30 kept terminal subject and unresolved flags visible while CIRCULAR had precedence. The instrument returns only the first cycle, not a complete cycle inventory; second-cycle suppression remains untested.

**MANUS-06-F02 — Nonterminal status is invisible to the flags.** G18 `A→SUBJECT S→AXIOM P`, G19 `A→ASSUMPTION U→P`, and G20 `A→OPEN CONTRACT C→P` all returned GROUNDED, `reaches_subject=false`, `unresolved=[]`. `_reach` still reaches S/U/C. This obeys the documented terminal-only rule but cannot be interpreted as preserving every implementation dependency, unresolved premise or open contract. Whether broader flags are required is **UNRESOLVED**, not a silently settled defect.

**MANUS-06-F03 — Alias duplication.** Two IDs P1/P2 stipulated to be the same source produce `independent_paths=2` (G10); using one canonical ID produces1 (G28). Both have one conditional external foundation. Statements and synthetic canonical keys are not inspected by the instrument. Real equality of labels or statements is not independently established origin correspondence; C-05 remains OPEN.

**MANUS-06-F04 — Shared-axiom exemption and type representation.** Repeating AXIOM P gives2 groups (G14), whereas representing the stipulated same premise as DERIVATION P gives1 (G15). Distinct derivations L/R both resting on the same AXIOM P give2 groups (G31), despite one ultimate foundation. The AXIOM exemption is explicit and PROPOSED; it is honored, not validated as evidence independence.

**MANUS-06-F05 — Mandatory prerequisites not in the path metric.** G26 declares A requires R and alternatives P/Q. Every complete conditional route includes R, so the frozen broader model merges them into1 component. The implementation reports2 because only top-level support alternatives feed the grouping. The terminal list still shows P,Q,R. This is a conditional applicability limitation/open policy question, not a defect against the literal proposed rule.

**MANUS-06-F06 — Groups are neither foundations nor valid routes.** Requires-only grounded anchors can report0 groups despite reachable foundations (G04 and all map anchors). G09 has one external observation plus one unresolved assumption, yet2 groups. G24 has two empty support paths, no terminal foundations, UNRESOLVED footing and2 groups. Eligibility/empty-route semantics must stay separate from a grouping count.

**MANUS-06-F07 — Map authority is not measured.** The frozen map declares edges to be claims to check. All14 anchors structurally reach LOGIC-FMC and all have `independent_paths=0` because the map uses requires but no support_paths. Declared PR50 subject terminals are flagged; open contracts and clock/detection-limit assumptions remain visible in the corresponding terminal cases. Successful execution of this declared map does not prove its premise truth, completeness, independent source origins, mathematical validity, or PR50 applicability. The map's DER-01…DER-06 descriptions reference `anchors.py`; their actual derivation implementation provenance is not encoded or established by tracing LOGIC-FMC alone.

**MANUS-06-F08 — Consistent renaming/order control.** One bijective Unicode/punctuation rename and an order permutation of G05 preserved mapped terminal types, flags, footing and independent group count1 (G16/G17). This is scoped invariance, not invariance to aliases, duplication, inconsistent edge renaming or every representation.

All findings have section17 fields in `FINDINGS_REGISTER.json`, with OBSERVED evidence and separate validity/outcome/category fields. Behavioral observations, limitations and open contracts are separate; the confirmed-defect list is empty, not a closure designation.

## Complete case register

Numbers below describe the first selected anchor per graph; G04/G07 also exercise a second anchor. The MAP row's source count describes its first anchor, not an aggregate. Complete per-anchor expected and actual results are in `ASSESSMENT.json`.

| Case | Graph/control | First-anchor footing | Structural groups | Conditional unique external foundations |
|---|---|---|---:|---:|
| G01 | Direct circularity | CIRCULAR | 0 | 0 |
| G02 | Indirect circularity | CIRCULAR | 0 | 0 |
| G03 | Self dependency | CIRCULAR | 0 | 0 |
| G04 | Shared foundational premise across anchors | GROUNDED | 0 | 1 |
| G05 | Multiple paths to one observation | GROUNDED | 1 | 1 |
| G06 | Missing dependency node | UNRESOLVED | 0 | 0 |
| G07 | Disconnected grounded anchors and irrelevant cycle | GROUNDED | 0 | 1 |
| G08 | Terminal unresolved assumption | UNRESOLVED | 0 | 0 |
| G09 | Mixed grounded and ungrounded OR paths | UNRESOLVED | 2 | 1 |
| G10 | Duplicated representations of one stipulated source | GROUNDED | 2 | 1 |
| G11 | Terminal investigated implementation dependency | DEPENDS_ON_SUBJECT | 0 | 0 |
| G12 | Two stipulated independent external observations | GROUNDED | 2 | 2 |
| G13 | Repeated same observation path | GROUNDED | 1 | 1 |
| G14 | Repeated same AXIOM path | GROUNDED | 2 | 1 |
| G15 | Same stipulated premise represented as DERIVATION | GROUNDED | 1 | 1 |
| G16 | Bijective Unicode and punctuation identifier renaming | GROUNDED | 1 | 1 |
| G17 | Path and dictionary order permutation | GROUNDED | 1 | 1 |
| G18 | Nonterminal investigated implementation | GROUNDED | 0 | 1 |
| G19 | Nonterminal unresolved assumption | GROUNDED | 0 | 1 |
| G20 | Nonterminal OPEN operational contract | GROUNDED | 0 | 1 |
| G21 | SETTLED terminal contract | CONTRACT_DEPENDENT | 0 | 0 |
| G22 | Terminal anchor is not its own footing | UNRESOLVED | 0 | 0 |
| G23 | Anchor without dependencies | UNRESOLVED | 0 | 0 |
| G24 | Two empty declared support paths | UNRESOLVED | 2 | 0 |
| G25 | Transitive merging of initially disjoint routes | GROUNDED | 1 | 2 |
| G26 | Common mandatory premise omitted from route metric | GROUNDED | 2 | 3 |
| G27 | Grounded OR alternative plus circular alternative | CIRCULAR | 2 | 1 |
| G28 | Canonicalized duplicate source uses one identifier | GROUNDED | 1 | 1 |
| G29 | Unknown terminal type | UNRESOLVED | 0 | 0 |
| G30 | Cycle precedence retains subject and assumption flags | CIRCULAR | 0 | 0 |
| G31 | Distinct derivations share one AXIOM foundation | GROUNDED | 2 | 1 |
| MAP | Frozen dependency_map.json declarations | GROUNDED | 0 | 1 |

### Frozen map classifications

| Anchor | Declared footing | Unresolved terminal nodes | Terminal subject reached |
|---|---|---|---|
| CA-01 | GROUNDED | — | False |
| CA-01-EXCEPTION | UNRESOLVED | ASM-DETECTION-LIMIT-DECLARED | False |
| CA-01@PR50 | DEPENDS_ON_SUBJECT | C-03, C-04 | True |
| CA-02 | GROUNDED | — | False |
| CA-02@PR50 | UNRESOLVED | C-05 | False |
| CA-03 | UNRESOLVED | ASM-CLOCK-COMPARABLE | False |
| CA-03@PR50 | UNRESOLVED | ASM-CLOCK-COMPARABLE, C-08 | False |
| CA-04 | GROUNDED | — | False |
| CA-04@PR50 | DEPENDS_ON_SUBJECT | C-03 | True |
| CA-05 | GROUNDED | — | False |
| CA-05@PR50 | DEPENDS_ON_SUBJECT | C-02 | True |
| CA-06 | GROUNDED | — | False |
| CA-06-SUFFICIENCY | UNRESOLVED | C-12 | False |
| CA-06@PR50 | DEPENDS_ON_SUBJECT | C-12 | True |

## Coverage and measurement validity

Function registers include `_reach`, its nested `kids`, `_terminal`, `trace`, `shared` and native module behavior with persistent frozen source-line/bytecode IDs. All main functions ran. **37 conditional-jump/FOR_ITER sites** are catalogued and **19 have both declared opcode successors actually measured** in API trace evidence. These counts are descriptive, **not a branch-correctness percentage**.

Two own-harness limits are retained without overwriting attempts. The native runpy bootstrap captured genuine native stdout/stderr/exits and line events, but emitted no opcode events; native opcode coverage is NOT_ASSESSED. API opcode events are present. Python3.12 FOR_ITER exhaustion successors skip END_FOR and were recorded as `other`, not silently remapped or credited as the declared target; loop line arcs are retained separately. No expected behavior was revised to match outputs.

Explicit NOT_TESTED regions include the second-cycle retention branch at50, empty/duplicate explicit anchor argument lists at91, malformed CLI/input/interrupt paths at97–102, missing root/type errors, large-graph performance, Python3.8, all possible renamings/representations and MC/DC. Real truth/provenance/completeness of map edges at4–41 remains NOT_TESTED. Source execution is not a substitute for those semantic investigations.

## Reproduction, environment and integrity

Python3.12.3 on Linux-6.18.38+-aarch64-with-glibc2.39; no installation/subject repair. Probes are standard-library only with `PYTHONDONTWRITEBYTECODE=1`, `sys.dont_write_bytecode=True`, and socket audit denial in both API and native tests. Native children have10s CPU,512MiB address-space and16MiB file-size limits, with15s subprocess timeout. No synthetic network calls were made. Each case retains its unique copy and graph in `scratch/` plus executable command, cwd, environment, stdout, stderr, exit, API result, line arcs and opcode evidence in `raw/Gxx/` or `raw/MAP/`.

Run one retained command from any `raw/<case>/result.json` (its native wrapper writes the specified trace path). To regenerate a whole suite without overwriting the preserved evidence, copy this package into a new unique local directory, remove only that new copy's raw Gxx/MAP directories, and run `PYTHONDONTWRITEBYTECODE=1 python3 -B probes/run_graph_suite.py`. Do not rerun `prepare_expectations.py` against the preserved original: it uses exclusive file creation to protect the freeze. Source snapshots must match recorded hashes. The build script only aggregates own retained evidence and performs metadata-only Git checks.

The source `deps.py` SHA-256 is `6ac53f042ab39b1389a3a03d5ef5ae4ceb8b9aff418d88899b9ba057a04496bb` and map SHA-256 is `0482854b1060cf96fd5ac96f55fdf482d5decb259ec86ace4b04d5cbdadc3492`. They matched frozen Git object bytes before execution and remained unchanged after. Read-only Git metadata independently shows the current freeze has3 commits since start,38 added files and one modified file. The supplied two-commit/32-added comparison describes parent `d7009efa285d16213b697de2a996ce2ed1de05ad`, verified separately; the modified file has2 additions/0 deletions in both comparisons. Reviewer Git file bodies were not displayed or interpreted.

## Final attestation and remaining closure work

Acquired/inspected: supplied source-only view and local frozen Git metadata; complete assigned dependency source/map plus applicable contracts. Executed:32 native/API graph operations, including14 map-anchor traces and all eleven required graph cases. Derived: graph reachability/cycles, proposed overlap groups, synthetic canonical source counts and common-premise route overlap before execution. Python3.8 remained unavailable; real map evidence authority remains unestablished.

Reviewer claims were neither reproduced nor contradicted as a reconciliation operation: their reports/raw/fixtures remain withheld, and embedded allowed-source statements are exposures only. No Phase2 was performed. No complete reconstruction or historical remove/restore closure cycle was performed in this section10 assignment; those operations are NOT_TESTED here. Git-less dependency tracing did survive because every synthetic execution used source/graph copies without Git/history/network, but this establishes no historical continuity or reconstruction uniqueness.

Before closure, establish identity/provenance authority, settle or retain alternative interpretations of nonterminal/common-prerequisite status, and test omitted branches under newly pre-frozen discriminating expectations. Preserve the distinction between graph declaration, structural grouping, validated external evidence and statistical independence. No files outside MANUS-06 were written; no subject/baseline/reviewer modification, publish, commit or merge occurred. **HOLD MERGE remains in force.**
