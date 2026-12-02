"""Add the six families of route 3's hC to proof/FORMAL.md and lean/README.md (#1135). Run from the worktree root:
python3 lean/scratch1135/route3d/edit_docs_d.py ZO_ERRORS; the numbers of check_d.py come from its log."""
import re
import sys

ZO = int(sys.argv[1])
LOG = open("lean/scratch1135/route3d/check_d.log", encoding="utf-8").read()
m1 = re.search(r"part 1: PASS  504 points; .*?bound 1e-30: (.*)", LOG).group(1)
gaps = {f: v.split() for f, v in (x.split(" ", 1) for x in m1.split("; "))}


def mx(i):
    v = max(float(g[i]) for g in gaps.values())
    a, b = ("%.2e" % v).split("e")
    return "%s×10⁻%s" % (a, str(int(b[1:])).translate(str.maketrans("0123456789", "⁰¹²³⁴⁵⁶⁷⁸⁹")))


def edit(path, reps):
    s = open(path, encoding="utf-8").read()
    for a, b in reps:
        assert s.count(a) == 1, (path, a[:80])
        s = s.replace(a, b)
    open(path, "w", encoding="utf-8").write(s)


ROW21_OLD = ("the sups S_λ other than the family ν of μ = ν and the head's enclosures stay outside (row 20 proves P and "
             "B3's inequality, `Route3Interior.lean` B3's term list and B5's grouping for `rint`, `Route3Split.lean` "
             "that the model's r_j is `rint`, `Route3W.lean` B6's weight W, `Route3Sup.lean` the sup of the family ν "
             "of μ = ν)")
ROW21_NEW = ("the head's enclosures stay outside (row 20 proves P and B3's inequality, `Route3Interior.lean` B3's term "
             "list and B5's grouping for `rint`, `Route3Split.lean` that the model's r_j is `rint`, `Route3W.lean` B6's "
             "weight W, `Route3Sup.lean`, `Route3SupMinus.lean`, `Route3SupZero.lean` and `Route3SupPlus.lean` §10.2's "
             "sups S_λ)")
NOT_OLD = """Not proved here: §10.2's certified sups S_λ of the coefficients (hypothesis `hC`); the first of them, the family ν
of μ = ν, is proved in `Route3Sup.lean` (below). W at j₀ (`hW`) is proved in `Route3W.lean` (below). An
independent check"""
NOT_NEW = """Taken here as hypotheses: §10.2's certified sups S_λ of the coefficients (`hC`), proved in `Route3Sup.lean` and
`Route3SupMinus.lean`, `Route3SupZero.lean`, `Route3SupPlus.lean` (below), and W at j₀ (`hW`), proved in
`Route3W.lean` (below). An independent check"""
W_OLD = """  `Route3Split.lean` with `hW` discharged; `hC` stays a hypothesis."""
W_NEW = """  `Route3Split.lean` with `hW` discharged; `hC` is discharged by `Route3SupMinus.lean`, `Route3SupZero.lean` and
  `Route3SupPlus.lean` (below)."""
