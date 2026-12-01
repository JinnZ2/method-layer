# Reproduction — MANUS-12

Do not run the batch initializers in place against existing retained scratch directories: they intentionally refuse to overwrite originals. All commands/environments are recorded in each scratch `worker.command.json`; direct native commands are in `native.command.json` for eight controls.

To repeat one original case, create a NEW directory beneath this investigator’s scratch, copy all eight files from the frozen source-only `experimental/anchor-provenance` directory into its `code/`, and run `PYTHONDONTWRITEBYTECODE=1 python3 probes/worker.py <numeric original case suffix> <new absolute scratch path>` under the recorded environment. `worker.py` constructs independent fixtures and confines its tempfile.tempdir to `<new root>/tmp`. Use supervisor/process-group wall limits from the saved command, not an unbounded shell call. The complete initial batch script is `run_cases.py`.

Supplemental probes use `supplement_worker.py <supplement number> <new root>`; initial wrapper bytes retained as `supplement_worker_initial.py`. Two corrected checkpoint reruns use `retry_worker.py 4/5 <new root>` with `M12_CORRECTED_CHECKPOINT=26/41`. Baseline dependency stubs under independent PR50 input repositories are explicitly synthetic stimuli, not frozen implementation repairs or actual baseline conclusions.

The early SIGINT and mid-operation SIGINT supervisors set a trace readiness checkpoint then send real SIGINT; they are instrumented deterministic timing probes. The real-stall supplement replaces only the external Git executable with a local stdlib sleep program, then externally kills the entire group after2s. Do not mistake external kill for native timeout recovery.

Original and supplemental expectation freezes predate their respective executions; checkpoint corrections are separate and predate retries. Never edit originals, official fixtures, frozen source/repository or another investigator’s files to reproduce these cases.
