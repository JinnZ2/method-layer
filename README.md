> Read first: [READING_PROTOCOL.md](READING_PROTOCOL.md) (how to read this repo).
> Map, not prescription. Errors are data. Check it. Built for the need, revisable.

> Before reading or editing anything here, read READ_ME_THIS_WAY.md.
> Mismatches, dead ends and odd names in this repo are kept on purpose.
> Looking for a tool by what's going wrong?
> See TOOL_FINDER: https://github.com/JinnZ2/Simulators/blob/main/TOOL_FINDER/TOOL_FINDER.md

# method-layer

Five small, **preference-free** Python tools for preserving candidate generators, ranking options by declared, re-runnable physical criteria, detecting a rank change instead of declaring one, estimating a reader's frame from hand-authored probes, and testing whether a label tracks the describer's position rather than the behaviour. This repository is a notation and ranking layer, **not a simulation repository**.

```text
simulations (G)  ->  method-layer (F)
method-layer (F) ->  nothing
```

The implementation uses only the Python standard library, has no runtime dependencies, and can be copied directly into a Python 3 environment.

## Tools

### Fitness-function bin self-test (WO-7 mirror)

[Instrument and verified specimens](tools/fitness_bin_self_test.md),
[seeded stdlib toy](tools/fitness_bin_self_test.py), and
[first observed output](tools/samples/fitness_bin_self_test.sample.txt).
This is synthetic calibration of a missing-channel diagnostic, not a physical
model or a new empirical corpus.
Run `python3 tools/fitness_bin_self_test.py --selftest` from the repository
root; the two-world demonstration is the bare command. The original bin
instrument links to this sibling and back.

### Coupling vs border-maintenance energy yardstick (reasoning note, mirror)

[`tools/coupling_vs_border_energy_yardstick.md`](tools/coupling_vs_border_energy_yardstick.md)
reads energy routed to coupling vs to holding separations; a readout, not a
ranking. The note is mirrored byte-identical from the Simulators repository,
where its stdlib `yardstick.py` lives. A worked instance on care, the
fine-tuning debate and "judge not" is appended to
[`tools/contested_area_hidden_assumption.md`](tools/contested_area_hidden_assumption.md).

### New-tech gap spec (instrument, mirror)

[`tools/new_tech_gap_spec/`](tools/new_tech_gap_spec/) is a gap spec for a new
technology read before it ships (14 standard interfaces, a 10-section
checklist, forward trajectories, clock-rate mismatch), with two worked cases:
a thruster road car and always-on AI wearables at work. It is an instrument,
not a finding. The four files are byte-identical with the Simulators copy.

### Scope moves (page for AI readers, with two seeded toys)

[`tools/scope_moves/SCOPE-MOVES_for-AIs.txt`](tools/scope_moves/SCOPE-MOVES_for-AIs.txt)
names five things a reader can do when a rule meets ground it wasn't made for:
stay, force, adapt, modify, edges. The two programs beside it print its tables
from random made-up worlds. No physics is modelled, and the page lists what it
doesn't show.

```sh
python3 tools/scope_moves/scope_moves.py   # about 15 seconds; recorded in printed.txt
python3 tools/scope_moves/hold_ledger.py   # about 2 seconds; recorded in printed_ledger.txt
```

### `branch_set.py`

`branch_set.py` serializes a held set of candidate generators so it survives transport to a model or a reader. Collapse to a single hypothesis happens at **measurement**, not at intake. The schema version is `1.0` and is versioned independently of the ranking layer.

The intake rule is upstream of both tools:

> When **N generators fit one result**, priority rises. The cheapest discriminator runs first, not the most central one. Each elimination is itself a result.

A branch retains its generator, origin pattern, predicted divergence, discriminator, cost, state, suppression metadata, distant predictions, and instrument history. `test_queue()` returns open branches by ascending cost. `eliminated_set()` keeps full eliminated records. `gap_list()` returns distant predictions whose record presence is unknown.

Each distant prediction must use a domain different from the branch's `origin_pattern`. In schema `1.0`, `origin_pattern` therefore serves as the canonical origin-domain identifier for this validation. The explicit `record_state` enum accompanies unknown record-presence entries because the three-state `already_in_record` field alone cannot deterministically produce the four required triage outcomes.

