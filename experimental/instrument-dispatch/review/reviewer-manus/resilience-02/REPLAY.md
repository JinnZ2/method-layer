# Safe replay and evidence resolution

**Never execute a preparation or audit script directly over this immutable delivered package or an original area directory if it can overwrite raw evidence. Never edit the frozen repository, original reviewer records or original expectations.**

## Verify delivery first

From the delivered package root, run `sha256sum -c SHA256SUMS`. The root register covers all final files except itself. Nested original area/reviewer checksum manifests are preserved historical records; they may reference original excluded scratch paths and must not be interpreted as newly valid relocated manifests.

Read `metadata/ORIGINAL_PATH_MAPPING.json` to resolve each original absolute file path into `package_relative`. Reports and JSON intentionally retain original execution paths, command arguments and raw/source references. A `#CASE-ID` suffix identifies a named record in the original JSON rather than necessarily a JSON Pointer. Root coverage evidence references give the original area catalog plus its JSON location.

Area metadata is under `areas/MANUS-xx/`; probe bytes under `probes/MANUS-xx/`; independent fixtures under `fixtures/MANUS-xx/`; raw evidence under `raw/MANUS-xx/`. Native files that originally lived beside scratch workers are under `raw/MANUS-xx/scratch-evidence/`. The map contains exact SHA256 values for copied originals. Original scratch repositories/full Git objects/bundles/caches are deliberately excluded.

## Fresh area replay

1. Create a new uniquely named directory outside this package and all original area roots. Copy the needed preserved probe, fixture and expectation records there. Keep the delivered package read-only, and preserve an initial copy hash register.
2. Use the original area report and its `probes/REPRODUCTION.md` or replay driver, where supplied, to identify required fixtures and environment limits. Some probes hardcode `/home/ubuntu/method-layer-resilience-02`, area paths, `phase1-source` or `repository`; adapt **only a new investigator harness copy** to the new workspace. Preserve the adaptation as a separate file/diff. Do not change frozen implementation source to make it pass.
3. Recreate `phase1/<area>`-style input layout if that harness expects it, mapping original `probes`, `fixtures`, `raw` and source references. Preserve copied expectations for comparison; do not re-execute exclusive-write expectation preparation against them. A replay is repeatability evidence, not original preregistration or additional model independence.
4. Rebuild synthetic repos from preserved fixture definitions and preparation code into a new scratch root. Do not use the delivered package as a Git working tree. Frozen source is available under `sources/phase1-source/`; required source bytes must match the recorded frozen hash.
5. For operations needing actual historical Git objects, independently obtain an authorized offline/full local clone and verify the exact frozen/starting/baseline pins. The package does not contain those objects. Repository acquisition stays separate from synthetic execution; no network during synthetic tests.
6. Recreate permission fixtures’ original modes from `metadata/PERMISSION_FIXTURE_MODES.json` **only in a fresh isolated fixture**. Packaged bytes are readable for integrity verification; this is not the original permission condition. Use the original non-root operating conditions for the denied-access test.
7. Retain new command/environment/start/end/streams/exits/traces, fixture/source hashes and any failed attempts in a new raw directory. Never replace the delivered original outputs or expectation corrections. Keep original-vs-replay differences separate.

Examples requiring adaptation, not direct execution over preserved areas:

- MANUS11’s `probes/MANUS-11/replay_cycles.py` creates unique replay subtrees in its expected area layout. Copy and adapt its root for a fresh workspace; it reads preserved expectations and reconstructs local fixture histories.
- MANUS04’s `audit_anchors.py` and `native_runner.py` require their own newly mapped `raw/subject_copy_path.txt` and immutable source copy. Do not rerun `independent_model.py` over preserved originals; its exclusive write should refuse.
- MANUS12’s workers take a case number and new scratch path. Retained case definitions, environment/limits and labelled baseline stubs govern interpretation. Python3.8 and production Simulators behavior are not established by replay on3.12.

## Phase2 replay

Copy `probes/phase2/reconcile_probe.py` and `audit_metadata.py` to a new workspace. Update their `ROOT`, `SCR`, `SRC`, `REPO` and reviewer-source locations in **those copied harnesses**. Supply byte-identical frozen source, official fixture bytes from `fixtures/reviewer-perplexity/`, and the preserved reviewer prefix checker. Use a fresh empty `SCR`: the targeted expectations are deliberately created with exclusive mode. The Phase2 probe will create its own synthetic local Git worlds, offline guards and raw artifacts.

Phase2 native official main is untouched source. Its trace captures line/call occurrences and observations; it does not prove all branches. Its direct worlds use an independent builder rather than subject `build()`. The two regression/obligation followups modify only in-memory copied observations, not expected fixtures or subject source. The preservation checker control runs in a fresh no-history directory and retains known original and replacement bytes.

The original before-fix reviewer logs cannot replay a missing pre-fix source. They remain attributed evidence, not a runnable historical implementation. A live fetch/network/other-runtime claim likewise requires separately acquired environment/evidence; offline local equivalents cannot supply it.

## Closure policy

Any replay failure stays INVALID/NOT_TESTED as applicable. A later fixed investigator harness does not erase its earlier output. Do not resolve OPEN contracts through a new observed implementation result, fixture agreement, reviewer count, final package hash or exit0 alone. Proposed subject corrections require separately authorized work. HOLD MERGE.
