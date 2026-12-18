# I1302-mac: stage 0 of the stretched θ grid below D 3.009 (the walk states read under the optical-time map)

Machine: the coordinator's Mac (MacBook Air M5, macOS 27). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1302

Inputs, read with `git show` from this repository's `I1153-mm5/frontier/h22/W<n>/` (not copied): the converged M 320
walk states W2, W13, W23, W33, W43, W48, W52, W56, W61, W66. Commands from the code repository at main 9c370561:

- `python3 solver/lowd_form/pulse_forms.py selftest` (PASS) and `--mutate=tmap` (exit 1), before any state was read.
- `python3 solver/lowd_form/pulse_forms.py tmap <the ten states> --csv=hp/data/tmap_walk_lowD.csv` -> `stage0/tmap.out`
  (the CSV is in main).
- `cd hp && python3 tau_map_study.py <dir> --state <W56> --eps 1e-10,1e-12 --sine "" --arctan 1.0,0.6,0.5,0.42,0.35,0.3,0.25`
  -> `stage0/study_W56.{out,json}`, and the same at `--eps 1e-4,1e-6,1e-8 --arctan 1.0,0.6,0.5,0.42,0.35`
  -> `stage0/study_W56_e468.{out,json}`.

Result: the centre pulse's β under the optical-time map rises 2.62x at W56 (bar 2x) and 2.55x -> 2.69x from W43 to
W66: PASS. The whole-state study is uninformative: the uniform M 320 state needs 319-320 modes at every eps, so it
holds nothing a map could save, and the outer nodes carry the pulse at other θ. Stage 2's mapped solves decide.

## Stage 1 (`stage1/`, 2026-12-18 00:20–00:41 UTC, venv-md9's kernel, code at main 058fccb4)

The walk's chart cannot go on a grid stretched around the pulse: its harmonics run to 160 in θ with a hard cut, it
is sharpest at θ 0.33–0.78, and the arctan map thins points most at s0 − π/2 ≈ 0.37. The kernel's check that h′ is h's
derivative (set_tilt, bar 1e-10) gives 6.5e-3 at M′ 256 and 3.5e-3 at M′ 320 for L 0.42 (`rechart.out`, "old").
A chart redesigned on W56's own profile with a Gaussian taper (q0 10) passes it there at 7e-14 to 8e-14, with a model
margin of 1.59 eps0 against the old chart's 0.29.

- `rechart.out`, `W56r_D3.009156_M320.{npz,json}`: `hp/i1302/rechart.py <W56> stage1/W56r_D3.009156_M320.npz --taper 10`
  (R1–R3 pass). Controls in `ctl/`: `--mutate sign` (R1) and `--mutate notaper` (R2) exit 1.
- `map_start_{256,320}.out`, `A{256,320}_D3.009156_M{256,320}.{npz,json}`: `hp/i1302/map_start.py stage1/W56r... OUT --M
  256|320 --L 0.42 --s0 1.94` (S1–S3 pass). Controls in `ctl/`: `--mutate theta` (S2) and `--mutate delta` (S1) exit 1.
- `smoke/`: `hp/i1153/pilot.py <start> stage1/smoke --threads 4 --it_max 0` (no Newton call; exit 1 is it_max):
  W56r on the stored plan and with `--replan` (valley 2839 -> 1455 tilted steps, |F| 1.77e-3), A256 and A320 on their
  own plans (4632 and 5618 steps, valley 682 and 712; |F| 0.396 and 0.265, the phase row; field rows at most 7.8e-3).
- `void_smoke/`: A256's first smoke, made before pilot.py planned a mapped start whose meta carries a plan (it ran the
  uniform plan; same |F|). Not used.
- `pilot.py --selftest_map <W56> -`: the identity map gives the uniform residual bit for bit (29441 rows); `--mutate=mapL`
  (L = 1 − 2^-40) differs by 4.0e-9 and exits 1. Not saved to a file (printed).
