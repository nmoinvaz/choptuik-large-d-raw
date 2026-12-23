# Report: Lemma J at M = 3, (H-J), and the matching point it allows (#364)

Started 2026-12-23 03:35 UTC (`start.txt`); this report 2026-12-23 06:05 UTC. Branch `wip/i364-lemmaj3`, from b4990d5a.
Write-up: `proof/B3_scope.md` section 17 (130 lines). Raw: `~/out364n/rawfolder/` (for `I364-sprite/lcj/`), patches `~/out364n/patches/`.

## Verdict

1. **Lemma J as written does not reach any u* that Theorem B(3) uses.** Lemma LC(3) in full mode closes with its Lipschitz
   contraction up to Z_B = 0.003495 and fails at 0.0035, at ln n = 66, 100 and 180 alike (h, d₀ = 2.3845×10⁷ and the failing
   iteration's last change agree to 9 digits). Lemma J(3) holds for every u* ≤ Z_B: θ = 0.16740, θ₀ = 2.03×10⁻⁴ (M = 1: 0.17593,
   5.84×10⁻⁵ at 0.0085, which come back through the ported code). B(3)'s best rows are u* = 0.0125 (reading r) and 0.0275 to 0.035
   (reading inv): 3.6 and 8 to 10 times the cap. LC's closure binds (θ_LC = 0.9907), not Lemma J. *Certified* (computer-assisted).
