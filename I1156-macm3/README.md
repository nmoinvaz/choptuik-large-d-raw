# I1156-macm3: #1156 stage 1, why ell_collapse.py's near-vacuum guard grows with resolution above D 20

Machine: macbook-air-m3 (Apple M3), Python 3.14.3, numpy 2.5.4, at most 4 processes at nice 10.
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1156 (gate written first, comment 7361419854).

Inputs: `solver/matter/ell_collapse.py` of the code repository's main (git blob 308b7136, sha256 4f4b876baf08ee47…),
run from a copy `matter/` that is not stored here (it is main's file), and `p358_evolve_v4.py` from raw `I358-macm3/`
(copied to `code/`). The guard: l = 0, a Gaussian at r₀ = 3 of width 1 and amplitude A = 10⁻¹⁰, evolved to t = 7;
g = max |dχ(0)/dt| / A over the central samples.

## Files

| path | what |
|---|---|
| `code/vac_run.py` | one near-vacuum evolution: `runs/vac_<tag>.json` (status, g, t_g, late rate), `_central.npy` (t, χ(0)), `.log` |
| `code/vac1.sh` … `vac6.sh` | the evolutions; `runs/vacN.out` holds each run's exit code |
| `code/spec_op.py` | spectrum of the linear vacuum operator built from `compute_rhs`, taken of W^½ A W^-½ (Evans energy weights), and RK4's amplification at the code's step |
| `code/spec_op_v1.py` | the first version, eigenvalues of A itself (superseded, see discrepancy 1) |
| `code/spec_op_v2_before_planted_fix.py` | the scaled version before the control fix (discrepancy 2); its unplanted path is the same |
| `code/spec2.sh`, `spec3.sh`, `spec4.sh` | spectrum runs (`spec2.out`, `spec3.out`, `spec4.out`) |
| `code/energy_loc.py` | the symmetric part of the scaled (X, Pt) block, where it is positive |
| `code/bitsens.py`, `code/freq.py` | difference of two runs' central signals; dominant frequency |
| `code/summary.py` | `summary/vac_runs.csv`, `gate.csv`, `bitsens.csv` and checks C, B, E; `summary.log` (PASS, exit 0), `summary_mutate.log` (`--mutate`, FAIL, exit 1) |
| `code/plot_i1156.py` | the graphs in `graphs/` |
| `matter_F1/`, `matter_F2/`, `matter_F3/` | `ell_collapse.py` with one centre change each: F1 the regular form ∂ᵣf + N f/r, F2 Pt₀ extrapolated in r², F3 dPt₀ = (N+1) f₁/r₁ |
| `matter_noise/` | `ell_collapse.py` that multiplies χ, X, Pt by (1 + η·randn) after each RK4 step (`ELL_NOISE_ETA`, `ELL_NOISE_SEED`) |
| `runs/` | every run's output; `spec_*` are raw eigenvalues (v1), `specS_*` scaled |

## Checks

- C (must-fail control of the gate): main's code reproduces #358's g at D 30.068824, dx 2×10⁻⁴ (1749619.6028943907)
  and at D 20.043653, dx 10⁻⁴ (1733.0864828376111) to 10⁻¹², and fails the gate there. `summary.log`.
- B (bit sensitivity): A changed by a relative 10⁻⁹ leaves g within 10⁻³ where the code converges (D 20, dx 4×10⁻⁴)
  and changes it by more than 0.5 where it does not. `summary/bitsens.csv`. `--mutate` swaps the pairs and fails.
- E: `matter_noise` at η = 0 equals main's run bit for bit.
- Spectrum: at D 4, max |R(dt λ)| ≤ 1 + 10⁻⁹; its control, the dissipation reversed, gives max Re λ > 0
  (`runs/specS_planted_dx4e-4.csv`: 1.2448e3 at D 4–40, 1.4031e3 at D 60). The recheck of the unplanted path after
  the fix (`specS_recheck_dx4e-4.csv`) equals `specS_matter_dx4e-4_eps0.5.csv` field for field.

## Discrepancies

1. `spec_op_v1.py` took eigenvalues of A, whose entries span hundreds of decades at large D. Its positive Re λ at
   D ≥ 30 (`runs/spec_*.csv` without S) are rounding artifacts: `energy_loc.py` bounds the growth of the energy
   below them (D 40, eps 0, F3: largest eigenvalue of the symmetric part 3.26, against max Re λ 18.8 of the unscaled
   matrix in the same run, `runs/energy_F3_D40_dx4e-4_eps0.log`), and the scaled spectrum (`specS_*`) has max Re λ
   0 at D ≤ 40 with eps 0.5.
2. The first `--planted` control passed `eps = -0.5` to `compute_rhs`, which applies the dissipation only for
   eps > 0. That control was therefore eps 0, and it met its bar > 0 only through v1's artifacts and, at D 4, a
   rounding value of 1.47e-12 (`runs/spec_planted.csv`). `spec_op.py` now forms A(0) − K with K = A(eps) − A(0), and
   checks max Re λ > 1, which rounding cannot meet.

## Stage 1b: the guard in double-double (`stage1b/`)

Gate written first: https://github.com/nmoinvaz/choptuik-large-d/issues/1156#issuecomment-7362224141. The instrument
is `solver/matter/ell_vac_dd.py` of the code repository's branch `wip/i1156-ellcollapse` (commit f6945e94, sha256
87273c34557d263c…; copied to `stage1b/code/`): the linear l = 0 vacuum system of `ell_collapse.py` with every operation
in double-double, its setup in decimal at 60 digits, and `--f64` as the same operations rounded to float64.

