# REPORT: does B8's bootstrap close at M = 3? (#364, branch `wip/i364-b8gain`)

Started 2026-12-22 20:35 UTC (`start.txt`), finished 21:43 UTC (`date -u`). Everything is *numerical evidence*.

## Verdict

**It closes at M = 3.** With b8m_bounds.py's own bound algebra on atoms I generalized to odd M (unreviewed; equal to
`b8m_atoms.atoms` at M = 1 to the last coefficient): arc mode closes from ln n = 15 (M = 1: 14, certified), full mode from
ln n = 180 (M = 1: 62, certified); M = 5: 16 and 330. The sampled estimate (exact norms at 3000 points, a lower estimate of
the bound, ratio per constant in `b8_gain_ratio.csv`) gives 13.9 and 158.9 at M = 3.

- **Kernel gain.** At the closing the gain is the same at every M: γ_F = 0.548, 0.562, 0.531 at M = 1, 3, 5 (bound mode, full).
  What changes is where it is reached: ρ_max = 0.0101 to 0.0108, 0.0035, 0.0019 to 0.0020. At equal ln n the sampled γ_F is
  0.148, 0.353, 1.71 at ln n = 200. K_F = exp(H_F²/(4N_Fs_α²)) carries it (H_F = 11.8, 30.5, 48.7).
- **At which ln n, in which mode, with which δ_ref.** Arc mode, bound: B8's closure costs 15. (H8)(ii) costs more: with δ_Φ = T_Φ +
  R_Φ, T_Φ = 181.4, the smallest ln n is 65.0 at δ_ref = 200, 52.7 at 400, 46.1 at 1000 (M = 1: 44.2, 39.3, 34.2; M = 5: 64.5,
  53.5, 47.0). That agrees to 0.1 with §12.5's h_S-scaling estimate (64.97, 46.05). Full mode (B5(1) as written, analytic out to
  R′_n): B8(3) needs ln n ≥ 180, and at B5(1)'s own 73.89 the ray margin s_* is already negative (it reaches 0 at ln n = 75.0).
