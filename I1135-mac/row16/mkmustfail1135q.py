"""Write review/MustFail1135q.lean: each theorem of DSS/DarbouxSigma.lean (controls excepted) copied with
one change to its statement, under its own proof script. Run from lean/:
python3 scratch1135/r16/mkmustfail1135q.py N_ERRORS"""
import re
import sys
import textwrap

src = open("DSS/DarbouxSigma.lean", encoding="utf-8").read()
HEAVY = "set_option maxHeartbeats 800000 in\nset_option maxRecDepth 20000 in\n"


def block(name):
    m0 = re.compile(r"\n(theorem|lemma) %s " % re.escape(name)).search(src)
    i = m0.start() + 1
    m = re.compile(r"\n(?=\n|theorem |lemma |def |/--|/-!|set_option )").search(src, i + 1)
    return m0.group(1), src[i:m.start()]


def split(b):
    k = b.find(" :=")
    if k >= 0:
        return b[:k], b[k:]
    raise ValueError(b)


def mutate(name, old, new, doc):
    kind, blk = block(name)
    stmt, body = split(blk)
    assert stmt.count(old) == 1, (name, old, stmt.count(old))
    b = (stmt.replace(old, new) + body).replace("%s %s " % (kind, name), "theorem wrong_%s " % name, 1)
    pre = HEAVY if name in ("symF_x", "symG_x") else ""
    return "%s%s\n%s\n" % (pre, textwrap.fill("/-- %s -/" % doc, 120), b)