| path | what |
|---|---|
| `stage1b/code/stage1b.sh` | the runs; `stage1b/runs/stage1b.out` holds each run's exit code |
| `stage1b/runs/{dd,f64}_D<D>_dx<dx>.json`, `_central.npy`, `.log` | one evolution each (`ell_vac_dd.py run`) |
| `stage1b/runs/main_D4_dx4e-4.*`, `main_D14_dx4e-4.*` | main's code through stage 1's `vac_run.py`, for A_b |
| `stage1b/runs/selftest.log`, `selftest_mutate.log` | P_b and its control |
| `stage1b/runs/pilot/` | the 1000-step timing pilot at D 30.068824, dx 1e-4 |
| `stage1b/code/stage1b_summary.py` | `summary/gate_1b.csv`, `checks_1b.csv`; `summary.log` (exit 0), `summary_mutate.log` (`--mutate`, exit 1) |
| `stage1b/code/convergence_1b.py` | `summary/convergence_1b.csv` (differences, observed order, Richardson estimate), `summary/late_1b.csv` (late rate of the central signal) |
| `stage1b/code/plot_1b.py` | `graphs/refine_1b.svg`, `graphs/refine_1b_dd.svg` |

Discrepancy 3: stage 1's D 60 eigenvalue (max Re λ 26.9 at dx 4e-4, 72.7 at 2e-4, predicting growth by about 10⁸¹
over t = 7) does not show in the double-double evolution, whose central signal decays at late times (rate −2.13 and
−2.15, `stage1b/summary/late_1b.csv`) and stays finite. That eigenvalue is *inferred* to be an artifact of the
eigensolver on a strongly non-normal matrix.

## Stage 1b diagnosis: D 40.02 at dx 5×10⁻⁵ against its prediction