ANCHOR = """
Rows 2–5 are proved in `lean/DSS/Proposition2.lean`"""
SIX = """
The other six components of row 21's `hC`, §10.2's sups for the families of the table below, are proved in
`lean/DSS/Route3SupMinus.lean`, `Route3SupZero.lean` and `Route3SupPlus.lean`, with shared lemmas in
`Route3SupG.lean` and the controls in `Route3SupCtl.lean` (Mathlib v4.34.1, #1135), at the physical ω and for every
natural ν ≥ 3 and j ≥ 2ν. With component 0 and `Route3W.lean` they discharge both hypotheses of `Route3Split.lean`'s
tail bounds.

| μ | label λ | d | S | grid | sup of j²‖C‖/(\\|p\\|ν^d), check_d.py |
|---|---|---|---|---|---|
| ν − 2 | ν − 2 | 1 | 0.56383 | 29 × 29 | 0.4777670 at s = u = 0 |
| ν − 2 | +1 | 2 | 0.92291 | 13 × 13 | 0.9130452 at s = u = 0 |
| ν | −1 | 2 | 1.0454 | 33 × 33 | 1.0108132 at ν = 3, j → ∞ |
| ν | +1 | 2 | 0.95300 | 21 × 21 | 0.9188072 at ν = 3, j → ∞ |
| ν + 2 | ν + 2 | 1 | 1.1776 | 17 × 17 | 1.0472282 at ν = 3, j → ∞ |
| ν + 2 | −1 | 2 | 2.6324 | 61 × 61 | 2.5757156 at ν = 3, j → ∞ |

- `near_mul`, `far_mul`, `single_mul` (`Route3SupG.lean`): for any labels and amplitudes and j > 2, a near-end,
  far-end or de-mixing term times Pr = (j + α_ν)(j + β_ν)(j + α_λ − 1)(j + β_λ − 1)(j + β_λ − 2) is a polynomial in j
  (the de-mixing term for λ ≠ ν and ω ≠ 0). `sq_norm_Pr`, `PF_pos`: ‖Pr‖² = PF/1024 with PF the product of
  (2j + k)² + (Xω)² over (k, X) = (1, ν), (2, ν), (−1, λ), (0, λ), (−2, λ), and PF > 0. `norm_id`, `bound_of`: from
  K₀C·Pr = p(P_R + iP_I), the norm identity and a cover's bound give ‖C‖ ≤ S|p|ν^d/j². `cover_of_rows`: a cover
  holds when each of its rows does.
- For each family X (m2 and m0 in `Route3SupMinus.lean`, z1 and z0 in `Route3SupZero.lean`, p2 and p1 in
  `Route3SupPlus.lean`): `Cg_X`, `F2_X` write C as its near-end, far-end and de-mixing terms; `Cg_mul_X`:
  K₀C·Pr = p(P_R + iP_I) with K₀ = 128 for d = 1 and 64 for d = 2 and real polynomials P_R, P_I; `norm_C_sq_X`:
  ‖C‖²·c₀j⁴∏F = p²ν^{2d}(n_R² + n_I²) in s = 1/ν, u = ν/j, with c₀ = 16 for d = 1 and 4 for d = 2 (`PRX_scale`,
  `PIX_scale`, `prod_scale_X`, `evP_pos_X`); `famX_cover`: n_R² + n_I² ≤ c₀S²∏F on the table's boxes with
  ω ∈ [3.8221, 3.8222], one theorem per row by `decide +kernel` (174 rows); `C_X_le`: ‖C‖ ≤ S|p|ν^d/j².
- `hC_minus_all`, `hC_zero_all`, `hC_plus_all`: the hypotheses `hC` of `tail_split_minus_W`, `tail_split_zero_W` and
  `tail_split_plus_W`, as stated there. `tail_split_minus_WC`, `tail_split_zero_WC`, `tail_split_plus_WC`:
  |ΔR_j/K_ν| ≤ 28.4492, 56.8735 and 4766110 times |p|ν/j² for the model, for every natural ν ≥ 3 and
  j ≥ max(2ν, 10), with no hypothesis.

Controls proved false (`Route3SupCtl.lean`): each family's check on the grid with four fewer boxes per side, at its
rows 23, 0, 28, 14, 12 and 56 in the table's order (`control_cover_X`, `cover_false_of_row`), and the bound with S′ =
0.47, 0.9, 1.01, 0.91, 1.04 and 2.57 in place of S (`control_S_X`, from the evaluator's lower side, `Fam.bad_sound`)
at ν = 1000, j = 10⁶ for μ = ν − 2 and ν = 3, j = 10⁶ otherwise, where j²‖C‖/ν^d is 0.47609, 0.90939, 1.01081,
0.91881, 1.04722 and 2.57572. An independent check (raw `I1135-mac/route3d/check_d.py`, numerical evidence) compares
C at 504 points (each family, ν from 3 to 101, j from 2ν to 10⁷, p = 1 and −2) from `route3_bound.py`'s families
(`tail()`), from a transcription of the Lean definitions (at 80 digits, since its terms of order 1/j cancel) and as
p(P_R + iP_I)/(K₀Pr) (largest relative differences {T1} and {T2}), and the norm identity ({T3}). From `tail()`'s
rational functions alone it scans j²‖C‖/(|p|ν^d) as for component 0 (the table's last column). It mirrors the box
checks and the controls in exact fractions and checks that the 267 must-fail statements are false at their points;
its mutations `defs`, `ident`, `S`, `K` and `wit` each fail. It shares with the Lean proof the transcription of the
definitions and the polynomials P_R, P_I, n_R, n_I and F_c, which it parses from the Lean files; `tail()`,
`route3_bound.py` and the sup scan are not shared. `review/MustFail1135zk.lean` to `review/MustFail1135zo.lean`
restate the five files' 267 theorems other than the twelve controls with breaks under the true proof scripts (42, 52,
42, 54 and {ZO} errors), and every theorem, the controls included, uses only propext, Classical.choice and Quot.sound
(`review/Axioms1135zk.lean`, 279 theorems).
""".replace("{T1}", mx(0)).replace("{T2}", mx(1)).replace("{T3}", mx(2)).replace("{ZO}", str(ZO))

