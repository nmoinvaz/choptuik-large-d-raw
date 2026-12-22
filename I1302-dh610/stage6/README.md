# I1302-dh610/stage6: the stretched-grid walk on from W150 at M′ 384, every second point, W152-W198

Machine dh610 (Fedora 45, i7-12700, 20 threads). Issue https://github.com/nmoinvaz/choptuik-large-d/issues/1302.
Written and pushed before any run of `stage6.sh`.

Code: branch `wip/i1302-s6run` at 2ba677f2 (worktree `~/Source/t5-1302s6`): the walk's code 8cf6b120 plus `walk_s3.py`'s
`--stride`, `--M`, `--p3` and `--history_states` and the new `shift_history.py`. Kernel: `~/Source/venv-prab-L`, the walk's.
Every run is at nice 10.

## Why M′ 384 and every second point

The M′ check at W150 (`../stage5/mcheck150/`) passed S2 (r 0.018), so the walk may go on. Its other numbers say that M′ 320
runs out of harmonics soon:

| change M′ 256 → 320 → 384 | W102 | W126 | W150 |
|---|---|---|---|
| Δ(320) − Δ(256) | 4.06e-9 | 7.7e-10 | 9.39e-9 |
| Δ(384) − Δ(320) | 2.35e-11 | 5.60e-11 | 1.73e-10 |
| ratio of the changes, p₁ | 0.205 | 0.195 | 0.246 |
| ratio of the changes, p at node 0 | 0.171 | 0.153 | 0.201 |

M′ 320's error in Δ grew 2.4 and then 3.1 times in 24 points. The fields' ratio, for which the seed's registration took
0.3 as the bar, would pass it near W174. An M′ 384 solve at W150 took 6019 s on 12 threads, an M′ 320 one 5990 s on 9:
+34% of thread time. Taking every second point halves the solves, so a step in D costs about 33% less than in stage 5.

## Steps and bars (`stage6.sh`, unit `i1302-s6`)

1. The seed (`../stage5/mcheck150/m384s5_D3.006219_M384.npz`), W150's state resampled to M′ 384, and the states of W148
   and W146 that `../stage5/walk/points.csv` names must match `SHA256SUMS`.
2. `walk_s3.py --selftest` exits 0, its controls `delta0`, `order`, `p3` and `est` each exit 1.
3. `resample_tilted.py` puts W148 and W146 on M′ 384, every gate passing.
4. `shift_history.py` adds to them W150's change (solved − resampled). Its check on real states first: W126's change added
   to W150's resampled state must come closer to W150's M′ 384 solution, and `--mutate=sign` must exit 1.
5. The walk: `walk_s3.py --seed_k 199 --stride 2 --M 384 --k_end 151 --tag s6 --p3 5e-7`, 2 lanes of 10 threads, k 197 to
   151 (W152 to W198, D 3.00615625 to 3.00471875), at most 10 h a point. Bars P1, P2 and P4 are stage 3's. P3's bar is
   5e-7: the parabola's miss grows as the cube of the step, 8 times at stride 2, and it is a check of the branch and the
   start, not of the result.
6. An M′ check at W198 with M′ 320 and 512 after it. Until then the points have no error estimate (the column is empty).

If the Jacobian-reuse pilot on dh170 (`hp/i1302/lu_carry.py`) passes at distance 4 or more, the walk is stopped after a
pair and goes on with it.

## Forecasts (written before the run)

| quantity | forecast | range | basis |
|---|---|---|---|
| step 4, W150 from W126's change | error falls 2 to 5 times | > 1 | the changes grew 1.2 to 2 times from W126 to W150 |
| P1 | \|F\| about 2e-27, 1 Newton call a point | up to 1e-26, 1 or 2 calls | W150's M′ 384 solve: start 1.3e-4, 1 call, 1.6e-27 |
| \|F\| at the start | 1.8e-4 at W154, 4e-4 at W198 | up to 1e-3 | stage 5's 2.2e-5 at W150, 8 times |
| P3, \|Δ − Δ0\| | 6e-8 at W154, 3e-7 at W198 | up to 5e-7 | stage 5's 7.65e-9 at W150 with its growth, 8 times |
| margin_min at W198 | 1.44e-3 | 1.40e-3 to 1.47e-3 | stage 5 lost 5.5e-6 a point |
| Δ at W198 | 1.97284 | ± 1e-4 | stage 5's differences continued |
| time a point | 7100 s | 6500 to 8000 s | 6019 s on 12 threads |
| walk, 24 points | about 24 h | 21 to 27 h | 12 pairs |
