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

## Step 2: what the full C2 run at M = 7 needs (2026-12-18, `wip/i360-step2`)

Rules written before the runs: notes/P6_scope.md 8.7 of the branch (the steps of the finite differences, the hier
control (a7), (b7), Gamma in multiprecision, the width rule). Everything here is in `step2/`.

- `fd/M7_k{k}_s{s}.json`: the 32 finite-difference points of `certify_M2_fd.py run 7` at the centre
  `data/M7_zero_mp_check.json` (k = 0..7, s = +-1, +-2; delta 1e-10 outer, 1e-25, 1e-27, 1e-28 for harmonics 3, 5, 7),
  run by `fd_lanes.sh` in 2 lanes (900 s cap each) from a copy of `solver/proof` at the branch's 95a0d623;
  `logs/fd_lane{0,1}.log`, `logs/fd_pilot_k0_s2.log`. `logs/fd_lane*_killed.log`: the first lanes, run from the live
  worktree and stopped by their pids so that code edits could not reach later points.
- `logs/trunc_seq_M7_mp.log`: `trunc_seq_M7.py` on the multiprecision zero (d7, kappa7, the limit 0.999989), with
  `--planted` (PASS) and `--mutate=nocorr` (FAIL, exit 1).
- `logs/ainf_selection_mp.log`: `solver/inner_pert/ainf_from_states.py selection --zero=mp`.
- `fd_d12/`: the outer columns (k = 0, 1) redone at delta 1e-12, since at 1e-10 their Richardson error was 4.6e-5 and
  3.6e-4 of the column maximum (`logs/fd_criterion_M7_d10.log`, `data/A_M2_fd_M7_d10.json` and its chart
  `data/A_M2_chart_M7_d10.json`). `fd_final/` is the set combined into main's `solver/proof/data/A_M2_fd_M7.json`
  (`fd/` for k = 2..7, `fd_d12/` for k = 0, 1; `logs/combine_M7.log`, `logs/fd_criterion_M7.log`). Run by
  `fd_jobs.sh` (2 processes, 900 s cap each) from a copy of `solver/proof` at the branch's eb260cad, job lists
  `jobs_*.txt`, logs `logs/fd_d12_corner5.log`, `logs/corner7.log`.
- `logs/structure_M7.log`, `logs/structure_M7_linear.log`, `logs/structure_M7_d10.log`, `logs/widths_M7.log`:
  `certify_M2_fd.py structure 7` and `widths 7` (the box h 1e-14; w 1e-29, 1e-31, 1e-32).
- `logs/gamma_mp_vs_float.log` (`gamma_compare.py`): the float64 Gamma at M = 7 is refused by `la.solve`; the arb Gamma
  at M = 5 (`data/A_M2_chart_M5_mp.json`) against the stored float64 one.
- `logs/asym_M7.log` (`asym.py`, run from `solver/proof`): the two finite-difference estimates of the mixed outer
  derivative, at delta 1e-10 and 1e-12. `fd_quartic.py`: the quartic through the five points of one direction.
- `corner5/`, `corner7/`, `corner_lin/`: points of `certify_M2_fd.py run --chart` at x = +-h e_k (k = 0, 1): M = 5's
  box (h 1e-10), M = 7's box (h 1e-14), and the first-order chart's delta 1e-10 points (Gamma = 0,
  `data/A_M2_chart_M7_gamma0.json`). `logs/corner_M5.log`, `logs/corner_M7.log`,
  `logs/corner_M7_first_order_chart.log`: `certify_M2_fd.py corner` with its controls.
- `kit_pilot/`: the pilot of `solver/proof/m7_c2_kit.sh` at the branch's b095c580,
  `PILOT=100 JOBS=2 /usr/bin/time -l bash solver/proof/m7_c2_kit.sh <this folder>/step2/kit_pilot setup runs`
  (2026-12-18 07:49-08:07 UTC): `summary.txt` (0 unexpected verdicts), `time.log` (wall 1117 s, 2091 s CPU, largest
  resident set 108 MB), `logs/` (each job's log and the box runs' step logs), `data/` (the pilot records, kind
  "pilot2", and the centre check's record), `fd/M7_k7_s2.json` (bit for bit `fd/M7_k7_s2.json`).
- `bitcheck/`: `run.sh` reruns the stored M = 1, 3, 5 checks of proof/A_M2.md on the branch's code (commit in
  `commit.txt`) and compares each output with its stored log (`summary.txt`). Identical: krawczyk at M = 5 (--shrink
  --hier), M = 3 (--reference=AM3), M = 1 (--reference=thmA1); d2check at M = 5 and its --mutate=fd; controls at M = 5.
  `hier_mutate_M5.log` lacks only the stored log's appended line "krawczyk exit 1" (its exit is 1). The C2 self-test
  and its lin2 control differ from the stored logs of 2026-12-02 (main's self-test has gained checks since, and its
  H-series line reads 5.2e-49 against 3.5e-49) but are bit for bit those of the branch's base fd40d983
  (`selftest*_base_fd40d983.log`), as is `certify_M_sys.py selftest` (`sys_selftest.log`, SELFTEST PASS).

## review_360/: the independent review of the M = 7 C2 certificate (2026-12-18)

The review's outputs on this Mac (Python 3.14.7, python-flint 0.9.0, FLINT 3.6.0, mpmath 1.3.0, numpy 2.5.4), run on
dh610's ord28 boxes (`I360-dh610/ord28/`, 2130d173a). Scripts: `solver/proof/review_360/` and `m7_c2_kit.sh` in main.

- `checks/`: the kit's `checks` stage on the stored boxes (logs, `summary.txt`, the export `A_M2_6a_M7.json`). Its 23
  logs equal dh610's after the `#` header lines, and the export is byte-equal.
- `review/`: `corner_d2.py` on the main and fallback boxes (128 entries inside, midpoint agreement 3.5e-10 relative)
  and its w0, chart and lin2 controls (FAIL at 7.1e6, 4.0e6, 2.3e6 against a bar of 1e-8); `cross_order.py` against
  the order 20/12 boxes (OVERLAP; lin2 SEPARATED, w0 and chart still overlap).
- `start_data/`: `fixed_point_M_b_check.py cert2` on the main box (contractions hold, 25/25, 200/200, 900/900 overlap)
  and its control `--mutate=w0` (0/900, exit 3).
- `pilot/`: a 400-step order 28/16 pilot of the main box, equal to dh610's apart from timings.
- `centre/`: `m7_zero_mp.py check`, its record cmp-equal to the stored one and to dh610's.
- `selftest/`: `certify_M_sys.py` and `certify_M2_lohner.py` selftests, PASS.
