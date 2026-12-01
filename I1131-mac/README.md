# I1131-mac: connection formula for band 1 of the factored form S (derivation checks, planted model, comparison)

Machine: mac (Apple silicon laptop, coordinator's machine). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1131

Code: branch `wip/i1131-connection` of choptuik-large-d, folder `solver/factored_s/connection/`.
Python only (mpmath, sympy, python-flint), at most 2 processes at nice 10.

Each step's criteria are written in this README before its run.

## Diagnostics before the criteria (2026-12-01 02:34–03:02 UTC, scratch scripts, not checks)

Exact transforms of #1129's stored a = 1 horizon series (raw I1129-mac/planted, `ampl_D1000_ladder_b641.npz` and
`ampl_D1000_b641.npz`, the latter 1e-10 off in Δ, "fm0") gave b_0(a) = y_N^(a)/(1+a)^N for a = 0..16 at N 499. They
showed that b_0 on the converged state does not follow the Gauss model's (1+a)^(σ−N) law. The scripted checks below
repeat these numbers; the scratch values are not quoted anywhere.

## Step 1 criteria: the Gauss (leading-order) model, `gauss_b0.py` (written 2026-12-01 03:11 UTC, before its run)

Model: Prop. 4's 2F1 at the light cone. With N = n/2, s complex, α = (1+s)/2, β = (2+s)/2, c = 2+s−N, the
light-cone-regular solution is F(α,β;c;t0), t0 = 1−x² = (1+a)t/(1+at), with coefficients h_k in t0.

| Check | Criterion | Control that must fail it |
|---|---|---|
| G1 | \|h_N/(C(n,s) R(N,s)) − 1\| ≤ 1e-50 at 80 digits, for (N, s) = (124, 3.44i), (499, 3.44i), (499, 0.3+1.7i), (4999, 0.3+1.7i) | `--mutate=C`: Γ(s−n/2) in place of Γ(s+1−n/2) |
| G2 | b_0(a) from the a = 1 series by the exact transform equals [t^N] F(t0(t)) / (1+a)^N by a Cauchy integral of mpmath's hyp2f1 (shares no recurrence), rel ≤ 1e-30, N 40, a = 0, 0.5, 2, 8 | `--mutate=binom`: C(N, k−1) in place of C(N−1, k−1) |
| G3 | r = b_0(a)/(h_N (1+a)^(σ−N)) − 1 − (½+s)(1+s)a/N is O(1/N²): log-slope of \|r\| from N 499 to 4999 in [−2.2, −1.8], a = 0.5, 1, 2, s = 3.44i and 0.3+1.7i | `--mutate=law`: s(1+s)a/N in place of (½+s)(1+s)a/N |
| G4 | R's 1/N expansion (Bernoulli polynomials) reaches rel 1e-25 against mpmath's Γ at N 499, 4999, 49999, 499999 (D 1e3..1e6), and its error after J terms is within 10× of the next term | `--mutate=bern`: the B_(k+1) difference with its sign flipped at odd k |

Pass: every check passes, exit 0; each control fails its own check (exit 1).

## Step 3 criteria: the real series, `b0_real.py` (written 2026-12-01 03:11 UTC, before its run)

Input: the two stored D 1e3 series above (U, V, X, c, G; 48 θ; K 699; a = 1; 641 bits). δΔ = Δ_fm0 − Δ_ladder = 1e-10.
Decomposition tested: b_0(a; Δ) = W(a) + (Δ−Δ*) ∂_Δ b_0(a) + Z_a, with W = b_0 at the ladder.

