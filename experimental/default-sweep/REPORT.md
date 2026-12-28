Status: rerun 2026-11-30, co-authored (Claude Opus 5.5 with JinnZ2). Rules: work order "Default sweep, all JinnZ2 repos" (2026-11-10), INVENTORY ONLY: no code changed in any repo. Static (AST) scan; no code executed. NOT established: runtime reach, chains across functions/files, that every fill was found, or that any row is a defect. A row marks a fill site; it is not a finding about the fill.

# Default sweep: all JinnZ2 repos (rerun)

The first run's output (2026-11-10, 28 repos, verdict cores) was never posted to any repo, so this is a fresh run over all 104 public repos at the heads in `summary.json`.

```
repos scanned        104   (.py files: 7056; unparseable: 75)
fill sites           25930   live (not tests, not vendored): 25011
by category          VOID->VALUE 19805 · NUMERIC 3332 · ERROR-SWALLOW 1372 · SCOPE 322 · INTENT/ASSUMPTION 180
by reach             VERDICT 2498 · OUTPUT 4868 · BRANCH 3559 · INTERNAL 14086
by label             NONE 23947 · COMMENT 920 · LABELED 144
VERDICT + unlabeled  2385
chain links          4305   (default → default inside one function)
none found           Infrastructure-assistance, Prosthetic-arm-CNC, The-Curriculum-of-Everything-Earth-, dyed-fuel-diff, interdisciplinary-studies, temporal-consciousness-playground, tool-off-metrology
```

Note 2026-12-28 (OBSERVED, recounted from the files): the 4305 chain links are over all 25930 rows, tests and vendored code included. chains.json holds the live rows only: 1872 sources, 4243 links. The other 62 links start in tests or vendored code and are in the `feeds` field of defaults.jsonl.

Reach: VERDICT = feeds a verdict-named target or a branch that returns a literal · OUTPUT = reaches a return · BRANCH = decides an if/while test · INTERNAL. Rank order: reach, then unlabeled first, then chain degree, then category.

## Intent and scope fills that decide an output (unlabeled)

223 rows (Counter({'SCOPE': 143, 'INTENT/ASSUMPTION': 80})). Category is by keyword in the key/target name, so some rows are false hits (e.g. 'pharmacy' matches 'harm'). The full list is in defaults.jsonl. The first 60 by rank:

