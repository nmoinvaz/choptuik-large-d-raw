# I363-close12-sprite: the rest of sector 12 and sector 13 of the circle |x| = 12, K = 16 (not closed)

Machine: Fly sprite, x86-64 Linux, 8 cores shared. Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/363
Code: branch wip/i363-close12 of choptuik-large-d, from ae6bf8329. Walks 2026-12-23 07:50 to 15:28 UTC (clock `date -u`).

| File | What it holds |
|---|---|
| `R12K16/sector_R12_K16_12.jsonl` | the 15 records of `I363-circle3-sprite`, the 5 new ones of `I363-s12-mac/walk.jsonl` (arc step 0.0125), then the walk to arg -1.41704 |
| `R12K16/sector_R12_K16_13.jsonl` | sector 13 run backwards from sector 14's last 6 records (`--rev --seed`), matching radius 0.22041 at every x, to arg -1.31709 (a detour off the circle at -1.1692 to -1.2514, radius up to 12.39) |
| `R12K16/sector_*_pilot.log`, `sector_*_loop*.log` | the logs of each pass (a pass is one `go --tmax`); `logs/loop*.log` the loop scripts' own logs, one per restart |
| `R12K16/stair_attempt/` | sector 13 first walked with r1_of(x) (0.9 r1): 53 points to arg -0.8234, then dropped (see the report) |
| `R12K16/winding_*.log`, `gap_hermite.log`, `summary.log`, `restart13_failed*.log` | the winding runs, the bridge of the gap, the cost summary, the replays of two failed steps |
| `controls/` | the control join of the unchanged records (bit for bit with the base's tables), the Newton cap test, the radius ramp tests, the winding selftests |
| `tools/` | the loop scripts and the small analysis scripts (`prog.py`, `summary.py`, `gap_hermite.py`, `captest.py`, `sidetime.py`, `partest.py`), the forecast |

Final walks (arg of x, the circle |x| = 12):

| Walk | Start | End | New accepted points | Failed steps |
|---|---|---|---|---|
| sector 12, forward | -1.54632 | -1.41704 | 115 | 35 |
| sector 13, backward | -0.78540 | -1.31709 | 162 | 35 |

The open gap between the two fronts is 0.0999 rad. Junction 12|13 was not made. The join, from solver/inner_stokes:
`python3 complex_amp_sector.py join 12 16 DIR --sectors=8,9,10,11,12,13,14,15 --mirror=2 --wrap=I363-r12-sprite/R12K16/sector_R12_K16_0.jsonl`
(DIR holds the sector files of `I363-circle3-sprite` for 8, 9, 10, 11, 14, 15 and of this folder for 12 and 13); it exits 1.
