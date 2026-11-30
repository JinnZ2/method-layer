# gap-search-snapshots

Orphan branch, 2026-11-30. Raw API response bytes for the weekly gap search
(`experimental/gap-organization/gap_search.py` on main), one folder per run, one commit per run.
Never merged into main.

Each `<run>/manifest.json` here is byte-identical to the committed
`experimental/gap-organization/search/weekly/<run>/snapshots/manifest.json` on main, which holds
the sha256 of every raw (decompressed) response. To verify and replay a run:

    python3 experimental/gap-organization/gap_search.py restore --run experimental/gap-organization/search/weekly/<run>
    python3 experimental/gap-organization/gap_search.py offline --snapshots experimental/gap-organization/search/weekly/<run>/snapshots --out /tmp/replay

`restore` refuses if the manifests differ or any sha256 does not match.
