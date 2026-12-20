# I1302-dh610/stage4: the stretched-grid walk below W102, after re-noding the tilted segment

Machine dh610 (Fedora 45, i7-12700, 20 threads). Issue https://github.com/nmoinvaz/choptuik-large-d/issues/1302.
Written and pushed before any run of `stage4.sh`.

Code: branch `wip/i1302-s4` at 8cf6b120 (worktree `~/Source/t5-1302s4`), main 03bcc798 plus two commits: `renode.py`
re-nodes a state with a designed chart on a stretched grid, `rechart.py` gives one a new chart, and `walk_s3.py` takes a
later seed. Kernel: `~/Source/venv-prab-L` (main 6cbb25ae's build, as stage 3's M′ check). Every run is at nice 10.

## Why stage 4 re-nodes

Stage 3 ended at W102 (D 3.00771875) because the next point would fail P2, with margin_min 4.055e-4 against a bar of
4e-4. The margin's minimum is at ξ 0.0055, just inside the tilted segment [0.005, 0.02], where the tilt's weight β is
about 0.02. No chart can lift it there. `rechart.py` on W102's own grid (pilots in `~/Source/s4-scratch`, not kept)
reaches only 4.34e-4 to 4.41e-4 at tapers 10 to 40. Deleting the node at 0.005 makes the segment [0.0025, 0.02], as
#1216 did with the node at 0.01. The pilot of that gives a model margin of 1.954e-3 (3.91 eps0, no raise) and a kernel
margin within 7.1e-10 of the model's.

## Steps and bars (`stage4.sh`, unit `i1302-s4`)

1. W102's state (`stage3/walk/w102s3_D3.007719_M320.npz`) must have sha256 3d73f560…72bfb.
2. `renode.py --taper 10 --tag rn4` (eps0 5e-4, kmax 80) into `rn/`: its checks C1–C4 must pass. Its controls
   `--mutate sign`, `zero` (C3) and `del_off` (C2) must each exit 1 (`ctl/`).
3. The seed: pilot.py solves `rn/rn4_D3.007719_M320.npz` at its D with stage 3's flags, 16 threads, at most 14 h, into
   `seed/`. `score4.py` scores it. Its control, W101's record in place of W102's (Δ 5.4e-4 apart), must exit 1:
   - S4a: converged, |F| ≤ 1e-20;
   - S4b: margin_min ≥ 4e-4 (P2's bar);
   - S4c: |Δ − Δ(W102)| ≤ 1e-9, 4 times W102's M′ 320 error estimate (2.47e-10, F762). Moving the segment's start
     changes the discretization, not the solution.
4. The walk: `walk_s3.py --seed_k 247 --tag s4 --k_end 223`, 2 lanes of 9 threads, at most 10 h a point, into `walk/`.
   It covers W103–W126 (k 246–223, D 3.0076875 to 3.00696875) with stage 3's bars P1–P4. Points 248 and 249 come from
   stage 3's `walk/points.csv`. Their Δ is shifted by the seed's change, Δ(seed) − Δ(W102). Their states are on 22 nodes
   and the seed is on 21, so they are not predictors, and W103 and W104 start as copies of the seed.
   - The `e320_estimate` column is an estimate, not a bound: log|e320| linear in D through the two M′ checks, W66
     (−6.692e-11) and W102 (−2.466e-10). F2's law missed W102 by a factor of 1.55 (F762) and is not used.
5. The walk stops at W126 for review. An M′ check at W126 (as stage 3's at W102) is planned after it, to score the
   estimate.

## Forecasts (written before the run)

| quantity | forecast |
|---|---|
| seed solve | 2 to 4 Newton calls, 1 to 2 h at 16 threads |
| S4c: \|Δ(seed) − Δ(W102)\| | 1e-11 to 1e-10 |
| seed margin_min | 1.954e-3, the kernel's on the start |
| walk margin_min at W126 | at least 1.7e-3 (stage 3 lost 8.9e-6 a point) |
| P3 on parabola starts | \|Δ − Δ0\| about 2e-9 to 4e-9 (stage 3: median 2.1e-9, largest 2.9e-9) |
| time a point | at most 6700 s (stage 3's), since the tilted segment has 470 steps, not 799 + 216 |
| walk, 24 points | about 22 h |
| e320 estimate | −2.56e-10 at W103, −3.81e-10 at W114, −5.88e-10 at W126 |

## Addendum, 19:10 UTC 20 Dec (after the walk started; changes no bar)

The M′ check of the re-noded seed (raw `I1302-mm5/s4mcheck/`, 1ea93cb44, F765) gives e320 = Δ∞ − Δ(320) = +2.36e-11 at
W102 on the new nodes, against −2.47e-10 on the old ones. The two node sets' Δ∞ estimates agree to 3.7e-12. So the walk's
`e320_estimate` column, made from the old nodes' two checks, is about 10 times too large and has the wrong sign. The
running walk keeps it (its script is not edited while it runs). The export of stage 4's points into main recomputes the
column from the new nodes' checks: this one, and W126's at the end.
