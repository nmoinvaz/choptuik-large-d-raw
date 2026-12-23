# REPORT: independent review of the M = 3 certificate for B8 and (H8)(ii) (#364), 2026-12-22 22:32 to 23:35 UTC

## Verdict

**Holds, with two gaps to name and three corrections to the text.** No error in the closure (arc mode, K = 4, every n >= e^15,
box of A(3)'s zero) or in (H8)(ii) (n >= e^65.4 against delta_ref = 200). Review: `proof/B8_M3_review.md` (119 lines).
Gaps: A4, delta_ref = (1, 200, 10, 20) is B5(1)'s number, B5(3)'s (H8)(ii) is not written, and the slack at 65.4 is 0.268 of 199.73;
A3, d0: my series gives |c_5(0)|_1 = 7.46e5 at M = 3 (82x inside the closing d0 = 6.1e7; closure holds to 1e9), formal evidence only.
Text: A2's factor 1e6 is immaterial (F_max = 4e151, no derivative of eta enters Phi); 15.3 writes det(Omega + I) where the code has the
equal det(2 Omega + I) plus commutator; 14.2's absf remark is outdated (also in the author's report).

## Branch wip/i364-review (patches in ~/out364r/patches/, last three are mine)

```
856882a5 proof: B8_M3_review.md, review scripts and direct-test data (#364)
efe6e16a b8m3_review: kernel input, identities at K = 3, 4, c_5(0), controls (#364)
4352689f b8m3_review: direct remainder test, T_Phi and eta margin checks (#364)
```
Files: proof/B8_M3_review.md; solver/proof/b8m3_review_{direct,ode,tphi,eta,kernel,ident,c5}.py; data/b8m3_review_direct.csv (265 rows);
SOFTWARE.md (folder count, `make_doc_index.py write`); check_la_sites.py: one EXEMPT entry (DD364R) for direct, ode, eta, kernel
(not in my task's file list; needed for the required exit 0). Logs: ~/out364r/*.log, forecast.md (scored).

## Commands (cwd solver/proof; exit code, decisive line)

| command | exit | decisive line |
|---|---|---|
| `b8m3_review_direct.py 15,20 --kp=9 --csv=...` (19 min) | 0 | 53 pts each; largest ratio V .0072/.083, S .013/.152, b^ .113/.247, c .072/.150 |
| `b8m3_review_direct.py 30,50,70 --kp=6` | 0 | V .129, S .244, b^ .253, c .154 (same at 50 and 70) |
| `b8m3_review_direct.py 15 --kp=5 --ctl=series / weight / hdiv` | 1 each | S 7.7e15, b^ 1e11 / all four > 1 / h/17.8 |
| `b8m3_review_direct.py 15 --kp=6 --ctl=gauge` | 0 | c ratio .29 (light-cone gauge offset, physical d0) |
| `b8m3_review_ode.py 15 --kp=6` (float64 Radau, rtol 1e-9) | 0 | at |x| = 90: V .0072 S .0131 b^ .113 c .072, equal to the series; |ODE - series| 1.2e-10 vs R_V 1.4e-7 |
| `b8m3_review_ode.py 15 --kp=6 --ctl=slow` | 1 | V doubled at the start |
| `b8m3_review_tphi.py` | 0 | T_Phi = 181.3951255 (mu = +-3), 165.8787 (+-1); top-degree P_j, C_j vs series_arb 3.9e-45 |
| same `--mutate=A1001 / xc` | 1 each | 182.03 / 210.08 |
| `b8m3_review_eta.py` / `--factor=1e200` | 0 / 1 | smallest F_max over proved rows 4.4e151 |
| `b8m3_review_kernel.py` / `20 --ctl=h1000` | 0 / 1 | ||H'||_1 0.0697 <= hp 0.0763 (15); 0.00937 <= 0.00950 (20) |
| `b8m3_review_ident.py` / `--mutate=rho2old` / `--mutate=q` | 0 / 1 / 1 | M = 3, K = 3, 4: <= 3e-78 |
| `b8m3_review_c5.py --kp=7` | 0 | |c_k(0)|_1 k = 5, 6, 7: 7.46e5, 1.97e7, 4.61e8 |
| `b8m3_cert.py scan 15,20 --box=zero --d0=3e8,1e9,1e10 --slacks=1.1,1.5,3` | | closes except 1e10 at ln n = 15 ("c lower bound") |
| `wrap_prose.py --since origin/main`, `proof_status_lint.py`, `check_links.py`, `make_doc_index.py check`, `check_la_sites.py` (+ `--selftest`) | 0 each | |
| `check_csv_makers.py` | 1 | 14 FAILs, none mine: b8_gain_*.csv (11) and b8m3_{ref,scan,widths}.csv, from the base branch |

## Not done

- A(3)'s own certificate (start-value lemma, Braaksma), lemma S(3)'s run, B5(3)'s text; no reimplementation of `b8m_bounds.improve` or
  Lemma K's cell sums. My tests bound the true remainder (ratio <= 0.25) and the kernel input (within 1.01 x of the bound at ln n = 20).
- The ODE test resolves R only for |x| > 30 (float64).
- Full mode (ln n >= 180), K != 4, Lemma LC(3).

## Anything wrong in the notes (reported, not fixed)

1. B3_scope.md 15.4 A2: the 1e6 and "not redone" (finding 3 of the review). 15.3: det(Omega + I) vs the code's det(2 Omega + I) + commutator (equal).
2. B3_scope.md 14.2 absf remark (outdated); 14.1 header text "no certificate code was written" (the author's list item 1).
3. 15.1 and 15.5: "(H8)(ii) at delta_ref = 200" is M = 1's delta_ref; T_Phi = 181.4 leaves 18.6 for everything else.
4. `b8m3_h8.py:121`: `arb(L)` of a float, `Geo` takes the decimal string; relative 1e-13 in the series weights, harmless at margin 1e-3.
5. `check_csv_makers.py` fails on 14 CSVs of the base branch (b8_gain_*.csv, b8m3_ref/scan/widths.csv): no tracked script names them.
6. My first ODE run (rtol 1e-13) never finished (Radau at 31151 steps for x <= 3 at 1e-11): float64 stiffness noise ~ n * 1e-16.

## Proposed findings row (status word: certified, with named conditions)

`#364 B8(3), arc mode, K = 4, n >= e^15, A(3) box, and (H8)(ii) at M = 3 from e^65.4 (delta_ref 200, M = 1's): certified; reviewed: true remainder <= 0.25 of the bound at 53 points per ln n 15 to 70, T_Phi 181.395 and kernel input reproduced. Conditional on A(3) (start-value lemma, Braaksma), lemma S(3), d0 (Lemma LC(3) missing; |c_5(0)|_1 = 7.5e5), and B5(3)'s own delta_ref.`

## Proposed issue comment

Independent review of #364's M = 3 certificate (proof/B8_M3_review.md, branch wip/i364-review): holds. Closure at ln n >= 15 and (H8)(ii) at ln n >= 65.4 reproduced as far as I can test: the true remainder of the M = 3 model (series of the original equations to e^9, and a float64 integration of the ODEs at ln n = 15) is at most 0.25 of the certified bound at 53 points per ln n in {15, 20, 30, 50, 70}; T_Phi = 181.3951; Lemma R's identities hold at K = 3, 4; Lemma K's input is within 1% of the bound at ln n = 20. Two gaps to name: delta_ref = 200 is M = 1's (slack 0.27 at 65.4), and d0 rests on Lemma LC(3) (my estimate |c_5(0)|_1 = 7.5e5, closure holds to 1e9). Three text corrections: A2's 1e6 (any factor below 1e150 works), 15.3's det(Omega + I), 14.2's absf remark. Controls of mine: 10, each exits 1.

## Notes

- I read the author's report (~/out364k/REPORT.md) only after proof/B8_M3_review.md was written. It lists the same absf remark; nothing else
  in it conflicts with my findings. The author's A2 text says "no factor up to 1e20 matters"; mine gives 4e151 at ln n = 65.4.
- A planned control `ode --ctl=c0` (c(0) + 1e5 n^-5) is inert at the far points where the ODE is resolved (the offset is 1e-28 against R = 1e-8)
  and was removed from the script; it is not counted.
