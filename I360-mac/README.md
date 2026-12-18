# I360-mac: the M = 7 inner zero in multiprecision, and the pilot of the C2 certificate at M = 7

Machine: MacBook Air M5 (macOS, Apple silicon), the coordinator's machine, one process at a time under `nice -n 10`.
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/360 (first step, set by the triage of 2026-12-17).
Code: branch `wip/i360-m7` of choptuik-large-d, `solver/proof/m7_zero_mp.py` (new) on `certify_M.py`'s numerics
(`numerics_point`: Taylor order 30, 256 bits, local tolerance 1e-32, placeholder start series), python-flint 0.9.0.

## Written down before the runs (2026-12-18 04:00 UTC)

- **Start.** (A, w/w_inf) = #1002's zero at xi1 0.15 (2.719236758, 1.000025616), higher harmonics the 'pretuned x' line
  of `I1002-rpi5/logs/hier_nb_M7_rpi5_rtol14_xi0150_zero_s1020.log` (`certify_M.START[7]`).
- **Run 1, the Newton at xi1 = rho = 0.15** (hier.py's matching radius at M = 7; ray 5pi/16 from r0 0.0545 to 0.15,
  arc at 0.15, all conditions at its end). Modes H, then full. Stop rule: the floor rule of AGENTS.md (a full step
  that cuts max|g| by less than 10x with max|dz| <= 1e-12), or 8 iterations, or 3 h per process (gtimeout).
- **Check on the certificate's system** (rho 0.2, xi1 0.3, mixed: outer at 0.3, inner at 0.2): PASS iff the full
  Newton step at the stored zero is at most 1e-20 in every coordinate, for the mixed and the xi1 systems.
  Control: `--mutate=shift` (A + 1e-15) must FAIL.
- **Compare** with hier.py's zero: PASS iff within 3 standard errors (1.64e-6 each) of #1002's xi1 0.15 zero.
  Control: `--mutate=ref` (reference A + 1e-4) must FAIL. A failure on the clean zero is a discrepancy to report, not a
  bar to loosen.

## Run 1 (rho = xi1 = 0.15), stopped 04:19 UTC

`logs/m7_zero_mp_run1.log`, record `data/m7_zero_mp_run1_rho015.json`. Iteration 0 (491 s; 256 ray and 496 arc steps):
max|g| 21.7, the raw harmonic-7 jump; the H step moved B3 by 4.2e-4 and B7 by 2.5e-6, far beyond the start's error.
The start's (A, w/w_inf) is #1002's zero, 1.8e-5 and 3.6e-6 from the point (2.719219, 1.000022) at which hier.py tuned
its higher harmonics, and the raw jumps at 0.15 move by about 1e6 per unit of A: the raw harmonic-7 jump of 22 is in
the nonlinear range (hier.py's polish radius takes raw jumps up to about 1e-4 as linear). Iteration 1's arc took 500
steps to t = 0.957 (iteration 0: about 140), so it was stopped by its pid.

## Run 2 (rho = xi1 = 0.12), started after run 1

The raw jumps at 0.12 are e^{1/(2 r^2)} r^{-2<F^2>} smaller than at 0.15 by 1.4e6 (hier.py's normalization), so the
start's raw harmonic-7 jump is about 2e-5 there, in the linear range. Same start, modes H then full, same stop rule.

Run 2, iterations 0-3 (`data/m7_zero_mp_run2_it0-3.json`): max|g| 3.8e-6 (H), 1.6e-14 (full), 5.5e-10 (full),
2.5e-17; full step (outer) 3.6e-6, 3.3e-6, 1.1e-9, 2.3e-6. The outer Schur complement at 0.12 is about 1e-16 in raw
units (singular values 7.1e-16, 7.3e-17 at it 1; 3.2e-16, 1.2e-16 at it 3) but 6.9e-13, 4.8e-14 at it 2, where the
inner conditions were off by 5.5e-10 after a full step: there the second-order terms of the inner residual dominate
the outer derivative, and the outer step (1.1e-9) is wrong. So full steps alternate with H steps (which re-tune the
inner harmonics at fixed (A, w) before the next outer step): stopped by its pid at 04:45 UTC after it 3 and resumed
from it 3's p_out with `--resume --modes=H,full,full,full,H,full,H,full,H,full,H,full --max_iters=12`.

Run 2, resumed (iterations 4-12, `logs/m7_zero_mp_run2.log`): full steps 2.5e-11 (it 5), 1.2e-20 (it 7), 1.5e-39
(it 9), 3.8e-60 (it 11); max|g| 3.1e-60 at it 11. It 12 stopped at the floor rule (the full step of it 11, max|dz|
3.8e-60, cut max|g| by 0.23). The zero is it 11's point: main `solver/proof/data/M7_zero_mp.json`
(`data/m7_zero_mp_run2_final.json` here is the same file).

Check on the certificate's system (rho 0.2, xi1 0.3, mixed; `logs/m7_zero_mp_check.log`): max|g| 3.5e-38, full
Newton step 1.0e-43 (outer) and 1.8e-44 (inner); on the xi1 system 2.2e-50: PASS against 1e-20.
Control `--mutate=shift` (`logs/m7_zero_mp_check_mutate_shift.log`): first with A + 1e-15 alone, stopped by its pid
after 600 real-leg steps (the step shrank toward a singularity near xi 0.266: the raw harmonic-7 jump at 0.3 is about
1e7 there); then A + 1e-18 along the tilt of the check's record: full step 1.00e-18, FAIL (exit 1), as required.
Compare (`logs/m7_zero_mp_compare*.log`): 0.60 standard errors from #1002's zero, PASS; `--mutate=ref` FAIL (exit 1).

Check rerun (05:39 UTC, after the check's record began keeping Dg to 60 digits): the same result bit for bit (C,
p_out and every result field); `data/m7_zero_mp_check_v1_dg20.json` is the first record, with Dg at 20 digits.
`logs/m7_zero_mp_structure.log`: `m7_zero_mp.py structure` on the check record, on M = 5's `A_M_refine_M5_d.json` and
on the run.

C2 selftest (`logs/certify_M2_lohner_selftest*.log`): secondvar at M = 7 2.7e-45, SELFTEST2 PASS; `--mutate=lin2`
FAIL (exit 1), M = 7 by 0.41.

C2 pilot (`logs/A_M2_pilot_M7.log`, `.stdout`, `data/A_M2_pilot_M7.json`; chart `data/A_M2_chart_M7_pilot.json` made
by `certify_M2.py chart 7 --centre=data/M7_zero_mp_check.json`, Gamma = 0): `certify_M2.py box 7 --h=1e-10
--w=1e-18,1e-19,1e-21 --pilot=150` under `/usr/bin/time -l`. Start data N = 171, 145 s; 150 steps to ray t 0.0116 in
329 s (1.22 s per step after the start data); maximum resident set 104 MB. The cost estimate and the verdict are in
notes/P6_scope.md 8.3-8.4 of the main repository.