- **What sets it.** Full mode, M = 3: the kernel gain on F (at ln n = 160 γ_F × the integrand is 3.6×10⁸ of P_S's 4.0×10⁸; `b8_gain_diag.csv`), then the transport
  η, which carries ‖Ω‖ = 3|ω|. γ_F × 0.5 moves the sampled closing 158.9 to 134.4, γ_F = 0 to 75.2, η × 0.5 to 111.2,
  η = 0 to 90.3, ‖Ω‖ = |ω| to 118.3; the forcing and γ_N0, γ_N1 move nothing. s_* is not binding (0.19 at the closing).
  The linear part L of P has spectral radius 0.9 to 0.95 at the closings.
- **A weight per harmonic does not repair it.** Submultiplicativity forces every weight ≥ 1 (linear program); Nelder–Mead on the five
  weights from 1 and five random feasible starts ends at 1; the family r^|μ| raises the closing (161.0, 166.1, 179.6 for
  r = 1.1, 1.25, 1.5; r ≥ 2 never closes). Ω is diagonal; a diagonal scaling cannot change its norm.

## The bootstrap inequality, every constant named

P(h) < h for h = (h_V, h_S, h_β, h_c) (B8_constants.md 6), w₁ = ρ^(K+1), w_S = θρ^(K+1), ρ = (1+|x|)²/n, θ = |x|/(1+|x|):

```
P_V = ‖Ω‖ (1/(2K+2) + φ_δ) h_S + 2|F|₁ d₀
P_c = (1/(2K+2) + φ_δ) sup_{N0,N1,F} (|R_c||β| + |c^K||R_β| + |ρ₄|)/w₁ + d₀
P_S = max_{r∈{N0,N1,F}} [ sup_r |G₁|/w_S + γ_r sup_{P(r)} (|x G₁′| + |x||W₂|)/w_S ]
P_β = max_r [ sup_r |ĝ|/((n−1) w_S) + (1/(n₀−1) + φ_δ) sup_{Q(r)} |x ĝ′|/((n−1) w_S) ]
```

- **From the kernel** (Lemma K, proved): s_* = sin κ − sup_{R∪F} ‖η‖/((n−1)(1−‖Γ‖)); H_F = sup_F ‖η‖/((1−‖Γ‖)|x²−1|);
  N_F = (1−1/n₀)/(ρ_max q_F), q_F = 1 + 2 sin κ/x_F² + x_F⁻⁴; K_F = exp(H_F²/(4N_F s_α²)), s_α = sin α/α;
  γ_F = K_F √q_F ρ_max n/(n−1)/s_* + K_F √(π/(N_F s_α²)); γ_N0, γ_N1 from 500 cells per radial segment (N_r = (n−1)r²/Q_r,
  Q_r = 1 + 2r² sin κ + r⁴, H_r = sup ‖η‖/((1−‖Γ‖)|s²−1|), cell value K_r √Q_r/((n−1)s_*) + min(α e^{H_r α}, e^{H_r²/(4N_rs_α²)}√(π/(N_rs_α²)))).
- **From the data** (the atoms of the formal series, K = 4): the norms |·|₁ of V, S, β, c−1, [cβ], Γ = (C²−I)/(x²−1),
  η̃ = Neta/det C (η = x²η̃, det C and Neta the (M+1)×(M+1) determinant and its polynomial of `atoms_M`), τ_D, τ_v, τ_b, ρ₄ and
  their x∂ₓ and x(x∂ₓ)′, in the descriptors of Lemma W (bound mode) or at the point (sampled); ‖Ω‖ = M|ω|; |2F|₁; the formal
  coefficients that fix h_V…h_c through G₁, W₂, ĝ (R_c, R_β = R̂_β + qR_S, q, A^K, D^K, B^K); d₀ (the gauge offset of Lemma LC);
  for (H8)(ii) T_Φ = max_μ |φ₁,μ|, δ_C = max|[F²]|, δ_ϑ = 2δ_C (`n0_held.py lead`).
- **Choices:** K = 4, κ = 0.3, κ₁ = 0.6, δ = 0.05 (φ_δ = arcsin(δ/2)), x_F = 20, r₁ = 0.05, γ = 0.3, mode (R_out = R′_n = (κ₁n/(cos κ ln n))^½
  or n^γ), δ_ref, d₀, the norm (l¹; weighted in `ablate` and `weights`), the parameter box (2×10⁻⁶ at M = 1; the centre at M = 3, 5).

## The branch's commits (`wip/i364-b8gain`, patches in `~/out364j/patches/`)

- `3658ef1e` notes: B3_scope.md 14, B8's bootstrap closes at M = 3 (#364)
- `5e5583e2` b8_gain.py: add the CSVs of the scans, ablations, weights and checks
- `aa0bd526` b8_gain.py: measure B8's bootstrap and kernel gain at M = 1, 3, 5

## Commands run, with exit codes and decisive lines

From `solver/proof/` unless noted; `~/out364j/exit_codes.txt` and `ec_*.log` hold the first block.

| command | exit | decisive line |
|---|---|---|
| `b8_gain.py check --csv=data/b8_gain_checks.csv --ratio_csv=data/b8_gain_ratio.csv` | 0 | `ALL CHECKS PASS` (11 checks, 27 s) |
| `b8_gain.py check --mutate=det_sign` | 1 | det and adjugate against numpy 9.2 (bar 1e-9); atoms_M(1) differs from b8m_atoms 4.0 |
| `b8_gain.py check --mutate=drop_harmonic` | 1 | atoms_M(1) differs from b8m_atoms 4.7e+02; bound mode kernel differs 2.9e-01 |
| `b8_gain.py check --mutate=series` | 1 | structural zeros of Lemma F at M = 3, 5 fail |
| `b8_gain.py check --mutate=kernel_sign` | 1 | `ray decay margin s_* not positive` in the ratio, planted-kernel, grid and (H8) checks |
| `b8_gain.py check --mutate=grid` | 1 | grid doubled changes the constants by 0.73 (bar 5e-3) |
| `b8_gain.py check --mutate=dref_low` | 1 | (H8)(ii) at delta_ref = 68.9: T + R = 122.5 |
| `b8_gain.py check --mutate=centre_typo` | 1 | CENTRES differ from b5_numeric's |
| `b8_gain.py check --mutate=lp_nocons` | 1 | the weights' minimum is not 0 |
| `b8_gain.py atoms --M=1` | 0 | `descriptors against b8m_atoms.atoms: equal (worst relative difference 0.00e+00)` |
| `n0_held.py lead --M=1, 3, 5 --out=...` | not recorded | delta_Phi = 76.56, 181.4, 174.9 (M = 1 prints the b5_data.log PASS lines) |
| `b8_gain.py bound ... --M=1 --rA=2e-6 --rW=2e-6` (73.89, 70, 66, 62, 58; background) | not recorded | kernel equal to `b8m_scan_K4_box.log` to 0, hyp to 3e-14; closes 73.89 to 62, fails 58 |
| `b8_gain.py bound ...` M = 1 arc, M = 3 and M = 5 arc and full (background, `raw/bound_*.log`) | not recorded | M = 3 arc closes 15, fails 14.5; full closes 180, fails 178; M = 5 arc 16 / 15.5, full 330 / 310 |
| `run_f1.sh` .. `run_f4.sh`, `run_f6.sh` (sampled scans, kernel, ablations, h8thr, diag, weights, sstar; background) | not recorded | every row is in `data/b8_gain_*.csv`; `threshold` lines in `raw/run_f1.log` |
| `wrap_prose.py --since origin/main` | 0 | `0 of 155 files gained prose lines over 120 since origin/main` |
| `proof_status_lint.py` | 0 | `0 lines listed, 52 results in the reference` |
| `check_links.py` | 0 | `1662 links checked, 0 broken` |
| `make_doc_index.py check` (after `write`: SOFTWARE.md's file count 159 to 160) | 0 | `check: pass` |
| `check_la_sites.py` (solver/proof; one EXEMPT line added for `b8_gain.py`, as for `n0_held.py`) | 0 | `1740 sites, 1740 exempt, 0 left, 0 stale` |
| `check_la_sites.py --selftest` | 0 | `SELFTEST PASS` |

Not run: `check_numbers.py --selftest` (the sprite has no hpkernel); the quoted numbers of section 14 are all in the CSVs above.


## Not done

- No certificate: the M = 3 atoms are not in a parameter box (the bound mode runs at the centre of A(3), as `n0_held.py` does), not
  reviewed, and not rerun with a second implementation. The sampled closing is not a bound.
- (H8)(ii) at M = 3 is not run in bound mode (`b8m_h8.py` has no M-general atoms here, and its Taylor model of T needs
  the M = 3 inner series): R_Φ is the sampled remainder times the M = 1 ratio 2.26 (an assumption that the slack of the bound
  is the same at M = 3: *conjecture*). At M = 1 it reproduces the certified 44.1 (44.2).
- Lemma LC(3) (the gauge offset d₀), Lemma J, B5(2) at M = 3, and a bound-mode scan finer than 1 in ln n at M = 5.
- The closing was found by scans (monotone in every scan, 0.5 to 5 in ln n) and bisection (0.1 to 0.25), not proved monotone.
- The weights were searched in the submultiplicative family only; a norm that is not a weighted l¹ was not tried.

## Anything wrong in the notes

1. The task text says the determinant becomes 6 × 6 at M = 3. It is 4 × 4 (M + 1 odd harmonics); 6 × 6 is M = 5.
2. B8_constants.md 10: "running them for M = 3, 5 needs the M-dependent atoms ... and the kernel cells". The kernel cells (`b8m_bounds.kernel_consts`)
   read the descriptors and need nothing; only the atoms, ‖Ω‖ = M|ω| (`absw`) and |2F|₁ (`absf`) depend on M. B3_scope.md 12.8 item 1
   puts the port at "weeks"; the port was one 200-line function plus a driver. The review of the atoms and a parameter box at M = 3
   are the open work, not the port.
3. `b8m_bounds.py`, `improve`: the d₀ term `4 * geo.C["absf"] * d0` is 2|F|₁d₀ only when absf = max|F| and M = 1. For M ≥ 3 it is
   not (4 max|F| = 5.45 against 2|F|₁ = 5.74 at M = 3, 5 % low). `atoms_M` sets absf = |F|₁/2, which gives the same number at M = 1.
4. P7_scope.md 4.4.4(d) says s_* falls linearly and "no γ_F can take B8 past ρ = 0.0212". At M = 1 the sampled zero of s_* is ρ_max = 0.0203;
   at M = 3 it is 0.0084 and at M = 5 0.0055 (`b8_gain_sstar.csv`), so the radius limit shrinks about as 1/M and 0.0212 is M = 1's.
5. B3_scope.md 12.5 and 12.7 (B8's floor 64.97 at M = 3): confirmed, not wrong: 65.02 here from the sampled remainder times the M = 1
   ratio 2.26, a route that shares only T_Phi with it. 12.1 says "B8's floor ... at δ_ref free ... 46.1": 46.08 here.
6. Not mine, reported before: `n0_levers.py levers` prints a stale "arc mode ... ln n >= 11.63 (desk)".

## Proposed findings row

B8's bootstrap closes at M = 3 in double precision (atoms for odd M unreviewed): from ln n 15 in arc mode (M = 1: 14) and 180 in full mode (M = 1: 62), at kernel gain γ_F ≈ 0.55 reached at ρ_max 0.0035 (M = 1: 0.0105). The F-region gain and the transport η set it; per-harmonic weights do not help; (H8)(ii) at δ_ref 200 binds at ln n 65.0. *numerical evidence*

(361 characters.)

## Proposed issue comment

B8's bootstrap closes at M = 3 (`solver/proof/b8_gain.py`, B3_scope.md 14, branch `wip/i364-b8gain`; *numerical evidence*; the M = 3 atoms are unreviewed).

- arc mode (B8 out to |x| = n^0.3): closes from ln n = 15 (M = 1: 14, certified; M = 5: 16). Full mode (out to R'_n): from ln n = 180 (M = 1: 62; M = 5: 330). At B5(1)'s own 73.89 the ray margin s_* is already negative at M = 3 (zero at ln n = 75.0).
- The kernel gain at the closing is the same at every M (γ_F = 0.55, 0.56, 0.53); the radius that reaches it is 3 and 5.5 times smaller (ρ_max 0.0105, 0.0035, 0.0019). The F-region gain γ_F times the integrand sets it, then the transport η (‖Ω‖ = M|ω|). Weights per harmonic cannot repair it (submultiplicativity forces w ≥ 1; best weights = 1).
- (H8)(ii) binds before B8's closure in arc mode: ln n = 65.0 at δ_ref = 200, 52.7 at 400, 46.1 at 1000, equal to §12.5's h_S-scaling estimate to 0.1.
- So §12.8 item 1 costs 65.0 in arc mode (the closure costs 15), and 180 in full mode. The port of the atoms to M = 3 was a 200-line function, not weeks; what is left is the review and a parameter box at M = 3.
- Checks: the M = 1 atoms equal b8m_atoms.atoms to the last coefficient, bound mode reproduces `b8m_scan_K4_box.log`'s kernel exactly, the sampled constants are 0.32 to 1.0 of the certified ones, eight mutation controls exit 1.
- Wrong in the notes: the determinant is 4 × 4 at M = 3 (6 × 6 at M = 5); `b8m_bounds.py`'s d₀ term is 2|F|₁d₀ only at M = 1.
- Not done: bound-mode (H8)(ii) at M = 3 (its remainder is the sampled one times the M = 1 ratio 2.26, a conjecture), Lemma LC(3), a parameter box at M = 3.