edit("proof/FORMAL.md", [(ROW21_OLD, ROW21_NEW), (NOT_OLD, NOT_NEW), (W_OLD, W_NEW), (ANCHOR, SIX + ANCHOR)])

RD_OLD = "| `DSS/L2Operator.lean` |"
RD_NEW = ("| `DSS/Route3SupG.lean`, `DSS/Route3SupMinus.lean`, `DSS/Route3SupZero.lean`, `DSS/Route3SupPlus.lean`, "
          "`DSS/Route3SupCtl.lean` | P6 route 3's other six sups (notes/P6_route3.md §10.2): each near-end, far-end "
          "and de-mixing term times Pr is a polynomial; per family K₀C·Pr = p(P_R + iP_I) and ‖C‖²·c₀j⁴∏F = "
          "p²ν^{2d}(n_R² + n_I²) in s = 1/ν, u = ν/j; covers of 13 × 13 to 61 × 61 rational boxes, one theorem per "
          "row by `decide +kernel`; ‖C_λ‖ ≤ S_λ\\|p\\|ν^d/j² for every ν ≥ 3 and j ≥ 2ν, all of `hC`, so "
          "`tail_split_minus_WC`, `tail_split_zero_WC` and `tail_split_plus_WC` bound \\|ΔR_j/K_ν\\| with no "
          "hypothesis; controls on coarser grids and with smaller S | 21 | same |\n| `DSS/L2Operator.lean` |")
CMD_OLD = """    cd lean && lake env lean review/MustFail1135zj.lean   # #1135 row 21, hC's family ν of μ = ν: must fail (35 errors)
"""
CMD_NEW = CMD_OLD + """    cd lean && lake env lean review/Axioms1135zk.lean     # #1135 row 21, hC's other six families: propext, Classical.choice, Quot.sound
    cd lean && lake env lean review/MustFail1135zk.lean   # #1135 row 21, hC: shared lemmas, controls' lemmas, μ = ν − 2: must fail (42 errors)
    cd lean && lake env lean review/MustFail1135zl.lean   # #1135 row 21, hC: μ = ν and μ = ν + 2: must fail (52 errors)
    cd lean && lake env lean review/MustFail1135zm.lean   # #1135 row 21, hC: μ = ν − 2's cover rows: must fail (42 errors)
    cd lean && lake env lean review/MustFail1135zn.lean   # #1135 row 21, hC: μ = ν's cover rows: must fail (54 errors)
    cd lean && lake env lean review/MustFail1135zo.lean   # #1135 row 21, hC: μ = ν + 2's cover rows: must fail ({ZO} errors)
""".replace("{ZO}", str(ZO))
edit("lean/README.md", [(RD_OLD, RD_NEW), (CMD_OLD, CMD_NEW)])
print("FORMAL.md and README.md edited; transcription, P_R + iP_I and norm gaps:", mx(0), mx(1), mx(2))