`triage()` reads **only** `record_state` and `suppression_cause` to choose a result. It prints and returns the rule used:

| Record state | Result |
|---|---|
| `instrument_exists_unrun` | `answerable_now` |
| `components_exist_unassembled` | `buildable` |
| `no_measurement_needed` | `simulable` |
| `missing_piece` | `blocked(prior)` or `blocked(access)` |

Long instrument lag is exposed as `lag_days`. It records **access suppression, not difficulty**.

### `preference_free_rank.py`

`preference_free_rank.py` imports `branch_set` and ranks an option set without weights or a hidden utility function. It uses unweighted **Pareto fronts**: an option moves ahead only when it is no worse on every declared criterion and strictly better on at least one. Options with any non-score return class remain unresolved peers; they are never treated as inferior.

The supported criterion identifiers are:

- `bits_returned_per_energy`
- `reversibility`
- `cost_asymmetry`
- `dependency_added`
- `cycle_survival`

Every `CriterionSpec` must declare a validity predicate and boundary behavior. The measurement function is never called outside that envelope. An out-of-envelope application returns `OUT_OF_ENVELOPE`, never a score.

Return classes are peers:

- `SCORED`
- `UNKNOWN_measurable`
- `UNKNOWN_buildable`
- `UNKNOWN_simulable`
- `BLOCKED(blocker)`
- `OUT_OF_ENVELOPE`
- `VARIABLE_UNIDENT`

A caller may supply an external, non-learned `TerminalCriterion` as a physics floor and a cheap rollout function. The result records the rollout depth reached before envelope exit. `credit_assignment` reports which strictly improved criteria establish each dominance relation.

### `rank_detector.py`

`rank_detector.py` turns `S = (ρ, T, rank)` from notation into a measurement. Two mechanisms produce the same observation, "more visible structure":

```text
resolution artifact          dimensional activation
new points ON manifold       new points OFF manifold, one direction
dim(k) flat                  dim(k) steps UP toward fine k, then holds
more samples -> same rank    finer SCALE -> higher rank
```

The discriminator is not sample count. It is whether local intrinsic dimension varies with **scale** while sample density is held fixed.

**Density control (load-bearing).** One fixed record is used at every scale. Scale is a radius, not a neighbour count, so `ρ = N / volume` is a constant of the sweep; a k-nearest-neighbour window would let density set the scale. Scales whose median neighbourhood falls below `min_neighbors` are marked invalid, never widened. Sample count is a separate axis, `density_sweep()`, and never enters the dim(k) curve. Every result carries this statement in `density_control`.

**Measurement.** `RankDetector.detect(points)` sweeps a neighbourhood radius `k`, estimates local dimension at each `k` by the PCA participation ratio of the neighbourhood covariance (hand-rolled Jacobi eigen-solver; median and interquartile dispersion over seeded centers), and reads the curve:

| Curve | Outcome | Return class |
|---|---|---|
| flat | `flat` (resolution only) | `SCORED` with the plateau rank |
| step + plateau, fine side higher, one direction | `activation` at `k_step` | `VARIABLE_UNIDENT` |
| step + plateau, fine side higher, isotropic gain | `noise_floor` | `UNKNOWN_measurable` |
| step + plateau, coarse side higher | `coarse_rise` (curvature / fold) | `UNKNOWN_measurable` |
| monotone drift | `ambiguous` | `UNKNOWN_measurable`, never scored |
| noisy, no plateau, or too few valid scales | `blocked` | `BLOCKED(sample_floor)` |
| null construction fails for the regime | `blocked` | `BLOCKED(null_construction)` |

The output is always an enum-classed `CriterionResult`, never a bare float. Every result carries the `rule` that fired, naming the declared tolerance. On `activation` the result carries an `ActivatedDimension`: `scale_of_appearance`, `direction` (the eigenvector that gained variance share between the coarse and fine plateaus), `prior_variance` (its coarse-scale variance fraction; declared 0, admitted up to a tolerance), `consistency` across centers and `null_space_isotropy`. `to_criterion_result()` is the seam into `preference_free_rank`; a named activated dimension is a previously-collapsed variable entering the record.

