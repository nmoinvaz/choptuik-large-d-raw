# I364-j1close3-rev-sprite: raw output of the independent review of J1_close_M3 (#364)

Machine: Fly sprite (x86-64 Linux, 8 cores), 2026-12-23 21:14 to about 23:00 UTC. Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/364
Branch `wip/i364-j1close3-review` (base 89257bc46); note `proof/J1_close_M3_review.md`, script `solver/proof/j1_close_M3_rev.py`.

- `final/`: `run_all.sh`'s logs (`*.log`), `exits.txt` (every command with its exit code) and its JSON (`seg_r*.json`, `pts.json`).
- `sampling/`: the long runs of `G` (random phases and ascent, seeds 1 and 7), `Gball*` (model enclosures, K and splitP), `wpad*`, `margins_*.json`, `break.json`.
- `forecast.md`, `REPORT.md`.
