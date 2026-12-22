# REPORT: #1128, where the n⁻³ of the two-series join comes from (t5, branch wip/i1128-power)

Started 2026-12-22 16:59 UTC (`start.txt`), stopped 2026-12-22 20:22 UTC.

## Verdict

The n⁻³ is **not derived**. What I established (numerical evidence, M = 3, D 30 to 1000, 82 stored solutions, E = 1):

1. **Step 2.** The 4 × 4 Schur complement S of the hp-scaled J on fixed harmonic test vectors carries J's four small singular
   values to 18% (σ_i(S)/σ_i(J) = 1.001 to 1.179), with J_ll in [1.295, 3.749] at every D and det J = det J_ll det S to 3.6·10⁻⁴⁶.
   S's p + m rows are not n^p(a + b cos + c sin) of the phase: they are a pole ρ(n)/sin(πk₀) + regular, k₀ the real zero of
   det L_k (S sin πk₀ spreads 1.03 to 1.12 where S spreads 5.9 to 6.5 over D 88 to 98.5). The phase row's entries fall as
   n^−½ (−0.5003), n^−3/2 (−1.5017, −1.5007, −1.4973).
2. **The n⁻³ is the band block's.** The band's own U block (the band part Jb of J, rows U, columns m_h and Δ) has three singular
   values: b₁ is the pole (its left vector is the null vector of L at k₀, overlap 0.9953 to 0.9998 at D 50 to 300), b₂ and b₃ fall as
   n^−2.87 to −2.98 over D 50 to 1000 (b₂ n³ = 11.0 to 17.2, b₃ n³ = 6.3 to 10.5). S's σ₁, σ₂ are 0.11 to 0.15 of b₃ and 0.26 to 0.47
   of b₂. Why −3 is not derived.
3. **Step 3 (phase).** In the windows the fit's κ and frequency f are interchangeable: only ν = f − κ/n_mid is fixed
   (3.0135, 3.0790, 3.1160 at n_mid 51, 95, 199.5, with spreads over fit choices). κ = 2 Im k₊ (6.20, 6.21, 6.12) is inside the spread
   in all three windows, so the test (6.50 and 5.90 within the fits' own uncertainty) **passes**; 2πk₀'s frequency is outside in all
   three. The factor 2, the drift of κ (fit 6.53, 5.95, 5.10; derived 6.20, 6.21, 6.12) and the mechanism are not derived.
4. **Step 4 (powers).** Derived: the scalings' powers (hp's code) and the phase row's −½ up to a constant (fit −0.5003, bar 0.05);
   checked symbolically: det(x + ωD_o) = x(x² + ω²), so the zeros at constant α, β are k = β/α, (β ± iω)/α. Read from the table:
   all other powers (−3/2, −4.5, −11, −6, −3). **The σ_min test failed**: the held-out assembled S gives 0.782, 1.206, 0.882 of
   the measured σ_min at D 300, 500, 1000 (bar 20%), a fit and not a derivation.
