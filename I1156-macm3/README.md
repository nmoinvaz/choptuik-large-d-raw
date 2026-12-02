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