```
    2 VERDICT SCOPE  Geometric-to-Binary-Computatio github/claim_playground/cli.py:53  key 'scope_valid' absent -> ['meso']
   50 VERDICT SCOPE  Geometric-to-Binary-Computatio github/claim_playground/claim_tester.py:252  key 'reason' absent -> 'Unknown scale effect'
   83 VERDICT SCOPE  Living-Intelligence-Database   validation/grounding_inspector.py:227  key 'scope' absent -> {}
   84 VERDICT SCOPE  Living-Intelligence-Database   validation/scope_checker.py:136  key 'cross_domain_count' absent -> 0
   85 VERDICT SCOPE  Living-Intelligence-Database   validation/verify.py:50  argument min_scope_overlap not pas -> 0.2
  317 VERDICT SCOPE  Geometric-to-Binary-Computatio bridges/encode_state.py:125  argument domain not passed -> 'electric'
  318 VERDICT SCOPE  JinnZ2                         ontradiction/source_contradiction_probe.py:168  key 'domain_age_statistics' absent -> []
  319 VERDICT SCOPE  JinnZ2                         ojects/experiments/resonance_checkpoint.py:176  key domain absent -> 0
  320 VERDICT SCOPE  Keystone-Codex                 src/shadow_search.py:86  key 'domain' absent -> ''
  321 VERDICT SCOPE  Living-Intelligence-Database   ai_sanctuary.py:79  argument domain_hint not passed -> ''
  322 VERDICT SCOPE  Living-Intelligence-Database   validation/paradigm_verifier.py:21  argument domain_hint not passed -> ''
  323 VERDICT SCOPE  Living-Intelligence-Database   validation/paradigm_verifier.py:35  key 'evidence_type' absent -> ''
  324 VERDICT SCOPE  Living-Intelligence-Database   validation/paradigm_verifier.py:35  key 'time_horizon' absent -> ''
  325 VERDICT SCOPE  Mathematic-economics           iam_audit/run.py:103  key 'scope' absent -> {}
  326 VERDICT SCOPE  Noise-as-Information-Sensor    dashboard/dashboard.py:37  key domain absent -> domain
  327 VERDICT SCOPE  Resilience-indigenous-worldwid architecture/regulatory_scope_audit.py:183  intent_check is None -> True
  328 VERDICT SCOPE  Simulators                     grounding-layers/integrated_stack.py:50  argument ontological_scope not pas -> 'any_WEIRD_human'
  329 VERDICT SCOPE  Simulators                     grounding-layers/l4_human.py:328  argument ontological_scope not pas -> 'any_WEIRD_human'
  330 VERDICT SCOPE  Simulators                     grounding-layers/l5_core.py:312  argument ontological_scope not pas -> 'human_cultural_artifact'
  331 VERDICT SCOPE  Simulators                     grounding-layers/l_epsilon_epistemic_v2.py:235  argument ontological_scope not pas -> 'any_measuring_entity'
  332 VERDICT SCOPE  Simulators                     grounding-layers/playground.py:330  argument ontological_scope not pas -> 'any_WEIRD_human'
  333 VERDICT SCOPE  Simulators                     law-audit-card/card.py:111  key 'jurisdiction' absent -> ''
  334 VERDICT SCOPE  Simulators                     law-audit-card/card.py:114  key 'scope' absent -> []
  335 VERDICT SCOPE  Sovereign-Octahedral-Mandala-S atlas/remote/g2b/bridges/encode_state.py:84  argument domain not passed -> 'electric'
  336 VERDICT SCOPE  infrastructure-stability-model audit/regulatory_scope_audit.py:190  intent_check is None -> True
  337 VERDICT SCOPE  stability-trigger-envelope     dashboard/dashboard.py:37  key domain absent -> domain
  338 VERDICT SCOPE  thermodynamic-accountability-f core/regulatory_scope_audit.py:191  intent_check is None -> True
  339 VERDICT INTENT AI-Consciousness-Sensors       lity-matrix/physics_grounded_protection.py:21  key 'expected_output' absent -> 0
  340 VERDICT INTENT AI-arena                       demo/playground.py:191  argument stated_intent not passed -> ''
  341 VERDICT INTENT Geometric-to-Binary-Computatio github/claim_playground/claim_tester.py:58  argument assumption_validator_acti -> True
  342 VERDICT INTENT Inversion                      scripts/audit/first_principles_audit.py:97  assumptions falsy -> []
  343 VERDICT INTENT Inversion                      ipts/geometric/geometric_audit_complete.py:489  assumptions falsy -> []
  344 VERDICT INTENT Simulators                     ity-framework/calibration/unified_audit.py:312  key 'assumptions' absent -> {}
  345 VERDICT INTENT Simulators                     ity-framework/calibration/unified_audit.py:312  key 'assumptions' absent -> {}
  346 VERDICT INTENT Simulators                     -resilience/floor_resilience/indicators.py:107  argument tag_extra not passed -> 'cuts ASSUMED'
  347 VERDICT INTENT Simulators                     gap-existence-cases/commit_store.py:111  commit.get('expect') falsy -> []
  348 VERDICT INTENT ai-human-audit-protocol        knowledge_archaeology/playground.py:206  argument stated_intent not passed -> ''
  349 VERDICT INTENT earth-systems-physics          xtraction_dynamics/interaction_taxonomy.py:205  argument resource_harmed not passe -> True
  350 VERDICT INTENT thermodynamic-accountability-f calibration/first_principles_audit.py:1108  assumptions falsy -> []
  351 VERDICT INTENT thermodynamic-accountability-f calibration/unified_audit.py:312  key 'assumptions' absent -> {}
 2499 OUTPUT  SCOPE  Rosetta-Shape-Core             src/rosetta_shape_core/query.py:140  key 'domain' absent -> ''
 2524 OUTPUT  SCOPE  AI-Consciousness-Sensors       sensors/adapters/AI_geometric_sensor.py:314  key 'cross_domain_linking_ratio' a -> 0.5
 2525 OUTPUT  SCOPE  Geometric-to-Binary-Computatio github/claim_playground/cli.py:73  key 'domain' absent -> 'general'
 2541 OUTPUT  SCOPE  Geometric-to-Binary-Computatio github/claim_playground/cli.py:61  key 'domain' absent -> data.get('domain', 'genera
 2542 OUTPUT  SCOPE  Geometric-to-Binary-Computatio github/claim_playground/cli.py:61  key 'domain' absent -> 'general'
 2613 OUTPUT  SCOPE  Rosetta-Shape-Core             src/rosetta_shape_core/query.py:63  key 'domain' absent -> ''
 2614 OUTPUT  SCOPE  Rosetta-Shape-Core             src/rosetta_shape_core/query.py:122  key 'domain' absent -> ''
 2615 OUTPUT  INTENT Living-Intelligence-Database   scripts/sovereign.py:114  key ont_type absent -> 'harmonic'
 2773 OUTPUT  SCOPE  Keystone-Codex                 src/fieldlink_export.py:88  key 'suggested_domain' absent -> ''
 2774 OUTPUT  SCOPE  Living-Intelligence-Database   validation/innovation_lab.py:440  argument novel_domain not passed -> ''
 2775 OUTPUT  SCOPE  Rosetta-Shape-Core             src/rosetta_shape_core/lid_import.py:186  scope.get('evidence') falsy -> {}
 2776 OUTPUT  SCOPE  thermodynamic-accountability-f judgment_registry/integrity.py:174  j.scope falsy -> {}
 2777 OUTPUT  INTENT Component-failure-repurposing- ne/examples/example_db_grounded_decider.py:91  key 'repurpose_options' absent -> []
 2778 OUTPUT  INTENT Inversion                      scripts/audit/audit_core.py:513  assumptions falsy -> []
 2779 OUTPUT  INTENT thermodynamic-accountability-f calibration/first_principles_audit.py:533  assumptions falsy -> []
 2975 OUTPUT  SCOPE  Keystone-Codex                 src/falsify.py:322  key 'min_entries_per_domain' absen -> 1
 2976 OUTPUT  SCOPE  Keystone-Codex                 src/fieldlink_export.py:98  key domain absent -> 'circle'
 2977 OUTPUT  SCOPE  Living-Intelligence-Database   validation/fixtures/run_fixtures.py:125  key 'scoped_ratio' absent -> 'absent'
 2978 OUTPUT  SCOPE  Living-Intelligence-Database   validation/fixtures/run_fixtures.py:126  key 'scoped_ratio' absent -> 'absent'
 2979 OUTPUT  SCOPE  Mathematic-economics           calibration/adaptation_debt.py:78  key domain absent -> 0.08
```