5. **Step 5 (M = 5).** **No converged point.** The Newton homotopy from the embedded M = 3 solution: D 120 has turning points of s
   at 0.03195 and −0.4573 (null vector c₀-dominated, §11.5's direction) and then rises to s = 0.99943 (41 steps); D 50 has none up to
   s = 0.99693 (41 steps), where ds ≈ 5·10⁻⁴ per unit of arclength. max |R F| at the ends 1.8·10⁻³ (D 50) and 3.6·10⁻⁴ (D 120); Newton on F
   stalls at 1.9·10⁻⁴ (D 50, from s = 0.981 and 0.9951). No continuation in D and no σ_min n³ at M = 5.
6. **Step 6.** Every control exits 1 (list below).

## Branch (`wip/i1128-power`, on origin/main f95b7b9c)

```
7841a2fa notes: section 14.5 at the end of the M = 5 runs
ba16efef notes: section 14.5, the M = 5 homotopy to s = 0.996 at D 50
95e6f9b5 notes: FACTORED_FORM_S section 14, where the join's n^-3 comes from
ee3bc361 join2_power: fold localization, Hermite turning points, docstring
53e6ed07 join2_power: the band block's three singular values and their phase
fa190592 join2_power: sympy checks, residue exponents, assembled sigma_min
e10a8838 join2_power: selftest with six mutations and the csv
3b87d335 join2_power: zeros of det L_k, fits of S(n), the phase test
1e8207a1 join2_power: Schur stage and chord-corrector homotopy
29cda188 join2_power: dump J at E = 1 and the M = 5 Newton homotopy
```
Patches: `~/out1128l/patches/0001..0010-*.patch` (made with `git format-patch origin/main..HEAD` after each commit; the last
commit's patch is the latest). Files: `notes/FACTORED_FORM_S.md` (section 14, 130 lines), `solver/factored_s/join2_power.py`,
`solver/factored_s/join2_power.csv` (3572 rows, written by the script), `SOFTWARE.md` (one generated count, 13 to 14, which
`make_doc_index.py check` needs; the task did not name this file).

## Commands (each from `~/w1128l/solver/factored_s` unless said; `PY` = `nice -n 10 ~/venv/bin/python`)

| command | exit | decisive line |
|---|---|---|
| `join2_power.py dump --out=~/out1128l/jac --procs=4` on the 82 json files (§12 sweep + fine scan) | 0 | `D 1000: F 2.47e-81  480 s`; 82 json files, 18 min |
| `join2_power.py schur --jac=JAC --csv=join2_power.csv` | 0 | `D 1000: sigma_min J 1.28445e-9 S 1.32992e-9  J_ll [1.415, 3.749]  det check 1.67e-47` |
| `join2_power.py zeros --jac=JAC --csv=join2_power.csv` | 0 | `D 1000: k_real - N 3.749838  k_plus - N 2.4204508 + 3.00098 i  omega 3.99174` |
| `join2_power.py fit --csv=join2_power.csv` | 0 | `D 300: sigma_min model 3.16e-08  measured (S) 4.041e-08  ratio 0.782` (D 500.4: 1.206, D 1000: 0.882); phase row `-0.5003` |
| `join2_power.py fit --csv=COPY --mutate=pole_shift` | 1 | `pole test U_c3/Delta ... max/min of abs(S sin(pi k0)) n^4.5 43.131` (bar 1.15) |
| `join2_power.py phase --csv=join2_power.csv` | 0 | `D 50-56.1: nu fit 3.0135 [2.9975, 3.0290] ... 2 Im k+ -> nu 3.0200 inside; 2 pi dk0/dn 3.2028 OUTSIDE` |
| `join2_power.py phase --csv=COPY --mutate=kappa_sign` | 1 | `derived kappa = -6.20 -> nu 3.2632 OUTSIDE` |
| `join2_power.py band --jac=JAC --csv=join2_power.csv` | 0 | `overlap(u1, null vector at k0) over D 50 to 300: min 0.99530`; b₂, b₃ ν 3.022, 3.022 / 3.077, 3.079 |
| `join2_power.py band ... --mutate=band_vec` | 1 | `overlap ... min 0.97133` (bar 0.99) |
| `join2_power.py band ... --mutate=kappa_sign` | 1 | b₂, b₃ ν against π + 2 Im k₊/n: DISAGREE |
| `join2_power.py sym` (under `ulimit -v 4500000`) | 0 | `sym: PASS` (D_o, det(x + ωD_o) − x(x² + ω²) = 0, zeros, block determinant) |
| `join2_power.py sym --mutate=sym_wrong` | 1 | `sym: FAIL` |
| `join2_power.py --selftest` | 0 | `selftest: PASS mutate=none` (toy turning points 0.20381594, −6.16560405 against 0.20382166, −6.16560510) |
| `join2_power.py --selftest --mutate=` rows, scale_power, planted_power, pole_sign, kappa_sign, fold | 1 each | `selftest: FAIL mutate=NAME` |
| `join2_power.py homotopy --M=5 --from=m3a_D50_M3_xl0.7.json --out=hom/M5_D50` (chord corrector, tolc 1e-15, resumed from steps 3) | killed at step 30 | `step 31: s 0.98111...` then final Newton `max|F| 8.0e-4 -> 1.9e-4 in 12 steps` |
| the same at D 120 | killed at step 30 | `TURNING POINT of s ... (cubic Hermite estimate of the fold 0.031951)` and a second at s = −0.4573, σ_min 1.36e-6 |
| `join2_power.py homotopy ... --out=hom/M5_D120_fold --resume=ckpt_step6 --maxsteps=7` | 0 | `TURNING POINT of s at s = 0.031857 (... fold 0.031951): sigma_min(J_y) 3.4880514e-7`; null vector in `M5_D120_fold_events.json` |
| `join2_power.py jy --D=50 --ckpt=...step27` | 0 | six small σ: 0.105, 0.025, 1.1e-3, 3.0e-5, 1.7e-5, 3.9e-6 (s = 0.9668) |
| `join2_power.py newton --D=50 --ckpt=...step36` | 1 | `Newton from the checkpoint (step 36, s = 0.99509072): max|F| 1.884e-04 after 3 steps` (floor) |
| `join2_power.py homotopy ... --corr=newton --nofinal=1` (D 50 and D 120, from ckpts; stopped by me at 20:15) | killed | `step 41: s 0.9969284 (D 50), 0.9994322 (D 120)`; larger steps fail (`corrector failed (|H| 2.72e-02 after 2)`) |
| `wrap_prose.py --since origin/main` | 0 | `0 of 155 files gained prose lines over 120 since origin/main` |
| `proof_status_lint.py` | 0 | `0 lines listed, 52 results in the reference` |
| `check_links.py` | 0 | `1661 links checked, 0 broken` |
| `make_doc_index.py check` | 0 | `check: pass` (after the generated SOFTWARE.md count) |
| `solver/proof/check_la_sites.py` | 0 | `0 left, 0 stale exemptions, 0 false premises` |

Logs of the final run of the checks: `~/out1128l/final_checks.log` (one line per command), `final_*.log`; the dump of the
Jacobians (raw, 82 json) is `~/out1128l/jac/`; the homotopy logs, checkpoints and events `~/out1128l/hom/`.

## What is not done

- The n⁻³ (the amplitude of the band block's b₂, b₃) and the map from them to S's σ₁, σ₂ (ratios 0.11 to 0.15 and 0.26 to 0.47).
- The factor 2 of κ = 2 Im k₊, its drift in n, and the anti-Stokes line's phase (step 3 asked for it; I did not touch it).
- Step 4's σ_min test (a fitted S misses by 22% and 21% at D 300, 500) and its derivation of the pole's residue exponent
  (−4.5) and of the phase row's −3/2.
- A converged M = 5 point (step 5): no continuation in D, no σ_min n³. The Newton corrector fails beyond arclength ≈ 1 per step, so
  a path of length 100 or more (if the valley is that long) is out of reach of this code in the time.
- D above 1000, x_l ≠ 1/√2 (E ≠ 1), M ≠ 3 for steps 2 to 4.
- The scripts' raw output (`~/out1128l/jac`, `~/out1128l/hom`, the logs) is not in the raw-data repository: I have no credentials.

## Wrong or misleading in the notes (reported, not fixed except as section 14 states)

1. §12.8: κ = 6.50 and 5.90 are single points of a family: κ and f are interchangeable in each window (D 50 to 56: (f, κ) = (3.40,
   19.75) has rms 0.00218, (π, 6.50) 0.00251). The windows fix ν = f − κ/n_mid only. "κ is a fit and is not derived" is right;
   "κ" is not even determined as a number.
2. §12.8's description of σ_min's oscillation as two harmonics of one phase is right for σ_min, not for S's entries: those are poles
   in k₀ (sign changes at ΔD = 2, spikes where k₀ is near an integer).
3. §12.4 reads the weak direction as c₀ with the band reaching it "through J's other rows": in S's terms the small block is
   (c₀, Δ) against (U, phase), and the left vector of the pole is the null vector of L at k₀ (overlap ≥ 0.995).
4. §12.3 quotes max |F| 10⁻⁷⁶ to 10⁻⁸¹ at the solutions from D 80; at x_l = 1/√2 the stored solutions at D 30 to 44 have
   1.9·10⁻³² to 7.9·10⁻⁵⁸ (the series tail). Not an error; J is exact at the stored point, but those four rows are not at a zero to 10⁻⁶⁰.
5. My forecast of 19:02 (the valley's residual would fall as e^(−aL), a = 0.7 to 1.4) was wrong: ds falls linearly in s (a turning point
   near 0.997 is likely at D 50), not as 1 − s.

## Proposed findings row (≤ 400 characters)

F### #1128 M = 3 join, D 30 to 1000 (numerical evidence): the small block is the 4 × 4 Schur complement of J (σ_i ratios 1.00 to 1.18); S's p + m rows are a pole ρ/sin(πk₀) in the real zero of det L_k; the band block's b₂, b₃ fall as n^−2.9; κ = 2 Im k₊ is inside the fit's spread. The n⁻³ is not derived. M = 5 homotopy: no converged point.

## Proposed issue comment

Step 1 to 7 of #1128 (branch `wip/i1128-power`, section 14 of `notes/FACTORED_FORM_S.md`, `solver/factored_s/join2_power.py` and `.csv`).

**The n⁻³ is not derived.** At the 82 stored M = 3 solutions (D 30 to 1000, E = 1) the 4 × 4 Schur complement S of J on fixed harmonic test vectors carries the four small singular values to 18%. S's p + m rows are a pole ρ(n)/sin(πk₀), k₀ the real zero of det L_k (the residue S sin πk₀ is smooth to 1.03 to 1.12 where S spreads 6×); §12.8's oscillation is k₀'s place among the integers. The band's own U block has three singular values: the pole (left vector = L's null vector at k₀, overlap ≥ 0.995) and b₂, b₃ ∝ n^(−2.9 to −3.0) over D 50 to 1000. Why −3 is not derived; the phase row's powers −½ (derived up to a constant) and −3/2 (read); det S ≈ 1.0·10⁶ n⁻¹¹/|sin πk₀|. The held-out assembled S misses σ_min by 22% and 21% at D 300 and 500.

**Phase.** κ and the frequency f are interchangeable in §12.8's windows; only ν = f − κ/n_mid is fixed (3.0135 [2.9975, 3.0290], 3.0790 [3.0745, 3.0840], 3.1160 [3.1000, 3.1320]). κ = 2 Im k₊ (6.20, 6.21, 6.12) is inside the spread in all three windows (fits 6.53, 5.95, 5.10); 2πk₀'s frequency is outside in all three. The 2 and the drift are not derived.

**M = 5.** The Newton homotopy from the embedded M = 3 solution has no converged point: D 120 turns in s at 0.032 and −0.457 (c₀-dominated null vector), D 50 reaches s = 0.9951 in 36 steps without a turning point, both stop near s = 0.997 with max |R F| ≈ 2·10⁻³. No continuation in D.

Controls: `--selftest --mutate=rows|scale_power|planted_power|pole_sign|kappa_sign|fold`, `sym --mutate=sym_wrong`, `fit --mutate=pole_shift`, `phase --mutate=kappa_sign`, `band --mutate=band_vec|kappa_sign` each exit 1; the unmutated runs exit 0.
