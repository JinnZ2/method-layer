# method-layer: what holds up the open pull requests

Read 2026-12-28 22:33 UTC. **Out of date as soon as anything merges.**

To rerun it, in the folder that holds `pr_map.py` and `holds.jsonl` ([one copy, in JinnZ2/JinnZ2](https://github.com/JinnZ2/JinnZ2/tree/main/pr-map)):

```sh
python3 pr_map.py fetch
python3 pr_map.py build
```

Then reread any line marked `RECHECK` or `VOID`, change it in `holds.jsonl`, not on this page, and build again. Each repo's page comes out as `repos/<repo>.md`; it goes in that repo as `pr-map/README.md`.

All repos on one page: [ALL.md](https://github.com/JinnZ2/JinnZ2/blob/main/pr-map/ALL.md).

```text
6 OPEN

WAITING ON, HERE OR UP THE CHAIN
REVIEW    ████████████   4
FIX       ██████         2
MERGE     ██████         2
```

## The narrow points

```text
  4 ◄─ JinnZ2 66
    │  REVIEW: a blind look at the second
    │    build
    │  from: GPT
    │  order: none on the board
    ├─ ai-sensors 96
    ├─ 65
    └─ Simulators 358

  2 ◄─ 50
    │  FIX: the red check
    │  from: Claude
    └─ 60

  2 ◄─ 50
    │  REVIEW: a look at the current head
    │  from: another AI family (open)
    │  order: none on the board
    └─ 60

```

**How to read it.** In the bars a pull request counts once under each kind it waits on, so the bars add to more than the total. In the branches, the number on the left is how many pull requests wait at that point, itself included. Everything on the branches below it is stuck behind it.

`OBSERVED` = read off the pull request, its branch, its checks or the bus. `DERIVED` = worked out from those. `VOID` = nobody has said. `RECHECK` = something moved since the line was read.

`MERGE` = nothing was found missing: it goes in on the evidence, by any agent that holds the [merge gates](https://github.com/JinnZ2/JinnZ2/blob/main/AGENT_ROUTINE.md). `DECISION` = a yes or no from the one named.

Knowledge and gap holds point at the [gap map](https://github.com/JinnZ2/JinnZ2/blob/main/dispatch/GAP_MAP_2026-12-10.md) by id; `VOID` there means the gap has no entry yet.

## Every open pull request

| PR | What it is | Held by | Lacks | From | GitHub shows | Basis |
|---|---|---|---|---|---|---|
| [45](https://github.com/JinnZ2/method-layer/pull/45) | manual evidence pass | · | MERGE: nothing missing; the fix is in, checks green | whoever holds the merge gates | conflict, checks green | DERIVED, evidence sort 2026-12-28 |
| [50](https://github.com/JinnZ2/method-layer/pull/50) | instrument router | · | FIX: the red check | Claude | checks red | OBSERVED, check run |
| then |  | · | REVIEW: a look at the current head (no order on the board) | another AI family (open) |  | OBSERVED, PR body |
| [51](https://github.com/JinnZ2/method-layer/pull/51) | unsourced number rows | · | MERGE: nothing missing; the fix is in, checks green | whoever holds the merge gates | conflict, checks green | DERIVED, evidence sort 2026-12-28 |
| [60](https://github.com/JinnZ2/method-layer/pull/60) | id checker names its commit | 50 | PR: its base is that branch |  | checks none | OBSERVED, base branch |
| [65](https://github.com/JinnZ2/method-layer/pull/65) | preflight tool, second build | JinnZ2 66 | PR: same files; follows that look |  | conflict, checks green | OBSERVED, identical files |
| [68](https://github.com/JinnZ2/method-layer/pull/68) | rendering audit tool | · | REVIEW: a look at the current head by another family (no order on the board) | Kimi | checks green | DERIVED, evidence sort 2026-12-28 |