The run `stage1b/code/stage1b_d40.sh` (`ell_vac_dd.py run dd_D40_dx5e-5 40.020065 5e-5`, 23:51:34–00:07:29 UTC,
exit 0, `stage1b/runs/stage1b_d40.out`) tests the reading that G_b fails at D 40.02 by truncation. The prediction was
posted first (#1156 comment 7362507635): pass if the run ends with status 0 and d₂/d₃ lies in [3, 4.5].

| path | what |
|---|---|
| `stage1b/runs/dd_D40_dx5e-5.json`, `_central.npy`, `.log` | the run |
| `stage1b/code/d40_check.py` | `summary/d40_prediction.csv` (the rule's verdict) and `summary/d40_fast.csv` (the part of χ(0) faster than about 0.03 in t, per window of 0.25, per dx); `d40_check.log` (FAIL, exit 1), `d40_check_mutate.log` (`--mutate`: g at dx 5×10⁻⁵ set to the prediction, PASS, exit 0); with the graph's arguments it draws `graphs/d40_fast.svg` |

Result: the prediction fails. g(5×10⁻⁵) is 34662.8 against the band 8315.9–8342.4, so d₂/d₃ is 0.009. The smooth part
of χ(0) still converges (its largest value grows 1123, 1150, 1164 ×A at dx 2×10⁻⁴, 10⁻⁴, 5×10⁻⁵). A fast part of
χ(0) appears at dx 5×10⁻⁵ alone: about 36·A at its largest, against at most 1.7×10⁻³·A at the three coarser dx, and it
is above theirs from the first window (t < 0.25). The truncation reading is withdrawn; the cause of the fast part is
not known.

## Stage 2: #358's controls and tests on the double-double evolution (`stage2/`)

The gate is posted on #1156 before any stage-2 run. The code is `solver/matter/ell_collapse_dd.py` on
`wip/i1156-ellcollapse` (96f13780), run as `matter_dd/ell_collapse.py` under #358's `p358_evolve_v4.py` (unchanged).

| path | what |
|---|---|
| `stage2/code/i1156_s2_verdict.py` | #358's `p358_verdict.py` with stage 2's tests, jobs and caps; `selftest.log` (PASS at the resolution bar, exit 0), `selftest_mutate_rule.log` (`--mutate=rule`, exit 1) |
| `stage2/code/s2_checks.sh`, `s2_checks.py` | the gate's code checks P2, L2, T2, A2 and their controls |
| `stage2/code/smoke.sh`, `smoke2.sh`, `prof.py` | development before the gate: dx 2×10⁻³ evolutions against main, threads, and the timing profile |
| `stage2/smoke/` | the first version of the module (sha256 83d61588) at dx 2×10⁻³; `smoke.out` |
| `stage2/smoke2/` | the committed version (sha256 5c5b7b30): selftest, dx 2×10⁻³ at 1 and 4 threads, `prof1.log`, `prof4.log` (m3), `prof_dh170_t1.log`, `prof_dh170_t8.log` (dh170-fedora) |
| `stage2/checks/` | the code checks' records, `s2_checks.csv`, `s2_checks.log` (exit 0) |
| `stage2/code/s2_guards.sh`, `guard_jobs.txt`, `guards_*.txt` | phase 1: the 13 vacuum guards, split between macbook-air-m3 and dh170-fedora |
| `stage2/code/s2_jobs.sh`, `split_jobs.py`, `jobs*.txt` | phase 2: the 17 bisections, split by `split_jobs.py` from the profiles (dh370's in `smoke2/prof_dh370_t*.log`) |
| `stage2/code/gather.sh` | copies each ended job's files from the three machines and checks each copy by its sha256 |
| `stage2/runs/` | the guards (`g_*`, `guards.txt`) and the 17 bisections (`s2_*`: `_bisect.jsonl`, `_result.json`, `_central_sub.npy`, `.log`); `jobs_*.out` per machine |
| `stage2/verdict/` | `i1156_s2_verdict.py` on the 17 bisections: `verdict.log` (exit 0), `s2_jobs.csv`, `s2_guards.csv`, `s2_heldout.csv`, `s2_verdict.csv` |
| `stage2/summary/s2_vs_358.csv` | `code/s2_vs_358.py`: the jobs #358 also ran, double-double against #358's float64 (A_lo, rule R, rule G) |
| `stage2/graphs/` | `s2_guards.svg` (`code/plot_s2_guards.py`), `s2_verdict.svg` (`code/plot_s2_verdict.py`), `s2_vs_358.svg` (`code/plot_s2_vs_358.py`) |

### Stage 2's result

The verdict (`stage2/verdict/verdict.log`) uses the gate's criteria and bars unchanged.

- **Criteria 1–3 pass.** All 13 guards pass. All 7 control jobs pass rule R and rule G, including the width-0.5 control at dx 2×10⁻⁴. Every must-fail control fails, and the planted signals pass the resolution bar.
- **Criterion 4:**
  - D 20.043653 reads **DSS**.
  - D 24.07972 reads **neither**. The dx 2×10⁻⁴ width-0.5 job's rule R is +0.1937 against the bar 0.1.
  - D 30.068824 reads **neither**. Rule R misses at dx 4×10⁻⁴ width 1 (−0.1925) and at dx 2×10⁻⁴ width 0.5 (+0.1901). The dx 4×10⁻⁴ and 2×10⁻⁴ width-1 jobs differ by 0.1508 in rule R.
  - Rule G lies within 0.06 of γ at every test job. Every test job keeps at least one triple, so no test reads CSS.
- **Against #358's float64** (`summary/s2_vs_358.csv`): the same driver and data, with only the arithmetic changed.
  - At D 4 both give the same bits. The relative difference of A_lo then grows with D, to 2.754×10⁻⁶ at D 20.04 dx 2×10⁻⁴.
  - At D 20.04 dx 2×10⁻⁴, rule R moves from 1.5443 to 2.0739, and at dx 4×10⁻⁴ rule G moves from 0.3659 to 0.4537.

## Stage 2, follow-up (a): arithmetic or module at D 20.04 (`stage2/s2a/`), and (b)'s estimate

Registered on #1156 before the run (t5's word, 2026-12-03).

| path | what |
|---|---|
| `stage2/code/s2a.sh` | the float64-mode (`ELL_DD_F64=1`) vacuum guard and bisection at D 20.043653, dx 2×10⁻⁴, width 1, on macbook-air-m3 |
| `stage2/code/s2a_check.py` | the rule written first (arithmetic, module or neither); `s2a/selftest.log` (exit 0), `s2a/selftest_mutate_bar.log` (exit 1) |
| `stage2/s2a/prof_f64mode_t1.log` | the float64 mode's cost per point and RK stage on one m3 thread |
| `stage2/code/s2b_estimate.py`, `stage2/summary/s2b_estimate.csv` | (b)'s cost estimate per machine |
| `stage2/code/s2b.sh`, `s2b_check.py` | (b): the width-0.5 jobs at dx 1×10⁻⁴ at D 24.08 (dh170-fedora, 6 threads) and D 30.07 (macbook-air-m3, 4 threads), and their reading; `s2b/selftest.log` (exit 0), `s2b/selftest_mutate_bar.log` (exit 1), `s2b/prof_dh170_t6.log` |
| `stage2/code/s2b_dh170.sh`, `stage2/s2b/stopped_7h_cap/` | (b) at D 24.08 restarted on dh170 at 10:08:37 UTC with t5's 8.5 h cap (`--cap=30000`, alarm 30600 s), because its 7 h estimate was 7.37 h; the 7 h run, stopped at 10:08 UTC before its first evolution ended, left an empty record and the log of its stop |
| `stage2/s2a/` (results), `stage2/summary/s2a_arith_or_module.csv` | (a)'s guard and bisection in the float64 mode (`s2a.out`, all exit 0) and `s2a_check.log` (exit 0): **arithmetic**. Rule R reads 1.7919, −0.2820 from double-double's and +0.2476 from #358's float64 |
| `stage2/s2b/g_D24.0797_dx0.0001*` | (b)'s vacuum guard at D 24.08, dx 1×10⁻⁴ (macbook-air-m3, 3 threads, exit 0) |
| `stage2/code/s2b_enough.py` | whether a capped (b) job's bracket is enough for the registered reading, written before the jobs end; `s2b/enough_selftest.log` (exit 0), `s2b/enough_selftest_mutate_stop.log` (exit 1) |
| `stage2/s2b/` (results), `stage2/summary/s2b.csv` | (b)'s two jobs (D 24.08 on dh170-fedora, 24941 s; D 30.07 on macbook-air-m3, 17147 s; both exit 0 and not capped) and `s2b_check.log` (exit 0). Both miss rule R (+0.1440, +0.1372) and pass rule G and their guards. `s2b_enough.py` was not applied, because no job was capped |
| `stage2/graphs/s2b.svg` | `code/plot_s2b.py`: rule R − Δ against dx at D 24.08 and 30.07, widths 0.5 and 1 |
