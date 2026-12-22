## 14. Does B8's bootstrap close at M = 3? The kernel gain (#364)

Everything here is *numerical evidence*: float64 sampled suprema, and b8m_bounds.py's bound algebra run on atoms that I
generalized to odd M, unreviewed and checked at M = 1 (14.2). No certificate code was written. Script `solver/proof/b8_gain.py` (its
header writes the inequality with every constant named), numbers in `solver/proof/data/b8_gain_*.csv`, raw logs in
`I364-sprite/b8gain/`. The forecast (`forecast.md`, 20:41 UTC) came after the atoms and three M = 3 points (14.3).

### 14.1 Verdict

**It closes at M = 3, at the same kernel gain as M = 1 and a closing radius ρ_max three times smaller.** Smallest ln n from which
every scanned larger ln n closes (largest failing one in brackets). *Bound*: b8m_bounds.py's algebra on atoms_M. *Sampled*: the
same inequalities with exact norms at about 3000 points. K = 4, κ = 0.3, κ₁ = 0.6, δ = 0.05, d₀ = 0.

| closing ln n | M = 1 | M = 3 | M = 5 |
|---|---|---|---|
| arc mode, bound | 14 (13), certified | 15 (14.5) | 16 (15.5) |
| arc mode, sampled | 11.4 | 13.9 | 15.6 |
| full mode, bound | 62 (58), certified | 180 (178) | 330 (310) |
| full mode, sampled | 53.5 | 158.9 | 292.3 |
| ρ_max there (full, bound) | 0.0101 to 0.0108 | 0.0035 | 0.0019 to 0.0020 |
| s_*, γ_F, K_F there (full, bound) | 0.164, 0.548, 2.03 | 0.187, 0.562, 4.00 | 0.208, 0.531, 5.36 |

