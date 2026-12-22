# REPORT: the two-series join at small M (#1128, step 1 of notes/SLAVING_REVIEW.md section 8)

Start 2026-12-22 04:22 UTC (`start.txt`); this report written at 06:2x UTC, inside the 3 h cap. Branch `wip/i1128-join` in
`~/w1128j`, patches in `~/out1128j/patches/`, raw output in `~/out1128j/raw/I1128-sprite/` (t5 moves it to the raw-data
repository; it has no clone here). The section is notes/FACTORED_FORM_S.md section 11.

## Verdict

**With A₀ alone the M-truncated join has no isolated solution, so it is not a finite part to certify** (numerical evidence,
D 1000, 126 digits, M = 3, 4, 5, 8). Its Jacobian (3M + 1 square) has rank 2M + 1: M singular values are at the noise of
the series' order and of the arithmetic (scaled J: 2.2·10⁻⁷⁴, 3.7·10⁻⁸¹, 5.9·10⁻⁸⁴, 4.6·10⁻⁶³ at M 3, 4, 5, 8; 1.7·10⁻⁷⁷ at
M 8 with 700 bits and order 200), against the stop rule's 10⁻⁴⁰. The rest sit between 3.8 and 1.2·10⁻² to 2.8·10⁻², with no
decay in M. **Both arms of the stop rule fire, at M 3 already**; I ran M 5 and 8 as asked and stopped (no D 4000).

- Δ lies 0.9995, 0.9989, 0.9983 inside the null space (M 3, 5, 8). Δ held at Δ_M + 0.1: the other unknowns solve the rows to
  2·10⁻⁷⁷ (M 3), 9·10⁻⁷⁴ (M 5).
- Newton from the state's low harmonics reaches the rows' floor in 4 steps (M 3 refuses a 5th). From perturbed starts (10⁻³,
  10⁻⁶ in the scaled variables, 9·10⁻⁴ and 9·10⁻⁷ away) it lands 5.1 to 6.3 times as far away at every M: it does not return.
  Δ_M − Δ(1000) = −9.1·10⁻⁴, +2.1·10⁻⁶, −1.3·10⁻⁸ at M 3, 5, 8 is where Newton came to rest, not a truncation error. No rate
  per harmonic exists.
- The cause (a reading): the null space's left vectors are the p + m rows (the fast probe U), both series being slow. The
  horizon band E¹A₁ (orders ≥ N), which A₀ drops, is what selects. Control: at D 300 the same code with A₀ alone (a = 1, order
  140 < N) has 3 null σ at M 3 and 5 at M 5; with the band (a = 0, order 506) none: σ_min 1.6·10⁻⁵ (M 3, at its solution),
  1.1·10⁻⁷, 1.2·10⁻⁶, 2.4·10⁻⁹, 8.8·10⁻¹¹ (M 4, 5, 6, 8, read at the start). At M 3 Newton returns from both perturbed
  starts. Δ_3 − Δ(300) = −8.2·10⁻² with the band.
- The band costs the order growth the factoring was to remove (order 3 N to 3.4 N). The next step the data point to is an
  equation for A₁ (E¹A₁ at an order that does not grow), not a radii polynomial on A₀ alone.

No certificate is claimed.

## The branch's commits (origin/main..HEAD)

```
688e6a20 make_doc_index: refresh SOFTWARE.md's solver/factored_s count
2480bc2c notes: record the two-series join's conditioning at small M (#1128)
2512358c join2_table: tabulate the join's records
a4c49c20 join2_mp: add the solve driver, null-space reading and pseudo-inverse Newton
381acd20 notes: forecast the two-series join's Delta and sigma_min at M 3, 5, 8
d1b6064e join2_mp: add the two-series join at small M with an exact Jacobian
```

The forecast commit (381acd20) is before every solve (committed 04:36:53 UTC; the first solve, a pilot at M 3, ran at 04:37:30); a fixup of the later commits was folded
into a4c49c20 and 2480bc2c with `git rebase --autosquash`.

## Commands run, exit codes, decisive lines

All from `~/w1128j/solver/factored_s` with `~/venv/bin/python`, `nice -n 10`. Logs are in `raw/I1128-sprite/`.

