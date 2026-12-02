"""Add Route3Sup (component 0 of route 3's hC) to proof/FORMAL.md and lean/README.md. Run from the worktree root:
python3 lean/scratch1135/route3c/edit_docs.py N_ERRORS"""
import sys

nerr = int(sys.argv[1])


def edit(path, reps):
    s = open(path, encoding="utf-8").read()
    for old, new in reps:
        assert s.count(old) == 1, (path, old[:80], s.count(old))
        s = s.replace(old, new)
    long = [l for l in s.split("\n") if len(l) > 120 and l.startswith(("Component 0", "- `Cg_ab`", "  ", "Controls"))]
    open(path, "w", encoding="utf-8").write(s)
    return long


F = [
    ("the sups S_λ and the head's enclosures stay outside (row 20 proves P and B3's inequality, "
     "`Route3Interior.lean` B3's term list and B5's grouping for `rint`, `Route3Split.lean` that the model's r_j is "
     "`rint`, `Route3W.lean` B6's weight W)",
     "the sups S_λ other than the family ν of μ = ν and the head's enclosures stay outside (row 20 proves P and B3's "
     "inequality, `Route3Interior.lean` B3's term list and B5's grouping for `rint`, `Route3Split.lean` that the "
     "model's r_j is `rint`, `Route3W.lean` B6's weight W, `Route3Sup.lean` the sup of the family ν of μ = ν)"),
    ("Not proved here: §10.2's certified sups S_λ of the coefficients (hypothesis `hC`). W at j₀ (`hW`) is proved in\n"
     "`Route3W.lean` (below).",
     "Not proved here: §10.2's certified sups S_λ of the coefficients (hypothesis `hC`); the first of them, the family ν\n"
     "of μ = ν, is proved in `Route3Sup.lean` (below). W at j₀ (`hW`) is proved in `Route3W.lean` (below)."),
    ("controls with breaks under the true proof scripts (27 errors), and every theorem uses only propext, "
     "Classical.choice\nand Quot.sound (`review/Axioms1135zi.lean`).\n",
     "controls with breaks under the true proof scripts (27 errors), and every theorem uses only propext, "
     "Classical.choice\nand Quot.sound (`review/Axioms1135zi.lean`).\n\n"
     "Component 0 of row 21's `hC`, §10.2's sup for the family ν of μ = ν (S = 1.1028 with d = 1), is proved in\n"
     "`lean/DSS/Route3Sup.lean` with Mathlib v4.34.1 (#1135), at the physical ω = 2π/1.64389375 and for every natural\n"
     "ν ≥ 3 and j ≥ 2ν.\n\n"
     "- `Cg_ab`, `Pab_red`, `Cg_mul`: with α = (1 + iνω)/2 and β = (2 + iνω)/2, C·Q = p(P_R + iP_I) for\n"
     "  Q = 64ν²(j + α)(j + β)(j + α − 1)(j + β − 1)(j + β − 2) and real polynomials P_R, P_I of degree 3 in j, from the\n"
     "  near-end and far-end terms of `Route3Cancel` with i² = −1.\n"
     "- `norm_C_sq`: in s = 1/ν and u = ν/j, ‖C‖²·4j⁴∏_c F_c = p²ν²(n_R² + n_I²), with F_c = (2 + csu)² + u²ω² for\n"
     "  c = 0, ±1, ±2 (`PR_scale`, `PI_scale`, `prod_scale`, `sq_norm_Qc`); ∏F > 0 for j > 2 (`evP_pos`).\n"
     "- `Fam.cover_sound`: a box evaluator in exact rationals (on a box with nonnegative ends each monomial lies between\n"
     "  its values at the two corners) is sound for s ∈ [0, 1/3], u ∈ [0, 1/2] and ω in the box's range.\n"
     "  `famNu_cover` checks n_R² + n_I² ≤ 4·1.1028²·∏F on 25 × 25 boxes with ω ∈ [3.8221, 3.8222] (`ω_ge`, `ω_le`)\n"
     "  by `decide +kernel`.\n"
     "- `C_zero_nu_le`, `hC_zero`: ‖C_ν‖ ≤ 1.1028|p|ν/j², the index 0 of `tail_split_zero_W`'s `hC`.\n\n"
     "Controls proved false: the same check on 13 × 13 boxes (`control_cover12`), and the bound with 1 in place of\n"
     "1.1028 at ν = 3, j = 10⁴, p = 1 (`control_S_one`, from the evaluator's lower side, `Fam.bad_sound`). An independent\n"
     "check (raw `I1135-mac/route3c/check_c.py`, numerical evidence) compares C at 84 points (ν from 3 to 101, j from 2ν\n"
     "to 10⁷, p = 1 and −2) from `route3_bound.py`'s family ν (`tail()`), from a transcription of the Lean definitions\n"
     "and as p(P_R + iP_I)/Q (largest relative differences 2.47×10⁻³⁵ and 6.84×10⁻⁴¹), and the norm identity\n"
     "(9.29×10⁻⁴¹). It scans j²‖C_ν‖/(|p|ν) over every j for ν = 3..400 and on a 401 × 601 grid of the region: the\n"
     "largest is 1.0067538, at ν = 3 as j → ∞ (s = 1/3, u = 0). It mirrors the box checks in exact fractions and checks\n"
     "that the 31 must-fail statements are false at their points; its mutations `defs`, `ident`, `S`, `K105` and `wit`\n"
     "each fail. It shares with the Lean proof the transcription of the definitions and the polynomials P_R, P_I, n_R,\n"
     "n_I and F_c, which it parses from the Lean file, not `tail()` or `route3_bound.py`.\n"
     "`review/MustFail1135zj.lean` restates the file's 31 theorems other than the two controls with breaks under the\n"
     "true proof scripts (%d errors), and every theorem uses only propext, Classical.choice and Quot.sound\n"
     "(`review/Axioms1135zj.lean`).\n" % nerr),
]
R = [
    ("which discharges `Route3Split.lean`'s `hW` | 21 | same |\n",
     "which discharges `Route3Split.lean`'s `hW` | 21 | same |\n"
     "| `DSS/Route3Sup.lean` | P6 route 3's sup for the family ν of μ = ν (notes/P6_route3.md §10.2): C·Q = p(P_R + iP_I) "
     "with Q = 64ν²(j + α)(j + β)(j + α − 1)(j + β − 1)(j + β − 2); ‖C‖²·4j⁴∏F = p²ν²(n_R² + n_I²) in s = 1/ν, "
     "u = ν/j; a rational box evaluator, sound on s ∈ [0, 1/3], u ∈ [0, 1/2]; the 25 × 25 cover by `decide +kernel`; "
     "‖C_ν‖ ≤ 1.1028\\|p\\|ν/j² for every ν ≥ 3 and j ≥ 2ν, component 0 of `hC` | 21 | same |\n"),
    ("    cd lean && lake env lean review/MustFail1135zi.lean   # #1135 row 21, B6's weight W: must fail (27 errors)\n",
     "    cd lean && lake env lean review/MustFail1135zi.lean   # #1135 row 21, B6's weight W: must fail (27 errors)\n"
     "    cd lean && lake env lean review/Axioms1135zj.lean     # #1135 row 21, hC's family ν of μ = ν: propext, "
     "Classical.choice, Quot.sound\n"
     "    cd lean && lake env lean review/MustFail1135zj.lean   # #1135 row 21, hC's family ν of μ = ν: must fail "
     "(%d errors)\n" % nerr),
]
print("FORMAL long:", edit("proof/FORMAL.md", F))
print("README long:", edit("lean/README.md", R))