- **The gain at the closing is the same; the radius that reaches it shrinks.** At equal ln n (in full mode ρ_max does not depend
  on M) the sampled γ_F is 0.148, 0.353, 1.71 at ln n = 200 and 0.184, 0.644, 7.34 at 150; K_F carries it (H_F = 11.8, 30.5,
  48.7 at 200). s_* reaches 0 at ρ_max = 0.0203, 0.0084, 0.0055 (M = 3: ln n = 75.0, above B5(1)'s own 73.89).
- **Full mode: the kernel gain on F, then the transport η** (`b8_gain_ablate.csv`, `b8_gain_diag.csv`). At M = 3, ln n = 160, P_S is
  3.6×10⁸ on F from γ_F times the integrand and 4.2×10⁷ local. One term at a time, sampled closing 158.9: γ_F × 0.5 gives 134.4,
  γ_F = 0 75.2; η × 0.5 111.2, η = 0 90.3; ‖Ω‖ = |ω| instead of 3|ω| 118.3; forcing × 0.5 and γ_N0, γ_N1 = 0 no change. At M = 1
  (53.5): 45.8, 31.2; 44.7, 41.1. The linear part L of P has spectral
  radius 0.90, 0.95, 0.92 at the closings; L_SS (0.54, 0.51, 0.49) and L_Sβ (4.2, 3.9, 3.2) hardly move, the V–S loop
  L_VS L_SV grows 0.07, 0.21, 0.25 (L_VS = ‖Ω‖(1/(2K+2) + φ_δ) = 0.37, 1.46, 2.39). In arc mode the kernel is a small part:
  at M = 3 (13.9) all gains = 0 gives 12.0, η = 0 12.6.
- **A weight per harmonic does not repair it.** Submultiplicativity (w_{a+b} ≤ w_a w_b for each projected product, 24 constraints
  at M = 3) forces every w ≥ 1 (a linear program). Nelder–Mead on (w₀..w₄) from w = 1 and five random feasible starts ends at
  w = 1 (closing 158.87 both; arc 13.90 both). The family r^|μ| raises the closing: r = 1.1, 1.25, 1.5 give 161.0, 166.1, 179.6,
  r ≥ 2 never closes. Ω is diagonal, so a scaling cannot change its norm; Neta's off-diagonal column sum is 3.5 times smaller
  than its diagonal (7.3 against 25.5).
- **(H8)(ii) binds in arc mode, not B8's closure.** δ_Φ = T_Φ + R_Φ, T_Φ = 76.56, 181.4, 174.9 (`n0_held.py lead`), R_Φ the sampled
  remainder on |x| = n^0.3 times the M = 1 ratio certified/sampled, 2.26 (103.56, 38.10 against 45.9, 16.9). Smallest ln n with
  δ_Φ ≤ δ_ref (d₀ from the actual |c₅(0)|₁ to 6.1 times M = 1's Lemma LC bound moves nothing):

| δ_ref | M = 1 (certified 44.1) | M = 3 | M = 5 | M = 3, sampled R |
|---|---|---|---|---|
| 200 | 44.2 | 65.0 | 64.5 | 60.9 |
| 400 | 39.3 | 52.7 | 53.5 | 48.6 |
| 1000 | 34.2 | 46.1 | 47.0 | 42.1 |

  §12.5 held 64.97, 46.05 (M = 3) and 64.44, 46.97 (M = 5) from h_S scaling; this route agrees to 0.1.

**For B(3).** In arc mode (the fixed sector of §10 to §13) B8's closure costs 15 and (H8)(ii) at δ_ref = 200 costs 65.0. In full mode
(B5(1) as written, out to R′_n) B8(3) needs ln n ≥ 180, above every other term.

### 14.2 What was computed, and its checks

`atoms_M` is `b8m_atoms.atoms` for every odd M, with the determinant and adjugate of C^K by Laplace expansion: 4 × 4 at M = 3,
**not 6 × 6** (that is M = 5). `check` (3 min, exit 0); each control exits 1:

| check | result | control |
|---|---|---|
| det and adjugate at 2, 4, 6 dimensions against numpy; η from A's definition against Neta/det, M = 1, 3, 5 | 8×10⁻¹⁶ | `det_sign` |
| atoms_M(1) equals b8m_atoms.atoms; bound mode reproduces `b8m_scan_K4_box.log`'s kernel; Lemma F's zeros at M = 3, 5 | 0; 3×10⁻⁶⁵ | `drop_harmonic`, `series` |
| sampled against `b8m_scan_K4_box.log` at 73.89, 62 (γ_F, H_F, K_F, γ_N0, γ_N1, b) | ratios 0.32 to 1.0000 | `kernel_sign` |
| planted constant-coefficient scalar kernel: true gain ≤ formula ≤ 30 × true | 0.210 / 0.678, 0.220 / 1.113 | `kernel_sign` |
| grid doubled at M = 1 (62), 3 (200, 18 arc) | 2.8×10⁻⁵ | `grid` |
| (H8)(ii) at M = 1, arc, d₀ = 10⁷: R_Φ against 103.56, 38.10; T + R ≤ 200 | 0.44, 0.44 | `dref_low` |

At M = 1 sampled/certified (`b8_gain_ratio.csv`): γ_F, H_F, K_F 0.89; b_V, b_S 0.48; b_β 0.53; b_c 0.55. The sampled closing is below
the bound's by 4.5 to 8.5, 19 to 21, 18 to 38 in full mode (M = 1, 3, 5), by 1.6 to 2.6, 0.6 to 1.1, 0 to 0.4 in arc mode.

### 14.3 The forecast, scored

| quantity | forecast | measured | |
|---|---|---|---|
| closing ln n, M = 3, full / arc | 165 (155 to 199) / 18 (15 to 30) | 180, 158.9 / 15, 13.9 | in range; arc at the edge |
| ρ_max, γ_F, s_* at the full closing | 0.0040, 0.6, 0.15 | 0.0035, 0.56, 0.19 | in range |
| M = 5 closing, full / arc | 240 (190 to 400) / 25 (17 to 50) | 330 / 16 | full in, arc below |
| the binding term; a weight repairs | s_*; at most 5 % | γ_F times the F integrand, then η; none | wrong; right |

### 14.4 Found on the way (reported, not fixed)

1. B8_constants.md 10 says the kernel cells need a port; they read the descriptors, and only the atoms, ‖Ω‖ = M|ω| and |2F|₁
   depend on M. §12.8 item 1's "weeks" is the review. `b8m_bounds.py`'s d₀ term 4·absf·d₀ is 2|F|₁d₀ only at M = 1.

### 14.5 Reproduce

In `solver/proof/` (the header of `b8_gain.py` lists every command):
```
python3 b8_gain.py check     # exit 0, 3 min; --mutate=det_sign|drop_harmonic|series|kernel_sign|grid|dref_low|centre_typo: exit 1
python3 b8_gain.py sampled 120:200:2 --M=3 --outer=full --csv=data/b8_gain_scan.csv     # 1 s per ln n; `bound` takes 3 to 10 min
```