| command | exit | decisive line |
|---|---|---|
| `join2_mp.py --check` | 0 | `checks: PASS mutate=none` (check_pass.log; 7 checks; row of the stored state 3.8·10⁻⁵², J against a difference quotient 2.0·10⁻⁷⁰) |
| `join2_mp.py --check --mutate=centre` | 1 | `FAIL 1a centre ... 1e0.0` |
| `join2_mp.py --check --mutate=horizon` | 1 | `FAIL 1a horizon ... 1e-29.6`, `FAIL 1b horizon ... 6.64e-30` |
| `join2_mp.py --check --mutate=state` | 1 | `FAIL 2 ... max \|F\| 1.14e-01` |
| `join2_mp.py --check --mutate=jac` | 1 | `FAIL 3 ... column error 2.0e+00` |
| `join2_table.py raw/I1128-sprite` | 0 | `null counts agree with the runs' own: yes` |
| `join2_table.py raw/I1128-sprite --mutate=rank` | 1 | `null counts agree ... NO (7 files)` |
| `wrap_prose.py --since origin/main` | 0 | `0 of 153 files gained prose lines over 120` |
| `proof_status_lint.py` | 0 | `0 lines listed, 52 results in the reference` |
| `check_links.py` | 0 | `1638 links checked, 0 broken` |
| `make_doc_index.py check` | 0 | `check: pass` (after `make_doc_index.py write`, which changed SOFTWARE.md's count 9 → 11) |
| `solver/proof/check_la_sites.py` | 0 | `0 left, 0 stale exemptions, 0 false premises` |

The solves were started with `nohup ... &`, so their exit codes were not captured; each finished log ends with
`total N s`, and the stopped runs were killed by me (listed in the raw README). The solves:

- `--solve --M=3|5|8 --D=1000 --pert=1e-3,1e-6` (+ `--M=4` pilot): `M3_D1000.log` etc.; `scaled singular values` and
  `singular values below 1e-30 sigma_max: 3 | 5 | 8` are the decisive lines. 284, 658, 1593 s.
- `--scan=1e-3,1e-2,1e-1` at M 3 and 5, `--bits=700 --ks=200 --scan=1e-2` at M 8; M 3 at order 60, 100, 240.
- D 300: `--a=0 --ks=506 --K=300` at M 3 (`--pert`), `--steps=0` at M 4, 5, 6, 8; `--a=1 --ks=140` at M 3 and 5; D 1000
  `--a=0 --ks=1500 --steps=0` at M 3.
- Stopped, not converged (logs kept): D 300 M 5 and M 8 Newton and M 5 Levenberg-Marquardt (12 steps, F 2.7·10⁻⁴ → 2.4·10⁻⁷),
  D 1000 M 3 Newton with the band at order 1500 (F 3.3·10⁻² → 6.9·10⁻³) and at order 800 (series tail 7.8·10⁻¹⁷, not
  converged), D 1000 M 5 at order 800.

## What is not done

- D 4000 and any second D (the stop rule fired). M above 8. A Jacobian of the M 48 state.
- Newton from the stored state to a band solution at M 4 to 8 (D 300) and at D 1000: it stalls. The band's σ_min at M 4 to 8 is
  read at the start, where J may differ from its value at a solution; at D 1000 only M 3 was read, at a start far from a
  solution (F 3.3·10⁻²).
- hp's d/dθ matrices and −ω D_e·1 term (the stored-state row misses 3.8·10⁻⁵² against its 2.3·10⁻⁵³, which section 5's
  10⁻⁵¹·⁷ explains; not checked beyond that). Step 2 (the radii polynomial), as told.
- The forecast's claims are scored in `forecast.md` and notes section 11.3: σ_min wrong by 60 to 70 decades, perturbed
  starts do not return, Δ_M − Δ meaningless; the run-time forecast was met.

## Anything wrong in the notes

- FACTORED_FORM_S.md section 9 ("the join's sensitivity to Δ through A₀ alone is not measured"; "the two-series join ...
  conditioning is not measured") is now measured: Δ is not determined. Section 8's "no new equations ... the rows at x_l stay
  today's last-node rows" is right for the residual at a converged state and wrong for a solve. I did not edit those
  sections (the task names only a new section).
- SLAVING_REVIEW.md section 8: its stop rule fires at M 3. Its "A₀ to order 160" is 170 here (tail 2.8·10⁻⁸³ at the last node).
- FACTORED_FORM_S.md section 5 quotes 10⁻⁵¹·⁶⁶ for the exact-matrices miss at D 1000: reproduced as 3.8·10⁻⁵² (10⁻⁵¹·⁴) here
  with the join's rows (not a discrepancy of substance).

## Proposed findings row (≤ 400 characters, *numerical evidence*)

F-new: The two-series join of form S with A0 alone (centre series to x_l 0.7, A0 order 170, D 1000, M 3 to 8, 126 digits) has Jacobian rank 2M + 1 of 3M + 1: M singular values below 5e-63, Delta 0.998 inside the null space, Newton does not return from 1e-3 or 1e-6 starts. With the horizon band (D 300, M 3) sigma_min 1.6e-5. Numerical evidence; no certificate. (361 characters)

## Proposed issue comment

> #1128 step 1 (branch `wip/i1128-join`, FACTORED_FORM_S.md section 11, raw `I1128-sprite/`).
> The M-truncated two-series join with A₀ alone does not determine Δ: its Jacobian has rank 2M + 1 of 3M + 1 at M = 3, 4, 5, 8
> (D 1000, 126 digits). M singular values are at noise, ≤ 5·10⁻⁶³, against the stop rule's 10⁻⁴⁰, and fall as the order and the
> precision rise. Δ lies 0.998 in the null space; Δ held at Δ_M + 0.1 still solves the rows to 10⁻⁷³. Newton reaches the floor
> in 4 steps and does not return from 10⁻³ or 10⁻⁶ perturbed starts (lands 5 to 6 times as far away). Both stop-rule arms fire at
> M 3; I stopped after M 8 and did not run D 4000. The left null vectors are the p + m rows, and the same code with the horizon
> band (D 300, a = 0, order 506 = 3.4 N) is regular (σ_min 1.6·10⁻⁵ at M 3, 8.8·10⁻¹¹ at M 8 read at the start), so the band E¹A₁ is what
> selects. Checks: series against form S's rows, against mobius_mp.py and interior_s.centre0, the stored D 1000 state's rows at
> 3.8·10⁻⁵², J against a difference quotient (2·10⁻⁷⁰); four mutations each exit 1. No certificate. Not done: the band at D 1000
> (Newton stalls from the truncated start), M above 8.
