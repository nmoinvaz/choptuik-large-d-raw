# I1326-macm3-lowzero: the low-frequency zero at (7.012, 0.5025) of the D = infinity selection, by harmonics M

Machine: macm3 (macbook-air-m3).
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1326

Code: branch
wip/i1326-lowzero of choptuik-large-d (`solver/inner_stokes/third_zero.py`, `solver/proof/m7_wind.py`,
`solver/proof/m7_zero_mp.py`, `solver/inner_stokes/low_zeros_by_M.py`). Records hold absolute paths under
`/Users/nathan/Source/out-1326x3/`, which is this folder.

| folder | holds |
|--------|-------|
| `m3new/` | M = 3: continuation to the new zero and its full Newton solves at radius 0.15 and 0.12 |
| `walk3/` | M = 3 tuned states along the line from x2 to the new zero (`walk.jsonl`) |
| `walk5/`, `walk5b/` | the same at M = 5 (`walk5b` goes on from `walk5/s7` with a looser tune tolerance) |
| `x2m5/` | control, x2 at M = 5: grid, count (`cells.csv`), planted zero, `locate`, full Newton at two radii |
| `m5new/` | first tries at M = 5 on the new zero from plain starts, none converged; `full_geo*` is a full Newton run |
| `new5/` | M = 5 grid and count around the new zero |
| `x1m5/` | x1 at M = 5 |
| `z2/`, `z3/` | full Newton at two radii of two more M = 5 zeros (`new5/locate2`, `new5/locate3` found them) |
| `m3b/`, `m3c/` | full Newton at two radii of two more M = 3 zeros |
| `line/`, `line3/` | M = 5 and M = 3 points where the large part of r1 vanishes, with two neighbours for its direction |
| `edge/`, `cross/` | M = 5 points on the boundary of the box A 6.0-7.3, omega/omega_inf 0.4525-0.5525; the count is `boxcount.py` (output `seed/box*.out`, sizes `seed/stats.out`) |
| `seed/` | M = 3 records of the Surface count (raw `I1326-surface-count`) used as starts |
| `bin/` | the shell and Python drivers that ran the commands |

`forecast.md` has the forecasts and their scores, `REPORT.md` the result.
| `line160/` | the M = 5 line point at A = 6.75 again at 160 bits |
| `bin/`, `seed/` | drivers (`bin/checks.sh` reruns the counts and the CSV script); seed and analysis scripts, outputs |
| `*.md`, `*.log` | the report and the forecasts; the list of solves and tunes with their exit codes |