| Check | Criterion |
|---|---|
| R1 planted | the same transform code on a Gauss series (G2's, as an a = 1 series) returns the closed-form b_0(a), rel ≤ 1e-30; `--mutate=binom` must fail it |
| R2 Gauss law for W (premise of option (b)) | the ladder's d log10 b_0 / d log10(1+a) on a ∈ [0, 1] lies in the model's range Re(σ−N) ∈ [−1.0, 5.64] (from G_0 on the ladder); otherwise BAD for option (b) |
| R3 Stokes part | W > 100 × \|S-part\| at every a ≤ 1, where S-part = δb_0 × 10^(−22.81) (#1129's B_1 ratio, ladder vs fm0); if so, b_0 on solutions is not the Stokes amplitude: BAD for option (b) |
| R4 z = ∞ part | the ladder's log10 b_0 at a = 8 and 16 differs by N log10(v_16/v_8) within 0.2 decades (Z_a ∝ v^N, v = a/(1+a)) |
| R5 join weight (reported) | b_0 (1+a)^N t_J^N at x_J = 0.7 for each a, beside the 1e-64 join bar |

Every number is reported per field as max over θ. Verdicts follow the rows above, written before the run.

## Step 1 results (2026-12-01 03:13 UTC, `gauss_b0.py`, exit 0, 3 s; controls exit 0)

| Check | Result | Verdict |
|---|---|---|
| G1 h_N = C R | log10 rel dev −78.30, −78.55, −77.17, −76.85 (bar −50) | PASS |
| G2 transform vs Cauchy | log10 rel −75.94, −75.80, −90.75, −85.11 at a 0, 0.5, 2, 8 (bar −30) | PASS |
| G3 Möbius law, O(1/N²) residual | log-slope −1.994 to −1.999 over 6 (s, a) (window [−2.2, −1.8]) | PASS |
| G4 R's 1/N expansion | terms for 25 digits: 9, 6, 5, 4 (s 3.44i) and 8, 6, 5, 4 (s 0.3+1.7i) at D 1e3, 1e4, 1e5, 1e6; error vs next term ≤ 0.001 decades | PASS |

Controls (`gauss_b0_controls.log`): `--mutate=C` fails G1 only, `binom` G2 only, `law` G3 only, `bern` G4 only.
Logs: `gauss_b0.log`, `gauss_b0.json`, `gauss_b0_controls.log`, `gauss_b0_controls.json`.

## Step 3 results (2026-12-01 03:15–03:19 UTC, `b0_real.py`)

Inputs: raw I1129-mac/planted `ampl_D1000_ladder_b641.npz` (blob 9674e354), `ampl_D1000_b641.npz` (fm0, blob c2e2384c),
`ampl_D2000_b326.npz` (the D 2000 ladder state, blob 46767eaa), read from local copies whose `git hash-object` equals
those blobs. Runs: `--planted` exit 0; `--planted --mutate=binom` exit 1 (fires); D 1e3 with `--fm0` exit 0 (109 s);
D 2000 without fm0 exit 0 (78 s). `b0_table.py` prints the summary rows (`b0_table.log`).

| Row | D 1e3 (N 499) | Verdict |
|---|---|---|
| R1 planted | worst log10 rel −98.12 (bar −30); control 2.74 | PASS |
| R2 W's slope on [0, 1] | per θ −25.1 to −10.8 over fields (max over θ −18.2 to −16.3), against Re(σ−N) ∈ [−1.00, 5.64] | BAD for option (b) |
| R3 W against the Stokes part | min over fields and a ≤ 1 of log10 W/S = 18.94 (bar 2) | W dominates: BAD for option (b) |
| R4 z = ∞ part at a 8 → 16 | deviation from N log10(v_16/v_8) = 12.39: +0.05, −0.05, −0.05, +0.02, +0.08 (U V X c G; bar 0.2) | OK |
| R5 join weight at x_J 0.7 (reported) | max over fields log10 b_0((1+a)t_J)^N: −164.78, −142.88, −127.20, −106.45, −84.64, −67.46, −43.71, −20.41 at a 0, ¼, ½, 1, 2, 4, 8, 16 | below 1e-64 for a ≤ 4 |

Per-field tables (W, cancellation, fm0 − ladder, W/S, join) are in `b0_real_D1000.log`.

D 2000 (N 999, reported, no fm0 pair, so no R3):

| Row | D 2000 |
|---|---|
| R2 W's slope on [0, 1] | per θ −13.6 to +0.8 (max over θ −8.4 to −6.6) |
| R4 | deviation −18.34 to −12.75: N log10(8/9) = −51.1 puts the z = ∞ part at a 8 far below W there, so a 8 is not in its regime at N 999 (no criterion was written for D 2000) |
| log10 C_Z = log10 b_0(16) − N log10(16/17) | U −4.51, V −4.64, X −6.91, c −3.85, G −3.36 (D 1e3: −4.05, −4.19, −6.31, −3.55, −3.06) |
| R5 join weight | −313.18, −267.10, −233.53, −188.00, −138.00, −95.44, −67.39, −38.08 at a 0 … 16; below 1e-64 for a ≤ 8 |

Cancellation in the D 2000 transform reaches 55.8 decades (a 0) and 53.8 (a 16). #1129 measured the 213-bit series
against the 326-bit one at 1.651e-34 at order N (a 8, `cmp_D2000_a8_b213_b326`). If the 326-bit file's error is that
times 2^−113 (assumed, not measured), the worst row keeps about 12 digits.

The ± here: none. Each number is one measured value or difference; the S-part assumes b_0 linear in Δ over 1e-10
(#1129's B_1 is), and scales the fm0 − ladder difference by #1129's ratio 10^−22.81.

## Check X1: the transform against #1129's direct series (written 2026-12-01 03:23 UTC, before its run)

`b0_direct_cmp.py` compares b_0(a) from the a = 1 series by the transform (as in `b0_real.py`) with the order-N
coefficient of #1129's series computed directly at that a, y_N^(a)/(1+a)^N. The two share the series code (`ampl.py`)
but not the transform. Pairs: D 1e3 ladder at a 4 and 8 (`ampl_D1000_ladder_a4_b326_K700`, `_a8_b326_K700`, against
`ampl_D1000_ladder_b641`) and D 2000 at a 8 (`ampl_D2000_a8_b326`, against `ampl_D2000_b326`).

| Check | Criterion | Control that must fail it |
|---|---|---|
| X1 | per field, max over θ of the difference over max over θ of the direct value ≤ 1e-10, at every pair | `--mutate=order`: the direct series' order N−1 in place of N |

X1 results (2026-12-01 03:24–03:27 UTC, `b0_direct_cmp.log`; direct files' blobs 8b4165a6, 7d4feea6, 8df2fc91):

| Pair | log10 rel per field (U V X c G) | Verdict |
|---|---|---|
| D 1e3, a 4 | −69.71 −69.71 −70.00 −70.36 −70.00 | PASS |
| D 1e3, a 8 | −74.75 −74.71 −77.13 −80.67 −77.25 | PASS |
| D 2000, a 8 | −31.03 −31.03 −32.08 −33.36 −32.08 | PASS |
| control `--mutate=order` (D 1e3, a 4) | +0.81 … +0.91 | fires (rc 1) |

Runs rc 0, 0, 1. The D 2000 margin is the transform's 51-decade cancellation on 326-bit data.
