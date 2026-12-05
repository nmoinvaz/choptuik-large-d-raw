# I1209-dh170: does the sonic band reach the centre near D 3.030 (min over tau of c0 against D, the centre series' c0 dependence, the planted checks) (#1209)

Machine: dh170 (Fedora 45, i7-7700, 4 cores / 8 threads, 31 GB), run by the dh170 agent for t5. Issue:
https://github.com/nmoinvaz/choptuik-large-d/issues/1209

Result: `result.md` (written by `scripts/make_result1209.py` from `scripts/real1209.json`). Class CHARTS: min c0 stays at or above ~0.0098 down to D 3.030.

| file | role |
|---|---|
| `criteria.md` | pass rules, plants and what the verdict says, written before any real read; Amendments 1 and 2 (series definition 16:47 UTC; layout check and radius cross-check 16:53 UTC) before the runs they govern |
| `result.md` | the verdict, tables, the radius trend, the non-converged D 3.0300 read, what did not go as written |
| `states.txt`, `states.json` | the 49 states (roles chain, pair, variant, xchart, nonconverged), from file names and meta only |
| `plant1209.out`, `plant1209.json` | the planted checks (final run; exit 0) |
| `real1209.out` | the real read (final run, = `scripts/real1209_run2.out`) |
| `scripts/lib1209.py` | reader, fits and classifier |
| `scripts/plant1209.py`, `scripts/plant1209_run1.out`, `scripts/plant1209_run2.out`, `scripts/plant1209_mut_*.out`, `scripts/plant1209_<mutate>.json` | plants; run 1 is before Amendment 2; the five mutation controls each fail the items they target |
| `scripts/real1209.py`, `scripts/real1209.json`, `scripts/real1209_run1.out`, `scripts/real1209_run1.json`, `scripts/real1209_run2.out` | the real read; run 1 stopped on the first layout bound, run 2 is the final read |
| `scripts/layout_cause1209.py`, `scripts/layout_cause1209b.py` and `.out` | why the first layout bound failed |
| `scripts/step1_series.py`, `.out` | step 1: hp's centre series carries the c0^2 factor |
| `scripts/plan_bits1209.py`, `.out` | the seven plan-variant files are bit-equal to their chain files |
| `scripts/make_result1209.py` | writes `result.md` |
| `scripts/list1209.py` | writes `states.txt` |

Run from this folder with `~/Source/choptuik-1169-bump-venv/bin/python -I scripts/<name>.py`; the states are read from the paths in `states.txt` (the other raw folders of this repository and the code repository's `hp/data/lowD_states`).