2. **Cost.** With u* = 0.00349: ln n₀(3) = 168.0 (reading r, f = 1), 167.8 (inv); 174.2 and 174.0 with f = f₁ = 501.8. Uncapped:
   66.1 and 72.3 (r), 62.9 and 69.1 (inv; B8's floor 64.97). *Numerical evidence* (double precision).
3. **What replaces it: Route 1 as a lemma (J1).** Its main inequality (label map I + R̃ invertible, J on the arc part contracts) passes
   at M = 1, u* = 0.0092 (σ_min 1.008, r = 0.061; J-arc θ 6.3×10⁻⁴) and M = 3, u* = 0.0125 (σ_min 0.889, r = 0.970, J-arc θ 0.013).
   The hypotheses fail at M = 3, not the inequality. **New finding: lemma S(3) over the real box closes only to r_p = 0.110, so the
   tube with its Cauchy discs ends at u* ≤ 0.0056** (M = 1: 0.0094). The rows 0.0125 to 0.04 of B3_scope 11.7 and 13.1 lie outside it.
   At u* = 0.0055, ln n₀(3) = 115.2 (r), 114.9 (inv). *Conjecture* (lemma), *numerical evidence* (test).
4. **σ symmetry and double sector at M = 3:** *proved* given the closure; nothing stops them (17.6, `b8m3_sigma.py`).

## Branch

```
f0f2d4e3 proof: B3_scope.md section 17, Lemma J at M = 3 (#364)
513fddac b8m3_lcj: records of Lemma LC(3) and J(3) at Z_B = 0.003495
7090edf7 b8m3_sigma: sigma covariance of the series and the box
227e0a71 b8m3_lcj: Lemma J at M harmonics, a driver on b8m_lcj
804dfb94 b8m3_lc: full outer mode with a fixed radius, --outer=full --zb
```
`b8m_lcj.py`, `b8m_lc.py` and every other certificate script are unedited. Patches: `~/out364n/patches/000{1..5}-*.patch`.

## Forecast and its score (`forecast.md`, written 03:42 UTC before the scans; scored 05:20)

| item | forecast | measured |
|---|---|---|
| Z_B at ln n 66, 100, 180 | 0.0032, 0.0033, 0.0033 | 0.003495 at all three (inside the bars, 6 % high); fails at 0.0035 |
| LC Lipschitz θ at the limit | 0.90 to 0.97 | 0.9674 (0.00345), 0.9821 (0.00348), 0.9907 (0.003495) |
| Lemma J(3) θ, θ₀ | 0.15, 10⁻⁴ | 0.1674, 2.0×10⁻⁴ |
| ln n₀(3) with the cap | 175 (150 to 200) | 168.0 |
| Route 1 passes at both points | yes | yes |
| not forecast | | lemma S(3) cap 0.0056 |

## Commands, exit codes, decisive lines

All in `solver/proof/`, `~/venv/bin/python`, under `nice -n 10`, at most 4 processes. Logs in `rawfolder/`. The quick checks were
rerun from the committed tree by `final_checks.sh` (`final/exit_codes.txt`).

| command | exit | decisive line |
|---|---|---|
| `b8m3_lcj.py --M=1 --log=b8m_lc_K4.log --L0=73.89 --ustar=0.0081` | 0 | θ = 0.17592968265407918 (stored …07846), θ₀ 5.8367×10⁻⁵; Γ entries within 9.6×10⁻¹⁵ |
| `b8m3_lc.py m1check 73.89 --outer=full --stored=b8m_lc_K4.log` | 0 | 111 numbers, largest relative difference 8.96×10⁻¹⁵ |
| `b8m3_lc.py scan 45 --M=1 --box=m1:2e-6 --outer=full --zb=0.0101` | 1 | `c lower bound on F` |
| same with `--zb=0.0090`, `0.0095`, `--kappa1=0.6/73.89` | 0 | close; the last equals `b8m_lc.py 4 45 … --kappa1=0.6/73.89` (111 numbers, 8.96×10⁻¹⁵, d₀ 3.5863×10⁶) |
| `b8m3_lc.py scan 15 --M=3 --box=uniq` (default arc) | 0 | d₀ = 24282967.0578 and every h equal to `data/b8m3_lc.csv` |
| `b8m3_lc.py check --M=3` | 0 | |
| `b8m3_lc.py scan L --M=3 --box=uniq --outer=full --zb=Z`, L = 66, 100, 180 | 0 if it closes, 1 if not (exit codes of the scans themselves not captured; the `closes` field is in every record) | closes at Z = 0.0030 (66, 100, 180), 0.0032, 0.0033, 0.0034 (100), 0.00345, 0.003495 (66, 100, 180), 0.00348 (100; 66, 180 inside `lip`), 0.00349 (100); fails at 0.0035 (all three): 200 iterations, last change 6.6338×10⁻⁵ |
| `b8m3_lc.py scan 180 --M=3 --box=uniq --outer=full` (κ₁ = 0.6, Z_B = 0.003489) | not captured | closes, slack 1.5 |
| `b8m3_lc.py lip L --M=3 --box=uniq --outer=full --zb=Z` | 0 (θ < 1) | θ_LC 0.9098 (100, 0.0033), 0.9674 (0.00345; 66, 100, 180), 0.9821 (0.00348; 66, 100, 180), 0.9907 (0.003495; 66, 100, 180) |
| `b8m_lc.py --lipcheck=lip_….json` (the original script on my matrices) | 0 | θ = 0.9674, 0.9821, 0.9098 as saved |
| `b8m3_lc.py monotone 66 --M=3 --box=uniq --outer=full --zb=0.00345 --grid=0.5,1,2,10,34,114,1000` | 0 | P_n(h) < h at all 7 larger n (ratio 0.9901) |
| same with `--grid=40,55,60 --mutate=nmono` | 1 | P/h 4.8×10⁸ at ln n = 26; no closure at 6 |
| `b8m3_lc.py exponents L --M=3` (66, 100, 180) | 0 | Re ν_j > N_L; |Im(ν_i − ν_j)| ≥ 7.39 |
| `b8m3_lcj.py --M=3 --log=b8m3_lc_full_zb0.003495_L{66,100,180}.json --zb=0.003495 --ustar=0.00349` | 0 | PROVED, θ = 0.16740, θ₀ = 2.0265×10⁻⁴ each |
| `--mutate=kernel`, `Om` (M = 3 and M = 1) | 0 (caught) | θ = 4.8×10⁴⁰, 457 (M = 3); 1.2×10³⁰, 283 (M = 1: B_chain 14's) |
| `--mutate=ustar|xF|radius|nolip|box` (M = 3 and M = 1), and `--ustar=0.0035` | 1 each | refused |
| `--mutate=Om1` | 3 | θ = 0.1012: not a control, shows the factor M = 3 in ‖Ω‖ |
| `b8m3_lcj_probe.py --M=3 --json=b8m3_lcj_zb0.003495_L100.json --K=6` (M = 1: `--K=8`) | 0 | ratios series/bound 0.892, 0.230, 0.894 (M = 1: 0.835, 0.347, 0.838) |
| same, `--mutate=scale` (M = 1, 3), `omega` (M = 3) | 1 | scale 89.2 and omega 0.129 outside the bars; omega at M = 1 exits 0 by design |
| `b8m3_lcj.py --outer=arc` M = 1 (ln 45), M = 3 (ln 20), arc records with Lipschitz θ 0.0483, 0.1945 | 0 | θ = 6.3×10⁻⁴, 1.34×10⁻² |
| `b8m3_sigma.py check` (M = 3, M = 1) | 0 | mismatch 7.4×10⁻⁶⁷; sign +1 on V, S, Dl, be, c |
| `b8m3_sigma.py check --mutate=conjF`, `boxim` | 1 | mismatch 2.4×10⁶; box not closed |
| `n0_inner.py --M=3 --ustar=0.003,0.0034 / 0.00347 / 0.00349 / 0.005,0.0055 --z0=2e-3` | 0 | r = 0.1895, 0.2175 / 0.2225 / 0.2239 / 0.3336, 0.3712 |
| `n0_inner.py --M=1 --ustar=0.0092 --withV` | 0 | r = 0.0606 (B_chain 17.1 certified ε_flow 0.0857, numerical 0.0600 at 0.0091) |
| `n0_levers.py levers --M=3 --terms --rscale=r|inv --f1=1|501.8 --b8floor=64.97 --margin_cal …` | 0 | control PASS (degree 89.632 = reproduction); rows 0.0125, 0.0275 give 66.13, 62.92, 42.69 of 11.7 |
| `lemma6_sector_M.py --M=3 --rp=R --k=K --box=1e-6` | 0 / 2 | k = 12: 0.9546 (0.108), 0.9684 (0.1087), 0.9982 (0.110), 1.0984 (0.115, exit 2); k = 20: 0.8252 (0.10), 0.9355 (0.105), 1.0093 (0.108) |
| `lemma6_sector_M.py --M=1 --rp=R --k=12` (control) | 0 / 2 | 0.9518 (0.14, `b5_bounds.py` 0.9519), 0.9924 (0.142), 1.0121 (0.143, `b5_bounds.py` 1.0121) |
| `wrap_prose.py --since b4990d5a`, `proof_status_lint.py`, `check_links.py`, `make_doc_index.py check`, `check_la_sites.py` | 0 each | |
| `check_csv_makers.py` | 1 | `FAIL solver/inner_pert/data/first_order_mp_second.csv`: identical at b4990d5a (I added no CSV) |

## Not done

- No second implementation or review of Lemma J(3)'s Γ (only the series probe of the three endpoint quantities); region L of LC(3) has none (as 16.4).
- K = 4 and box `uniq` only. Lemma S(3) was run over the real box ±10⁻⁶ only, not over a complex box; its k was scanned at 12 and 20 only (r_p ≤ 0.110 may move a little).
- Route 1: not a certificate (as asked). H1 is run as a test (`--outer=arc`), not stated as a lemma; H2 (B5's ball on the real segment), H5 (interface) are unwritten at M = 1 and M = 3.
- `check_numbers.py --selftest` not run (sprite has no `hpkernel`; B3_scope.md is not pinned in it). The grid of Z_B stops at 5×10⁻⁶ (0.003495 closes, 0.0035 fails).
- ln n₀(3) is one lever (a) with the margin of §11 held, f = 1 and f₁ only; the exact-flow f (13.1: 12 to 51) at these u* was not run.

## Anything wrong in the notes (reported, not fixed)

- B3_scope.md 11.7, 13.1 (and 10.6): the best rows u* = 0.0125 to 0.04 are beyond lemma S(3) (0.0056) and beyond Lemma J (0.003495). Not a wrong number, a wrong premise for B(3).
- HJ_scope.md 3.6 (c) checks monotonicity with `hj_probe.py monotone` at M = 1; at M = 3 it is `b8m3_lc.py monotone` (done here, full mode).
- `b8m3_lc.py` records have no `rA`, `rW`: `b8m_lcj.py` cannot read them (use `b8m3_lcj.py`).
- No number in B3_scope.md 14.1 or 16.4 is wrong; B3_scope.md 14.1's closing ln n = 180 is LC(3)'s too (κ₁ = 0.6 closes at 180).
- `b8m_lcj.py --mutate=xF` uses u* = 10⁻³⁰, which is below x_F² only at ln n ≲ 75; at ln n = 100 it is not caught (my driver scales it with n₀).

## Proposed findings row (≤ 400 characters)

Lemma J(3) holds only for u* ≤ 0.003495 (*certified*, computer-assisted): Lemma LC(3) closes in full mode to Z_B = 0.003495 at ln n = 66, 100, 180 (Lipschitz 0.991), Lemma J(3) θ = 0.167. That raises ln n₀(3) from 66 to 168.0 (*numerical evidence*). Lemma S(3) caps the inner tube at u* ≤ 0.0056 (ln n₀ 115 there); Route 1's main inequality passes at M = 1 and 3 (*conjecture*).

## Proposed issue comment

Lemma J at M = 3 (branch `wip/i364-lemmaj3`, B3_scope.md §17): the premise fails as written. In full mode Lemma LC(3) closes, with its Lipschitz contraction, only to Z_B = 0.003495 (ln n = 66, 100 and 180 give the same constants; 0.0035 fails). Lemma J(3) then holds for every u* ≤ 0.003495 (θ = 0.167; M = 1 θ = 0.1759 comes back through the same code, the two B_chain 14 mutations and u* above Z_B fail). B(3)'s rows use 0.0125 to 0.035. With u* = 0.00349, ln n₀(3) = 168.0 (r) or 174.2 (f₁) against 66 to 72 uncapped.
Route 1 (the jump on the real segment by the inner flow, J on the arc part) has a main inequality that passes numerically at M = 1, u* = 0.0092 and M = 3, u* = 0.0125 (σ_min(I + R̃) 1.008, 0.889). Its hypotheses are what fail at M = 3: lemma S(3) over the real box closes only to r_p = 0.110, which ends the tube at u* ≤ 0.0056 (ln n₀ 115.2 there), so the rows 0.0125 to 0.04 of §11 and §13 are outside it anyway. B5(3)'s ball on the real segment and the x₁ interface are unwritten. The σ symmetry and double sector at M = 3 are proved given the closure.
