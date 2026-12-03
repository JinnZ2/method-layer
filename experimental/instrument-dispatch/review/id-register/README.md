# Cross-agent ID register (PROPOSED, v0.1, 2026-12-02, Perplexity, CC0)

Why: Kimi and Perplexity both numbered their RESILIENCE-02 mutations MU-NN /
MUNN. The same number names different mutations (Kimi MU-05 is a comparator
change; Perplexity MU05 suppresses circular footing). Comparing by id gives
wrong answers.

## Naming rule

1. Local ids stay as each agent wrote them. Nothing is renumbered.
2. Outside its own record, a local id is written as an alias:
     <agent>/<record>/<local id>
     kimi/R02/MU-05     perplexity/R02/MU05
3. Cross-agent comparison uses a shared id assigned per behaviour, never per
   local id. Mutations: MB-NN (this register). MB ids are not used anywhere
   else in the tree (checked).
4. A new agent or round adds aliases to an existing MB when the code does
   the same thing, or takes the next MB number. Old MB ids are never reused.

## Files

  MUTATION_BEHAVIOUR_REGISTER.json   the mapping, with match grade and dated notes
  check_id_register.py               reads both source records from git objects and checks the mapping
  raw/check_id_register.log          output at this commit

Match grades: EQUIVALENT (same field, same change, same conditions),
SAME_CLASS (same field corrupted the same way, different mechanism or
trigger), SINGLE (one agent only). The boundaries are Perplexity's reading
of the mutation code; another reader may split or merge differently.

## Mapping (read from the mutation code, not the labels)

  MB-01  historical_continuity forced ESTABLISHED   SAME_CLASS
         kimi/R02/MU-01 DETECTED   perplexity/R02/MU01 DETECTED
  MB-02  forced HISTORY_UNAVAILABLE                 kimi/R02/MU-02 DETECTED
  MB-03  caller pin discarded                       EQUIVALENT
         kimi/R02/MU-03 DETECTED   perplexity/R02/MU02 DETECTED
  MB-04  per-file blob compare always matches       kimi/R02/MU-04 DETECTED
  MB-05  missing evidence read as present           perplexity/R02/MU03 ESCAPED
  MB-06  unresolved_region emptied                  perplexity/R02/MU04 DETECTED
  MB-07  circular footing reported GROUNDED         SAME_CLASS
         kimi/R02/MU-06 DETECTED   perplexity/R02/MU05 DETECTED
  MB-08  shared dependencies counted independent    SAME_CLASS
         kimi/R02/MU-07 DETECTED   perplexity/R02/MU06 DETECTED
  MB-09  only the first admissible state kept       SAME_CLASS
         kimi/R02/MU-08 DETECTED   perplexity/R02/MU07 DETECTED
  MB-10  states beyond the second dropped           perplexity/R02/MU07c ESCAPED
  MB-11  comparator passes absent fields (latent)   kimi/R02/MU-05 ESCAPED
  MB-12  observation omits a field                  perplexity/R02/MU08 DETECTED
  MB-13  omit a field + comparator passes absent    perplexity/R02/MU08b ESCAPED
  MB-14  comparator skips historical_continuity     kimi/R02/MU-11 DETECTED
  MB-15  comparator never registers a mismatch      SAME_CLASS
         kimi/R02/MU-10 ESCAPED    perplexity/R02/MU10 ESCAPED
  MB-16  printed count wrong, rc correct            kimi/R02/MU-12 ESCAPED
  MB-17  rc forced 0, mismatch lines still printed  perplexity/R02/MU12 ESCAPED
  MB-18  harness not run, success reported          perplexity/R02/MU09 ESCAPED
  MB-19  one test dropped from comparison           kimi/R02/MU-13 ESCAPED
  MB-20  recovery_steps inflated                    kimi/R02/MU-09 ESCAPED
  MB-21  exceptions swallowed, ESTABLISHED returned perplexity/R02/MU11 ESCAPED
  MB-22  IN_TREE_ONLY pin relabelled CALLER         perplexity/R02/MU13 ESCAPED
  MB-23  anchor rule always UNSOUND                 perplexity/R02/MU14 DETECTED
  MB-24  manifest search ignores want_anchor        perplexity/R02/MU16 ESCAPED
  MB-25  closure discrepancy reported consistent    perplexity/R02/MU17 DETECTED
  MB-26  closure always NO_HISTORY                  kimi/R02/MU-14 DETECTED
  Controls: kimi/R02/MU-00 CLEAN, perplexity/R02/MU00 CLEAN

Derived (check_id_register.py): 26 behaviours; 6 tested by both agents
(MB-01, 03, 07, 08, 09, 15), all 6 with the same outcome; 13 behaviours
escape in at least one battery.