BASIC = [
    ("ne_neg_nat", "(h : 0 < z.re)", "(h : 0 ≤ z.re)", "0 ≤ Re z in place of 0 < Re z: false at z = 0, m = 0."),
    ("nat_add_ne", "(h : 0 < c.re)", "(h : 0 ≤ c.re)", "0 ≤ Re c in place of 0 < Re c: false at c = 0, l = 0."),
    ("A_ne", "(l : ℕ)", "(l : ℤ)", "l an integer: false at l = −1, where l + 1 = 0 and Lean's x/0 = 0."),
    ("T_zero", "T w lam 0 = 1", "T w lam 0 = 0", "T₀ = 0 in place of 1: false for every ω, λ."),
    ("T_succ", "T w lam l * A w lam l", "T w lam l * A w lam (l + 1)",
     "a_{l+1} in place of a_l: false at ω = 0, λ = 1, l = 0, where a_m = m + 1/2: 3/2 against 1/2."),
    ("T_ne", "T w lam l ≠ 0", "T w lam l ≠ 1", "≠ 1 in place of ≠ 0: false at l = 0, where T₀ = 1."),
    ("T_eq_poch", ".eval (al w lam)", ".eval (be w lam)",
     "(β)_j² in place of (α)_j(β)_j: false at ω = 0, λ = 1, j = 1, where α = 1/2, β = 1 and T₁ = 1/2."),
    ("K_ne", "K w ≠ 0", "K w ≠ K 0", "K_ω ≠ K₀ in place of K_ω ≠ 0: false at ω = 0."),
    ("base_mul_T", "= K w", "= 2 * K w", "2K in place of K: false at j = 0, where base₀T₀ = K ≠ 0."),
    ("darboux", "(hd0 : d 0 = 0)", "(hd0 : d 0 = 1)",
     "d₀ = 1 in place of d₀ = 0: false at t = a = d = 1, b = 0, j = 0, where the sum is empty."),
    ("d3_succ", "- bj w j", "+ bj w j", "+b_j in place of −b_j: false at j = 0, where b₀ = −3i/8."),
    ("d3_eq", "-T w 1 j *", "T w 1 j *", "T_j in place of −T_j: false at j = 1, where d̃³₁ = −b₀ = 3i/8."),
    ("base_eq", "K w / T w 1 j", "K w * T w 1 j", "K T_j in place of K/T_j: false at ω = 0, j = 1, where T₁ = 1/2."),
    ("R_div_K", "E2 w * dz (-1) * rho w j", "E2 w * dz 1 * rho w j",
     "d₀⁺ = −i in place of d₀⁻ = i: false at ω = 1, j = 0, where E₂ρ₀ = 1/(8i)."),
    ("dR", "+ 1 / 4 * dz 1 *", "+ 1 / 2 * dz 1 *",
     "h₂ = 1/2 in place of 1/4: false at ω = 0, j = 0, where 1/α + 1/β = 3."),
    ("rho_succ", "(A w (-1) j / A w 1 j)", "(A w 1 j / A w (-1) j)",
     "a_j/a⁻_j in place of a⁻_j/a_j: false at ω = 1, j = 0, where a⁻₀/a₀ = (−4 − 3i)/5 is not ±1."),
    ("A_sub", "(2 * J + 3 / 2)", "(2 * J + 1 / 2)",
     "2J + 1/2 in place of 2J + 3/2: false at ω = 1, J = 0, where a⁻₀ − a₀ = −3i/2."),
    ("rho_step", "(2 * j + 3 / 2)", "(2 * j + 1 / 2)",
     "2j + 1/2 in place of 2j + 3/2: false at ω = 1, j = 0, where ρ₀ = 1."),
    ("A_conj", "(starRingEnd ℂ) (A w 1 l)", "A w 1 l",
     "no conjugate: false at ω = 1, l = 0, where a₀ = (1 + 3i)/4 and a⁻₀ = (1 − 3i)/4."),
    ("T_conj", "(starRingEnd ℂ) (T w 1 j)", "T w 1 j", "no conjugate: false at ω = 1, j = 1, where T₁ = (1 + 3i)/4."),
    ("norm_rho", "‖rho w j‖ = 1", "‖rho w j‖ = 2", "|ρ_j| = 2 in place of 1: false at j = 0, where ρ₀ = 1."),
]
SPLIT = [
    ("Icc_one", "(hj : 2 ≤ j)", "(hj : 1 ≤ j)", "1 ≤ j in place of 2 ≤ j: false at j = 1, {1} against {1, 2}."),
    ("Icc_one_succ", "insert (j + 1)", "insert (j + 2)",
     "j + 2 in place of j + 1: false at j = 2, {1, 2, 3} against {1, 2, 4}."),
    ("range_ends", "Ioo 0 j", "Ioo 1 j", "Ioo 1 j in place of Ioo 0 j: false at j = 2, {0, 1, 2} against {0, 2}."),
    ("bj_split", "sel w j + rest w j", "sel w j - rest w j",
     "−r_j in place of +r_j: false at ω = 0, j = 2, where r₂ = −i/48."),
    ("T_add2", "A w lam (n + 1)", "A w lam (n + 2)",
     "a_{n+2} in place of a_{n+1}: false at ω = 0, λ = 1, n = 0, where a_m = m + 1/2."),
    ("T_add3", "A w lam (n + 2)", "A w lam (n + 3)",
     "a_{n+3} in place of a_{n+2}: false at ω = 0, λ = 1, n = 0, where a_m = m + 1/2."),
    ("g0_one", "/ 8", "/ 16", "1/16 in place of 1/8: false for every ω, where g^{[0]}_1 = 1/4."),
    ("g0_two", "/ 16", "/ 8", "1/8 in place of 1/16: false at ω = 0, where g^{[0]}_2 = 1/8."),
    ("g2_one", "/ 8", "/ 16", "1/16 in place of 1/8: false for every ω, where g^{[2]}_1 = −1/8."),
    ("g2_two", "/ 16", "/ 8", "1/8 in place of 1/16: false at ω = 0, where g^{[2]}_2 = −1/16."),
    ("sel_eq", "E2 w * dz (-1)", "E2 w * dz 1",
     "d₀⁺ in place of d₀⁻: false at ω = 1, j = 2, where E₂(ρ₃ − ρ₂) ≠ 0."),
    ("split", "- rest w j / T w 1 (j + 1)", "+ rest w j / T w 1 (j + 1)",
     "+r_j in place of −r_j: false at ω = 0, j = 2, where r₂ = −i/48."),
    ("cancel_exact", "atTop (𝓝 0)", "atTop (𝓝 1)", "limit 1 in place of 0: false at ω = 1 (limits are unique)."),
]
LIMITS = [
    ("DFx_ne", "(h1 : x < 1)", "(h1 : x ≤ 1)", "x ≤ 1 in place of x < 1: false at ω = 0, x = 1, where a factor is ω."),
    ("DGx_ne", "(h1 : x < 1)", "(h1 : x ≤ 1)", "x ≤ 1 in place of x < 1: false at ω = 0, x = 1, where a factor is ω."),
    ("I_pows", "I ^ 8 = 1 ∧ I ^ 9 = I ∧\n    I ^ 10", "I ^ 8 = I ∧\n    I ^ 9 = I ∧ I ^ 10",
     "i⁸ = i in place of 1: false (the line is broken one term earlier to fit 120 columns)."),
    ("symF_x", "= NFx w", "= 2 * NFx w", "2N in place of N: false at ω = 0, n = 0, where N(0, 1/2) = 27."),
    ("symG_x", "= NGx w", "= 2 * NGx w", "2N in place of N: false at ω = 1, n = 0, where Re N(1, 1/2) = −197/8."),
    ("x_lt", "< 1", "< 1 / 2", "1/2 in place of 1: false at n = 0."),
    ("x_tendsto", "atTop (𝓝 0)", "atTop (𝓝 1)", "limit 1 in place of 0: false (limits are unique)."),
    ("lim_symF", "/ 8))", "/ 4))", "1/4 in place of 1/8: false at ω = 0, where the limit is 7i/8 ≠ 0."),
    ("lim_symG", "/ 16))", "/ 8))", "1/8 in place of 1/16: false at ω = 1, where the limit is (−5 + 6i)/16 ≠ 0."),
]
BOUNDS = [
    ("t_succ", "t w l * r w l", "t w l * r w (l + 1)", "r_{l+1} in place of r_l: false at ω = 0, l = 0, 3/2 against 1/2."),
    ("t_pos", "0 < t w l", "1 < t w l", "1 < t_l in place of 0 < t_l: false at l = 0, where t₀ = 1."),
    ("r_sq", "(m + 1 / 2) ^ 2", "(m + 1) ^ 2", "(m + 1)² in place of (m + 1/2)²: false at ω = 0, m = 0, 1 against 1/4."),
    ("r_nonneg", "0 ≤ r w m", "0 ≤ r w m - 1", "r_m ≥ 1: false at ω = 0, m = 0, where r₀ = 1/2."),
    ("r_ge", "(m : ℝ) + 1 / 2 ≤", "(m : ℝ) + 1 ≤",
     "m + 1 in place of m + 1/2: false at ω = 0, m = 0, where r₀ = 1/2 (`control_r_ge_one`)."),
    ("r_le", "w ^ 2 / (4 * (m + 1))", "w ^ 2 / (8 * (m + 1))",
     "ω²/(8(m + 1)) in place of ω²/(4(m + 1)): false at ω = 4, m = 0, where r₀² = 85/4 > 3²."),
    ("r_mono", "(hw : w ^ 2 ≤ 20)", "(hw : w ^ 2 ≤ 40)",
     "ω² ≤ 40 in place of ω² ≤ 20: false at ω = 6, m = 1, where r₁² = 585/16 > r₂² = 61/2 (`control_mono_w`)."),
    ("r_mono'", "(ha : 1 ≤ a)", "(ha : 0 ≤ a)",
     "0 ≤ a in place of 1 ≤ a: false at ω = 4, a = 0, b = 1, where r₀² = 85/4 > r₁² = 25/2 (`control_mono_m0`)."),
    ("t_logconv", "(hl : 1 ≤ l)", "(hl : 0 ≤ l)",
     "0 ≤ l in place of 1 ≤ l: false at ω = 4, l = 0, n = 2, where t₁t₁ = r₀² > t₀t₂ = r₀r₁ (`control_logconv_l0`)."),
    ("t_prod_anti", "(hl : 1 ≤ l)", "(hl : 0 ≤ l)",
     "0 ≤ l in place of 1 ≤ l: false at ω = 4, l = 0, l' = 1, n = 2, where t₁t₁ = r₀² > t₀t₂ = r₀r₁."),
    ("t_prod_le_ends", "(hl : 1 ≤ l)", "(hl : 0 ≤ l)",
     "0 ≤ l in place of 1 ≤ l: false at ω = 0, l = 0, n = 2, where t₀t₂ = 3/4 > t₁t₁ = 1/4."),
    ("t_ratio", "+ 1 / 2)", "+ 1)", "j − q + 1 in place of j − q + 1/2: false at ω = 0, j = k = 0, 1 against t₁ = 1/2."),
    ("sbp", "(hG : ∀ j, G j = φ j * Q j)", "(hG : ∀ j, G j = Q j)",
     "G = Q in place of G = φQ: false at ρ = G = Q = 1, φ = 0, J = n = 0, 1 against 0."),
    ("phi_ne", "(hw : w ≠ 0)", "(hw : w ≠ 1)", "ω ≠ 1 in place of ω ≠ 0: false at ω = 0, where φ = 0."),
    ("sbp_G", "- rho w J * Q w J", "+ rho w J * Q w J",
     "+ρ_J Q_J in place of −ρ_J Q_J: false at ω = 1, J = 2, n = 0, where Q₂ = −0.0191 − 0.0781i (`symg_pt.py`)."),
    ("one_add_ne", "(hx : 0 ≤ x)", "(hx : x ≠ 0)", "x ≠ 0 in place of 0 ≤ x: false at c = 1, x = −1."),
    ("phix_eq", "((n + 2 : ℕ) : ℂ) * phi w", "phi w", "no factor j: false at ω = 1, n = 0, where φ₂ ≠ 0."),
    ("Q_tendsto", "atTop (𝓝 0)", "atTop (𝓝 1)", "limit 1 in place of 0: false at ω = 1 (limits are unique)."),
    ("sbp_G_tail", "atTop (𝓝 0)", "atTop (𝓝 1)", "limit 1 in place of 0: false at ω = 1, J = 0 (limits are unique)."),
]
GROUPS = (BASIC, SPLIT, LIMITS, BOUNDS)
n = sum(map(len, GROUPS))
out = ["import DSS\n", """/-!
#1135: %d mutated statements under the proof scripts of the true ones in `DSS/DarbouxSigma.lean` (row 16 of
proof/FORMAL.md, the Darboux telescoping of σ₁, D_entire.md §6; the controls are not copied). This file must NOT
compile. From `lean/`:

    lake env lean review/MustFail1135q.lean      -- exit 1, with %d errors (a script can fail at several steps)

It shows that those proof scripts do not close a false goal. Each mutated statement is false at the point its
docstring names. Made by the scratch script `mkmustfail1135q.py`, which copies each true theorem and
changes only its statement.
-/
""" % (n, int(sys.argv[1])),
       "namespace DSS.DarbouxSigma\n\nopen Complex Filter Topology Finset DSS.Route3Cancel\n\nnoncomputable section\n"]
for g in GROUPS:
    out += [mutate(*m) for m in g]
out.append("end\n\nend DSS.DarbouxSigma\n")
text = "\n".join(out)
long = [i + 1 for i, l in enumerate(text.split("\n")) if len(l) > 120]
assert not long, long
open("review/MustFail1135q.lean", "w", encoding="utf-8").write(text)
names = re.findall(r"\n(?:theorem|lemma) (\S+)", src)
skip = {x for x in names if x.startswith("control_")}
done = {m[0] for L in GROUPS for m in L}
missing = [x for x in names if x not in skip and x not in done]
print(n, "mutations;", len(skip), "controls skipped; not covered:", missing)
