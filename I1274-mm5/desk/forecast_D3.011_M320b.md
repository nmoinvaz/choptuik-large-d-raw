# Forecast, D 3.011, M 320, job 5b (the table's state nh3110r_D3.0110_M320_newton.npz), sigma 8.7603, --newton 0 (written 2026-12-12 23:35 UTC, before the main run; lane B, 8 threads)

Order: t5, hc of "23:40" (mm5 clock 23:3x): `--newton 0`, sigma 8.7603, `--tol 1e-15 --max_it 16`, block, no `--compare` (it needs `--newton`, so it would not run anyway).
Plan `stored`: the state was saved on the layout and plan its Newton steps solved (4583 fresh steps), so `--plan stored --match valley` rebuilds that layout. Check (D3.011_M320b/check.log) |F| 1.125e-27, which is the |F| t5 quotes; control (`--mutate=chart`) 2.058e-04, fires.

Basis: job 5's factor of this plan took 14397 s (8 threads beside the 10-thread job 1). Its steps took 175 to 242 s (mean 210 s over steps 1 to 7). Its running process holds 3.98 GB at step 7 (the factor-phase peak is read from `time -l` at its end). lam: job 5's Aitken value from its steps 6 and 7 (ratio 0.254, 0.2575) is 8.76033, which is an extrapolation of an unconverged run; sigma 8.7603 is within 3e-5 of it. Rate law (desk/steps_law.py): ratio 0.55 |lam - sigma| = 1.7e-5 per step, so the transient (3 to 4 steps, as in the pilots at d 4e-4 and 1e-4) sets the count, plus one for tol 1e-15 against 1e-13.

| quantity | forecast | range |
|---|---|---|
| factor seconds | 14400 s | 11500 to 18000 |
| peak memory (max RSS) | 4.6 GB | 4.0 to 6.0 |
| steps | 5 | 4 to 6 |
| seconds per step | 190 s | 150 to 260 |
| whole run | 15500 s | 12600 to 19500 |
| lam | 8.76033 | 8.76031 to 8.76035 |
| lam - sigma | +3e-5 | -1e-4 to +1e-4 |
| last \|dlam\| / lam | 1e-17 | 1e-20 to 1e-15 (the bar) |
| residual max\|M(lam)x\|/max\|x\| | 1e-18 | 1e-22 to 1e-15 (the bar) |