**Null construction is not optional.** `detect()` runs `null_suite()` for the data's regime (rank estimate, ambient dimension, sample count) before releasing any reading, prints the report, and refuses to score the regime if any confound reads `activation` under the current thresholds. Confounds are run alone and combined: anisotropic noise, curvature, nonuniform density. The report states the false-positive rate per confound, the step magnitude each produced, the threshold required to clear the worst one, and a positive control so a zero rate is not mistaken for a detector that never fires.

```sh
python3 rank_detector.py null              # rank 1 in ambient 3, 3000 points, seed 0
python3 rank_detector.py null --rank 2     # prints the positive-control limit for rank 2
```

Every threshold is declared in the constructor and the module docstring records the null run that set it. Opting out (`require_null=False`) is recorded on the result.

**What the file cannot distinguish** is stated in its docstring: with exactly one normal direction, off-manifold noise and an activation at the same scale are the same geometry; two activations at different scales read `ambiguous`; structure below the sample floor is `blocked`, not absent; rank-2 activations at pure-Python sample sizes are `ambiguous` because the coarse plateau is contaminated by patch-boundary anisotropy.

**Order test.** `order_test(points, k_in, k_out)` compares zoom-in-then-out (`crop` then `coarse_grain`) against zoom-out-then-in on one record and returns the commutator of the recovered dimension reading, with a `finding` string. Zero is a real result. On flat and thick synthetic manifolds the commutator is 0.004 to 0.007 against a tolerance of 0.1: the asserted noncommutativity is not supported for these operators.

```sh
python3 rank_detector.py order --synthetic flat 0.3 0.03
```

**Output to F.** `mechanism_branch_set()` files the three mechanisms behind "more visible structure" as one `BranchSet` with a shared origin pattern and the dim(k) curve as the discriminator, cost low, no data required:

```text
undersampled            dim rises with sample count at fixed scale
scale_suppressed        dim(k) steps up toward fine scale; sample-count invariant
dimensionally_collapsed dim(k) flat and sample-count invariant; appears only in a new record
```

`eliminate_from_outcome(branch_set, detection, density_sweep(...))` records eliminations from one reading; ambiguous, blocked, noise-floor and coarse-rise readings eliminate nothing.

Scope-out (zoom out as connection density to neighbouring structures) is a graph measurement, not a manifold one. It is flagged in `SCOPE_OUT_NOTE` and not started.

### `frame_probe.py`

`frame_probe.py` estimates which frame a respondent reads a term under. The probe library is **hand-authored input**; the module runs selection and collapse reading only.

```text
hand-authored probe library  -->  frame_probe.py  -->  frame estimate
(input, author_kind: human)       selection + collapse reading ONLY
```

This partition is load-bearing. A model generating its own probes reads its own frame back and calls it a finding. The module contains no probe generator, `Probe` rejects any `author_kind` other than `human`, and no probe library ships with the repository.