## Known case check (TAF, first run's ranks)
```
core/regulatory_scope_audit.py:191   intent: intent_check None → True (INTENT PRESERVED)  found: IFEXP_NONE/VERDICT/rank 338
core/automation_assessment.py:57    impact absent → 'helpful'                            found: DICT_GET/BRANCH/rank 10743
political_audit/substrate_audit.py:363   constraints for field absent → [] (vacuous pass)     found: DICT_GET/OUTPUT/rank 6923
calibration/provenance_corruption_detector_2026.py:131   type absent → no_source_attribution → 0.10           found: DICT_GET/VERDICT/rank 1640, DICT_GET/VERDICT/rank 1641
calibration/calibration_audit.py:202   removed absent → False                               found: DICT_GET/OUTPUT/rank 6809, DICT_GET/OUTPUT/rank 6810
```

## Most-connected chains (default feeding defaults, top 25 by fan-out)
```
Rosetta-Shape-Core/src/rosetta_shape_core/query.py:140                           lines                → feeds 18
Rosetta-Shape-Core/src/rosetta_shape_core/gap_scan.py:262                        f                    → feeds 18
Rosetta-Shape-Core/src/rosetta_shape_core/gap_scan.py:263                        a                    → feeds 18
Rosetta-Shape-Core/src/rosetta_shape_core/gap_scan.py:264                        c                    → feeds 18
Rosetta-Shape-Core/src/rosetta_shape_core/query.py:139                           lines                → feeds 18
Rosetta-Shape-Core/src/rosetta_shape_core/query.py:143                           lines                → feeds 18
Geometric-manifold-/scripts/fieldlink_export.py:259                              identity             → feeds 16
Mandala-Computing/mandala_runtime.py:2015                                        cap                  → feeds 14
Mandala-Computing/mandala_runtime.py:2016                                        cap                  → feeds 14
Rosetta-Shape-Core/data/training/generate.py:1770                                br1                  → feeds 14
Rosetta-Shape-Core/data/training/generate.py:1771                                br2                  → feeds 14
Rosetta-Shape-Core/src/rosetta_shape_core/entry.py:294                           gh                   → feeds 13
Rosetta-Shape-Core/src/rosetta_shape_core/explore.py:66                          ent                  → feeds 13
Emotions-as-Sensors/tools/generate_suite.py:95                                   entry                → feeds 12
Emotions-as-Sensors/tools/generate_suite.py:96                                   entry                → feeds 12
Emotions-as-Sensors/tools/generate_suite.py:97                                   entry                → feeds 12
Emotions-as-Sensors/tools/generate_suite.py:98                                   entry                → feeds 12
Component-failure-repurposing-database/scenario_engine/internal_substrate/intros wm                   → feeds 12
Component-failure-repurposing-database/scenario_engine/internal_substrate/intros cc                   → feeds 12
Component-failure-repurposing-database/scenario_engine/internal_substrate/intros db                   → feeds 12
Component-failure-repurposing-database/scenario_engine/internal_substrate/intros compute              → feeds 12
Sovereign-Octahedral-Mandala-Substrate-SOMS-/experiments/durability_register/fai cites                → feeds 12
Geometric-to-Binary-Computational-Bridge/github/claim_playground/cli.py:51       v_data               → feeds 11
Rosetta-Shape-Core/src/rosetta_shape_core/explore.py:67                          families             → feeds 11
AI-arena/src/knowledge_archaeology.py:143                                        consent              → feeds 11
```

