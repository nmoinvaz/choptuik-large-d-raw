# I1326-1326s5up: solution 5 on 48 points, D 45, 46, 47, 74 (stage states, logs, walk records)

Machine dh370-fedora. Issue https://github.com/nmoinvaz/choptuik-large-d/issues/1326. Branch wip/i1326-s5-up of
choptuik-large-d; table hp/data/points_1326s5up.csv made by hp/points_1326s5up_csv.py from `s/*/D*.npz.jsonl`.

- `s/w1` D 47 (48 points, kf 5 and 9 stages; kf 13 not run; the per-D cap ended it, files named D47.failed0*)
- `s/w6` D 74, `s/w7` D 45: kf 5 and kf 9 stage states and records; the kf 13 stage was stopped
- `s/dh610` D 46 stored state (kf 5) copied from I1326-owntails-fleet/dh610/grid_5
- `s/w2`, `s/w3`, `s/w4`, `s/w5`, `s/w8`, `s/w9`: stopped or failed runs (D 68, D 120, D 46 repeat, D 63, D 46 kf 9, D 250), logs only
- `sg/` sixth_grid tests on solution 5, `hk/` center checks (`chk.sh`, chk1.out has the rejected flag, chk2.out and chk3.out the results)
- `keep/` D 74 failure files; `all.out`, `forecast.md`, `RESUME.md`, `w.sh`, `starts*.txt` run scripts and notes