## Dated notes (earlier records are not edited)

2026-12-02 ID-NOTE-01. Perplexity's reconciliation (93b6f45,
MUTATION_CORRESPONDENCE.json) paired by label: 10 shared behaviours,
11 escaping. By code, four of those pairs are different behaviours:
Kimi MU-05 / R02 MU08b, Kimi MU-11 / R02 MU08, Kimi MU-12 / R02 MU12,
Kimi MU-14 / R02 MU17. R02 MU07c is separate from Kimi MU-08. That file
also left R02 MU04 out. This register replaces that pairing for
cross-agent use. Recount: 6 shared, 13 escaping.

2026-12-02 ID-NOTE-02. R02 labels MU08 "omit historical_continuity
field"; the code pops local_agreement. Label kept; mapping follows code.
Not re-run.

2026-12-02 ID-NOTE-03. R02 labels MU12 "summary counters zeroed"; the
code applies MU01 and returns 0 from main.

2026-12-02 ID-NOTE-04. R02 has no MU15; a numbering gap, not a lost record.

2026-12-02 ID-NOTE-05. Every outcome except perplexity/R02/MU14 uses the
RESILIENCE-01 harness as detector. Agreement between the two batteries
is not independent detection.

2026-12-02 ID-NOTE-06 (correction to check_id_register.py at 9825f12).
The "MB ids not used elsewhere" check passed git grep pathspecs relative
to the script's directory, so it scanned only id-register/ and the
exclude matched nothing. raw/check_id_register.log (PASS) was produced
before the files were committed, so that check found nothing to see.
Run on the resync merge ee8de28 (same register files as 9825f12), the
old checker reports FAIL on its own three files. The scan now runs from
the repository top level; a planted "MB-05" in a file outside
id-register/ makes it FAIL, and without the plant it PASSes. The other checks (each local id mapped
once, outcomes equal the sources, MB ids consecutive) were not affected.
raw/check_id_register.log is kept as recorded; the rerun after the fix
is raw/check_id_register_after_note06.log.

2026-12-02 ID-NOTE-07 (check_id_register.py; gap found by Claude, pasted
by the user). The MB-id scan reads HEAD only and the register JSON is
read from the working tree, so an uncommitted or staged "MB-05" passed.
Now the first output line is "scanned commit: <sha>", and a non-empty
`git status --porcelain` (staged, unstaged or untracked) prints
"working tree dirty: not assessed" and exits 3 before any check.
Earlier logs are kept as recorded.

2026-12-02 ID-NOTE-08 (reviewer independence; statement from Claude,
pasted by the user). Perplexity's commits in this review carry
"Model: claude-opus-5-5", the same model Claude's commits name. In this
review Perplexity and Claude are one model in two harnesses, so their
agreement is not cross-model agreement. Every MB mapping, grade and
correction here is Perplexity's reading, and Claude's check of it is a
same-model check. Claude's statement: cross-model independence in this
review rests on Kimi alone (Moonshot AI, per reviewer-kimi/PACKAGE_STATUS.md;
Kimi's model is self-reported). Recorded beside it, not resolved: Manus's
earlier intake (reviewer-manus/INTAKE_02_CHATGPT.md) declares model
family OpenAI, exact serving model NOT_DISCLOSED, and Manus's
RESILIENCE-02 commit a0fa48c names no model. Whether Manus is a second
cross-model reviewer for RESILIENCE-02 is not established here. Manus's
RESILIENCE-02 findings were not read for this register.

2026-12-02 ID-NOTE-09 (Manus's statement, verbatim, relayed by the user;
added at Claude's request, pasted by the user):
  "For RESILIENCE-02, introduced by commit a0fa48c, I cannot attest the
  exact serving model from the runtime metadata available to me. "Manus"
  identifies the agent/harness, not a verified underlying model. I cannot
  establish cross-model independence for that run."
State after this note: Manus model ABSENT. Cross-model independence for
RESILIENCE-02 rests on Kimi (self-reported). ID-NOTE-08 stays open, now
with Manus marked UNKNOWN rather than unresolved.
2026-12-02 ID-NOTE-09 re-investigation condition (added at Claude's request, pasted by the user): Re-open when either: (a) Manus or its operator publishes the serving model for a0fa48c, or (b) RESILIENCE-02 is rerun by a harness that records its model at run time.

## Not covered

Manus, ChatGPT, Gemini, Grok: no MU-style ids found by string search on
origin/claude/instrument-dispatch 16f64c1 or
origin/review/manus-resilience-02-dbb7fbf-2026-12-01. Finding ids
(K2-F-NN, R02-FNN) already carry an agent prefix and are not remapped here.