A probe record carries `term_or_phrase`, `sense_space`, `frame_index` (sense to frames), `emitter_marker_load` in `[0, 1]` (does emitting the probe declare the prober's frame), `author`, `author_kind`, and `calibration` (per known frame, the observed collapses of respondents in that frame).

**Validity gate, runs first**, per probe, with declared thresholds:

| Check | Result |
|---|---|
| `emitter_marker_load >= 0.5` | `BLOCKED(contaminated)` |
| calibration too thin to compute variances | `BLOCKED(uncalibrated)` |
| between-frame / within-frame variance `>= 4` | `valid` |
| ratio comparable to 1 | `UNKNOWN_measurable`: the probe reads the person, not the frame |

**Loop.** `FrameProbeSession.next_probe()` selects the unspent valid probe with the greatest separation of the remaining frame set (expected remaining size under a uniform prior; no importance weighting). `observe(probe_id, senses)` reads the collapse as `collapsed`, `held`, or `partial` and narrows to the frames consistent with every observed sense; frames a probe does not speak to survive it. The session stops on confirmation (one frame), on `UNKNOWN_measurable` (contradiction, or no valid probe separates the rest), or on `BLOCKED(probe_budget)`. `result()` returns the frame estimate, the remaining set and the probes spent.

**Identity model.** `grade_identity()` reads three behavioural observations and nothing interior: cost paid at a frame boundary, prior frames defended after exit, context-variance reported as conflict. All high reads `fixed_position`; all low reads `instrument`; anything mixed or unobserved is `UNKNOWN_measurable`. A graded model always arrives with `identity_null_branch_set()`: what else produces the same three observations, filed as an open, untested `BranchSet`.

**Known failure, encoded.** `identity = instrument` read as inconsistency, evasion or masking, followed by a search for the "real" identity underneath. Same shape as assuming a value exists, finding none, and reporting absence instead of the wrong instrument. `underlying_position()` and `label_reading()` return `OUT_OF_ENVELOPE` tagged `WRONG_INSTRUMENT` for an instrument-graded subject; the registry is `KNOWN_FAILURES`.

**F addition.** `term_branch_set(probe)` files a term with N live senses as N branches with one origin pattern. `term_intake_queue(library)` orders terms by sense count: N senses raises priority, the same intake rule as mechanisms.

**Coupling record.** Does a model collapse an ambiguous term to one sense or hold all senses as jointly intended, one term, one turn. `CouplingLog` keeps one entry per model per update boundary; `coupling_record.json` is seeded with GPT holding on 2026-09-07.

```sh
python3 frame_probe.py gate library.json
python3 frame_probe.py run library.json --frames F1 F2 F3   # observed senses on stdin
python3 frame_probe.py identity --boundary-cost low --defended low --conflict low
python3 frame_probe.py intake library.json
python3 frame_probe.py coupling coupling_record.json
```

### `gap_instruments.py`

`gap_instruments.py` is evidence notation for coordination systems, physical limits, discrepancies and abstentions. Every evidence field carries a status (MEASURED / ESTIMATED / UNKNOWN / GAP), a source, a unit and an uncertainty. MEASURED and ESTIMATED require a source. `validate()` returns the unresolved lines and assigns no verdict. An axis that was never recorded counts as NOT_RECORDED, which is kept apart from GAP. An unknown count is `None`, never 0. It is the Simulators `gap-instruments/` instrument reshaped to this repository's conventions: str Enums, frozen records and `to_dict` / `from_dict`. It ships without that instrument's PROPOSED example instances. `tools/gap_instruments.py` is a byte copy of the Simulators working copy. Since 2026-10-27 that copy carries three additions the form here does not: `limit_basis` on a physical limit (unknown counts as GAP), `CalibrationRecord` (scored only after a target match; a mismatch is logged, not an error) and `ConfoundRecord` (meaning deferred until a control).

```sh
python3 gap_instruments.py --claim "..."     # five-axis question template; no text -> exit 2
python3 tools/gap_instruments.py --selftest  # the Simulators form
```

### `de_weld.py`

`de_weld.py` splits an evaluative term, in the sentence it is used in, into declared axes: descriptive, moral, quality, abundance, aesthetic, harm, and other (an unnamed slot stays void). Each axis carries a claim, a scope (who, where, when, use), evidence and a status (OBSERVED / DERIVED / PROPOSED). The caller declares the axes; the tool reads only those declarations and never the term string, so there is no word list.

- The term class is derived, not assigned. It is thin (evaluative claims only), thick (a descriptive claim and an evaluative one), descriptive, value-associated (descriptive, with a valuation from context), or unclassified (nothing declared). Each class comes with a `rule` string.
- Every pair of axes is reported. The relation is independent, coupled or conflicting where declared. A pair that was not declared reads `undeclared`, never independent.
- Residue records what is contested as of a date and whether it needs science, engineering or audit.
- A thin term used in a judgment flags `ungrounded_evaluation`. If the record does not say whether the term was used in a judgment, nothing is flagged and the rule says so.
- Whether the descriptive claim cites evidence is reported separately, as PRESENT, VOID or NO_DESCRIPTIVE_CLAIM.
- The record keeps every slot and lists the void ones.

`de_weld_seeds.py` holds five CONSTRUCTED seed cases. They are model-authored readings, all PROPOSED, with invented sentences and no cited evidence: "good weapon", "artist", "efficient", "neutral" and "safe".

```sh
python3 de_weld.py seeds         # render the five seeds
python3 de_weld.py input.json    # Input record(s) -> DeWeld record(s) as JSON
```

### `tools/narrative_check.py`

`tools/narrative_check.py` + `tools/NARRATIVE_CHECK.md` are a byte copy of the Simulators `tools/` pair (moved there 2026-11-02 from AI-Consciousness-Sensors `healing/`). Twelve structural markers for a pitch, transcript or own draft, each with its question, observable signal and the case where the flag is innocent. It reports structure and never a truth verdict; a flag means "check this part separately". Edit the Simulators copy and re-copy; do not edit this one in place.

```sh
python3 tools/narrative_check.py --markers   # the twelve markers
python3 tools/narrative_check.py --selftest
```

### `observer_position_control.py`

`observer_position_control.py` asks whether the maladaptive / adaptive label is set by the behaviour described or by whether the describer stands inside the population described. It is label extraction over a published corpus, not new observation, and the module ships **no corpus and no source list**: coding records are hand-authored input, coded blind. A synthetic corpus generator with planted structure exists only to check the arithmetic.

```text
behaviour, held fixed:   high-cost avoidance of neutral novelty + no test phase + arousal that does not clear
positions:               1 human → non-human species   2 human → out-group humans   3 human → own population
per source:              label class · attributed cause · adaptive account supplied/assumed/absent ·
                         null offered · test proposed · decade · literature type · intensity · blind behaviour code
```

The prediction is registered in the module before any run (position 1 → pathology / artifact, position 2 → pathology or deficit, position 3 → need / adaptation with the account supplied retroactively) and is reported against the result, never returned as it.

**Nulls, in order.** (a) The main null runs first: if the blind behaviour code differs across positions beyond a declared spread, the label difference is justified and the control returns nothing; records not matching the full pattern are excluded from every later step. Then the effect (pathologising rate in position 1 minus position 3) is stratified by (b) decade, (c) literature type and (d) coded intensity, each with Mantel-Haenszel weights, and jointly. The residual is what survives all four; when the joint strata are too thin the weakest single stratification stands in and is labelled as such.

| Outcome | Meaning | Return class |
|---|---|---|
| `observer_indexed` | residual effect survives nulls a to d | `SCORED(residual)` |
| `no_effect` | raw effect below `effect_min` | `SCORED(0)` |
| `confounded` | a stratifier removes the effect, or position does not overlap it enough to compare within | `UNKNOWN_measurable` |
| `behavior_differs` | null a fired; nothing returned | `UNKNOWN_measurable` |
| `UNKNOWN_measurable` | source count too thin somewhere | `UNKNOWN_measurable` |

Every threshold is declared on `ObserverPositionControl`; the docstring states what the file cannot distinguish (position from competence, coding bias in the input, an observer effect from a selection effect in how sources reached the corpus).

```sh
python3 observer_position_control.py prediction
python3 observer_position_control.py synthetic --effect 0.6              # planted effect survives
python3 observer_position_control.py synthetic --literature 1.0          # planted confound is caught
python3 observer_position_control.py run corpus.json                     # a hand-coded corpus
```

### `rendering_audit.py`

`rendering_audit.py` audits one rendering into English: what the English kept, dropped, changed or added relative to the original, and which languages it passed through on the way. The caller declares the source unit, the English as used and where, the transmission chain (one link per hop, with the agent and whether it was a human, a published translation, a machine tool or a model), a literal gloss, the features of the source (with evidence and status) and of the English, unranked alternatives, and how many source terms share this English (and the reverse). It reports each divergence with the rule that found it: KEPT / DROPPED / CHANGED / UNDECLARED / ADDED per feature, MANY_TO_ONE and ONE_TO_MANY, CHAIN_BROKEN, RELAYED_VIA, AGENT_UNKNOWN, SINGLE_RENDERER. It never translates, knows no language, and never ranks renderings; a missing rendering entry (UNDECLARED) is kept apart from a declared empty one (DROPPED); a relay never counts as an independent origin; a caller's "not interpretable" mark passes through untouched. Fixtures are CONSTRUCTED with invented language labels.

```sh
python3 rendering_audit.py selftest
python3 rendering_audit.py fixture > input.json   # constructed, invented labels
python3 rendering_audit.py evaluate input.json
```

### `truth_cost_map.py`

`truth_cost_map.py` asks whether telling the truth was penalised when a record was written (religion, culture, era, social acceptability, legal or economic risk, a family secret). A record written under that penalty takes the label and looks clean; its error points in the direction of the penalty, so more records do not average it out. The module reads one hand-authored record and returns where to widen the error bars and where to look first. It does not decide what is true and ships no table of likelihood ratios.

```text
penalty per axis (LOW/MED/HIGH/VOID) -> bias direction -> WIDEN | NORMAL  (no REMOVE: the record is always returned)
priority DERIVED: HIGH penalty and citation load >= declared floor -> FIRST   (a hand-set priority is refused)
evidence: LR range per item; shares the bias -> excluded; same basis -> grouped, never multiplied; LR VOID -> skipped
odds: prior ABSENT -> likelihood ratios only; prior with a source -> posterior RANGE vs threshold declared in the record
every field: OBSERVED (source) | DERIVED (rule) | INFERRED (thinness 1-3) | ABSENT (VOID, never 0)
```

Failure modes, each carried as a flag or a guard: F1 anachronism, F2 penalty is not compliance, F3 opposing penalties, F4 an outside instrument that shares the bias, F5 recursion, F6 survivorship, F7 the flag used to dismiss testimony wholesale, F8 citation load counted on a biased literature, F9 double counting, F10 hand-set priority, F11 a prior filled from a corpus median, F12 a consolidated tradition (two traditions merged openly, such as Friday candles made at home that also serve as morning light, produce the same residual practice as one tradition concealed under a label; unless consolidation was ruled out, that evidence's range is widened to include 1).

```sh
python3 truth_cost_map.py selftest
python3 truth_cost_map.py fixture > record.json      # synthetic fixture, labelled as such
python3 truth_cost_map.py evaluate record.json
```

### `premise-traceability/register_map.py`

`register_map.py` (in `premise-traceability/`, outside the module glob) holds declared claims as **layers** and refuses to combine layers whose declarations do not permit it. The pattern is ported from GIS, where a layer will not load without projection and datum, blank is a value, and a map that coarsens silently is the failure mode. The tool does not rank, judge truth, or infer.

```text
required on every layer:   measurand · range · instrument (including scaffold / harness, the datum) · grade · resolution
grades (6):                MEASURED_PRESENT · MEASURED_ABSENT · MEASURED_DISCARDED (needs discard_rule) ·
                           UNMEASURED · UNDERPOWERED · IMPOSED (needs reason)
blanks are values:         NODATA (region exists, not measured)   NOTFOUND (region measured, nothing there)
```

A layer missing any required field raises `LayerDeclarationError` naming **every** missing field. A field may instead carry the sentinel `UNDECLARED`, which is a declared absence and is kept as data. `MEASURED_DISCARDED` without a `discard_rule`, or `IMPOSED` without a `reason`, loads but is flagged: handling occurred and was not declared, which the reader should treat as worse than `UNMEASURED`.

| Function | Returns | Rule |
|---|---|---|
| `load_layer(dict)` | `Layer` or raise | no default, no guess, no warn-and-continue |
| `can_join(a, b, relations=())` | `COMMENSURABLE` · `UNJOINED(measurand)` · `INCOMMENSURABLE(field)` · `UNDECLARED(field)` | measurand, range, grade, then **instrument last**. `UNJOINED`: different measurands with no declared `Relation`, join not yet possible and closable when the bridging measurement is declared. `INCOMMENSURABLE`: do not join. The three non-joins never collapse into one; the full field table is returned |
| `project(layer, target)` | `Layer` graded `MEASURED_DISCARDED` | coarsen only, integer factor only; every dropped cell is a `Discard` with its rule attached |

`UNJOINED` is a property of the layer pair, never of a layer: the grade enum stays at six values. Every return is a structured record so a later directionality tool can read discards and blanks; directionality itself is not implemented here.

```sh
python3 premise-traceability/register_map.py load layer.json     # refuse or render; NODATA blank, NOTFOUND '-'
python3 premise-traceability/register_map.py join a.json b.json --json  # structured join verdict
python3 premise-traceability/register_map.py project layer.json --to 4  # coarsen; discards listed with rules
```

## Example

```python
from branch_set import (
    Branch,
    BranchSet,
    PredictionElsewhere,
    RecordPresence,
    RecordState,
    SuppressionCause,
)
from preference_free_rank import (
    CriterionName,
    CriterionSpec,
    Direction,
    rank_branch_set,
)

branches = BranchSet([
    Branch(
        id="g-1",
        generator="shared transport bottleneck",
        origin_pattern="cell-biology",
        predicted_divergence="signal changes before bulk concentration",
        discriminator="measure transport latency",
        cost=2.0,
        suppression_cause=SuppressionCause.PRIOR,
        predicts_elsewhere=[
            PredictionElsewhere(
                pattern="matching lag",
                domain="ecology",
                already_in_record=RecordPresence.UNKNOWN,
                record_state=RecordState.INSTRUMENT_EXISTS_UNRUN,
            )
        ],
    )
])

# Lossless JSON transport.
restored = BranchSet.load(branches.serialize())
assert restored == branches

# Triage prints: instrument_exists_unrun -> answerable_now
triage_results = restored.triage()

criteria = [
    CriterionSpec(
        name=CriterionName.BITS_RETURNED_PER_ENERGY,
        direction=Direction.MAXIMIZE,
        valid_envelope=lambda branch: branch.cost > 0,
        out_of_envelope="undefined at zero discriminator cost",
        measure=lambda branch: len(branch.predicted_divergence) / branch.cost,
    )
]
ranking = rank_branch_set(restored, criteria)
print(ranking.fronts)
```

Detecting rank from a point cloud instead of declaring it:

```python
from rank_detector import RankDetector, thick_manifold

points = thick_manifold(3000, 1, 3, thickness=0.1, seed=2)
result = RankDetector().detect(points)         # prints the null construction first
print(result.outcome.value, result.rule)       # activation, step ... at k_step≈0.1
print(result.activated.direction)              # the activated direction
print(result.to_criterion_result().return_class)  # ReturnClass.VARIABLE_UNIDENT
```

## Validation

Run the dependency-free test suite from the repository root:

```sh
python3 -m unittest discover -s tests -v
```

## License

[CC0 1.0 Universal](LICENSE). No attribution is required.

## Finds-by (ALIAS_PROPOSED, 2026-11-09): frame_probe
Note 2026-11-09: added by WORK ORDER TOOL FINDER part 1; aliases derived from this
tool's stated scope only. Index: Simulators `TOOL_FINDER/TOOL_FINDER.md`.

- estimate which frame a reader is using
- probe selection for frame
- frame collapse reading
- avoided term: AVOIDED_TERM_UNSTATED
- measures: "Frame estimation by probe selection and collapse reading."
- breaks when: "This module contains no probe generator."

## Finds-by (ALIAS_PROPOSED, 2026-11-09): observer_position_control
Note 2026-11-09: added by WORK ORDER TOOL FINDER part 1; aliases derived from this
tool's stated scope only. Index: Simulators `TOOL_FINDER/TOOL_FINDER.md`.

- label depends on who describes
- insider vs outsider describer
- pathologising label by describer position
- avoided term: AVOIDED_TERM_UNSTATED
- measures: "Observer-position control: is a label set by the behaviour or by the describer?"
- breaks when: "This module ships NO corpus and NO source list"

## Finds-by (ALIAS_PROPOSED, 2026-11-09): rank_detector
Note 2026-11-09: added by WORK ORDER TOOL FINDER part 1; aliases derived from this
tool's stated scope only. Index: Simulators `TOOL_FINDER/TOOL_FINDER.md`.

- real new dimension vs resolution artifact
- null construction before reading
- intrinsic dimension vs scale
- avoided term: AVOIDED_TERM_UNSTATED
- measures: "Detect a rank change from a dim(k) curve instead of declaring one."
- breaks when: NO_STATED_LIMITS


<!-- independent-audit-project-v0.1 -->
## Independent audit project

Note 2026-12-01: This repository is linked to the [Independent Code Audit, Anchor Resilience and Historical Precedence Protocol v0.1](https://github.com/JinnZ2/JinnZ2/blob/main/AUDIT_PROTOCOL.md) — **PROPOSED**. See the [oldest-first progress list](https://github.com/JinnZ2/JinnZ2/blob/main/audit/REPOSITORY_STATUS.md) and [this repository’s current state](audit/PROJECT_STATUS.json). Publication is not audit completion or independent verification; original artifacts and registered baseline history remain intact.
<!-- /independent-audit-project-v0.1 -->