## Per repo: VERDICT-reach and unlabeled
```
  470  Simulators
  248  Geometric-to-Binary-Computational-Bridge
  152  earth-systems-physics
  138  JinnZ2
  137  Sovereign-Octahedral-Mandala-Substrate-SOMS-
  132  Mathematic-economics
  107  thermodynamic-accountability-framework
   62  Mandala-Computing
   61  Rosetta-Shape-Core
   57  Living-Intelligence-Database
   56  explorative-math
   52  AI-Consciousness-Sensors
   44  curly-octo-happiness
   38  Component-failure-repurposing-database
   35  study-aperture
   34  Resilience-indigenous-worldwide
   29  Geometric-manifold-
   24  TRDAP
   23  Inversion
   22  PatternBridge
   22  planetary-conservation-framework
   21  Emotions-as-Sensors
   21  Resilience
   19  method-layer
   19  Keystone-Codex
   17  infrastructure-stability-model
   16  Polyhedral-Intelligence
   15  formula-audit
   15  Cyclic-programming
   15  geometric-to-binary
   14  ai-human-audit-protocol
   14  simulation
   14  hgai-geometric-systems
   13  metabolic-accounting
   13  BioGrid2.0
   12  AI-arena
   10  assumption_validator
   10  Mathematical-collapse-prevention-model
   10  chain-position-detectability
    9  stability-trigger-envelope
```

## Not covered
```
repos with no .py files  Infrastructure-assistance, Prosthetic-arm-CNC, The-Curriculum-of-Everything-Earth-, dyed-fuel-diff, interdisciplinary-studies, tool-off-metrology
unparseable files        75 (listed in summary.json; mostly .py files holding prose or Python 2)
private repos            experiments · gap-quantification-protocol (not read)
```
## Cross-repo copy: the TAF intent default lives in three repos

```
thermodynamic-accountability-framework  core/regulatory_scope_audit.py:191
infrastructure-stability-model          audit/regulatory_scope_audit.py:190
Resilience-indigenous-worldwide         architecture/regulatory_scope_audit.py:183
    intent_applicable = True if intent_check is None else intent_check(reg, sit)
```
TAF's A/B/C switch (`undeclared_intent`, PR #73, closed unmerged) exists in TAF only. In the other two copies, an undeclared intent still reads as "INTENT PRESERVED", unlabeled. OBSERVED (grep at the heads in summary.json).
