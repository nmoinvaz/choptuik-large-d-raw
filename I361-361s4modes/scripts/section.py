"""section.py: put the new text of the note's section on solutions 3, 4 and 5 in place (run once; the parts marked TBD are filled by hand)."""
p = "C:/Users/nathan/Source/choptuik-361s4modes/proof/A_all_modes_second.md"
raw = open(p, "rb").read().decode("utf-8"); crlf = "\r\n" in raw; s = raw.replace("\r\n", "\n")


def between(a, b, new):
    global s
    i = s.index(a); j = s.index(b)
    assert s.count(a) == 1 and s.count(b) == 1 and i < j, (a, b)
    s = s[:i] + new + s[j:]


between("| solution | eigenvalues with Re λ ≥ −0.1 | status |", "**The third solution in float64**", """| solution | eigenvalues with Re λ ≥ −0.1 | status |
|---|---|---|
| third | 7: 0, 1, 2, 2.167013 ± 1.149527 i, 2.757804 ± 2.280365 i | resolved in double-double |
| fourth | 9 found: 0, 1, 2, 2.139273 ± 1.126087 i, 2.720351 ± 2.227643 i, 3.290424 ± 3.345052 i | two blocks agree; no count left of Re λ = 1.2 |
| fifth | TBD | TBD |

**The solutions.** The third's was remade with `solver/inner_conv/conv_ladder.py` and its starts (branch
`wip/i361-conv-ladder`): ρ = 1/45, 130 powers, 121 harmonics, residual 7.8×10⁻¹³ and Δ = 1.3852986177 (SHA-256
`aff82ac6…`). The fourth's and the fifth's come from the states of `solver/inner_conv/ladder_newton.cpp` (branch
`wip/i1326-rule`, not reviewed), which solves the problem in v = u/(u + a). `center_ladder.py` rewrites a state in u by
exact sums and corrects it with the residual in 192-bit fixed point and a float64 inverse.

- **Fourth:** from 49 harmonics, to a residual of 1.4×10⁻²² with 121. ω = 4.838377137178398, the state's to all 16
  digits.
- **Fifth:** from 49 harmonics the correction stalled at 10⁻¹¹ to 10⁻¹⁰, with ω drifting by 2×10⁻⁵. The state with 81
  harmonics serves as the center with only the harmonics above 81 filled in: the residual is 8×10⁻¹⁹ up to harmonic 49,
  2.5×10⁻¹² on 51 to 81 and 4.6×10⁻¹⁷ above. ω = 5.115715842550937.

""")

between("**The fourth solution's center.**", "**Controls.** For `--prec=dd`", """**Large blocks.** `--lu=block` factors the block by its structure in the power (`mode_hlu.py`): it is zero above the
first block superdiagonal, so partial pivoting picks the dense factorization's pivots at about J²/M of the cost. On the
third solution at (60, 31) its seven refined eigenvalues are within 2×10⁻¹⁹ of the dense run's and the winding is
7.0000.

**The fourth needs more powers, not more harmonics.** Errors of the refined 0, 1, 2, by block:

| (J, M) | 0 | 1 | 2 |
|---|---|---|---|
| (60, 31) | not reached (6.1) | 0.34 | 0.063 |
| (60, 45) | 0.88 | 1.0 | 0.19 |
| (76, 31) | 9.8×10⁻⁴ | 2.1×10⁻⁴ | 1.3×10⁻⁵ |
| (96, 31) | 9.6×10⁻¹¹ | 3.5×10⁻¹¹ | 7.1×10⁻¹³ |
| (100, 35) | 4.9×10⁻¹³ | 1.6×10⁻¹³ | 3.0×10⁻¹⁴ |

The 16 eigenvalues that (60, 31) showed right of the line are therefore not the operator's.

**No float64 winding on the blocks that hold 0, 1, 2.** From about J = 76 the float64 determinant is rounding left of
Re λ ≈ 1. The radial scaling is a similarity, so two scalings must give one determinant. At (96, 31) their logarithms
differ by 6×10⁻³ at 2 + 5i and by 0.4 to 6 between 0.57 and −0.1 (`noise.py` in the raw-data folder). At (60, 31) they
differ by 2×10⁻² at most there, but that block does not hold the modes. Neither eliminating k first nor a diagonal
balancing helps.

**So the fourth's count is not certain.** What was done:

- The eigenvalues in the table above were refined in double-double at (96, 31) and (100, 35), to residuals of 10⁻²²
  or less, and the three pairs of the two blocks differ by less than 10⁻¹².
- At (96, 31) a walk along Re λ = 1.2 gives 7.0176: 2 and the three pairs, so nothing else of that block lies right of
  1.2. The two radial scalings differ by 0.19 at the worst points, and the distance from an integer is above the 0.01
  that the whole-line walks met.
- Between −0.1 and 1.2 no walk is possible. Inverse iteration at 0.55 + 0.8i on (100, 35) reaches the mode 1, so no
  eigenvalue of that block is closer to the shift than 0.92. At 0.55 + 2.4i and 0.55 + 4i it did not converge. The
  (60, 31) value 0.499 + 1.608i is not reached on (100, 35).

Numerical evidence for at least 9, with the three pairs next to the third's two. An eigenvalue with −0.1 ≤ Re λ < 1.2
could still be missed.

**The fifth.** TBD

""")

open(p, "wb").write((s.replace("\n", "\r\n") if crlf else s).encode("utf-8"))
print("done")
