"""Write review/MustFail1135zd.lean: each theorem of DSS/Proposition4Rate.lean (controls excepted) copied with one change
to its statement, under its own proof script. Run from lean/:
python3 scratch1135/p4rate/mkmustfail1135zd.py N_ERRORS
The points named in the docstrings are checked by scratch1135/p4rate/check_p4rate.py (part 5, witnesses)."""
import re
import sys
import textwrap

PATH = "DSS/Proposition4Rate.lean"
STOP = re.compile(r"\n(?=\n|theorem |lemma |def |abbrev |local |/--|/-!|set_option |end |@\[)")


def block(src, name):
    m0 = re.compile(r"\n(?:@\[simp\] )?(theorem|lemma) %s " % re.escape(name)).search(src)
    i = m0.start(1)
    m = STOP.search(src, i + 1)
    return m0.group(1), src[i:m.start()], i


def split(b):
    k = b.find(" :=")
    if k >= 0:
        return b[:k], b[k:]
    raise ValueError(b)


def mutate(src, name, old, new, doc):
    kind, blk, _ = block(src, name)
    stmt, body = split(blk)
    assert stmt.count(old) == 1, (name, old, stmt.count(old))
    b = (stmt.replace(old, new) + body).replace("%s %s " % (kind, name), "theorem wrong_%s " % name, 1)
    head, _, rest = b.partition("\n")
    if len(head) > 120 and " := " in head:
        p, q = head.rsplit(" := ", 1)
        b = p + " :=\n  " + q + ("\n" + rest if rest else "")
    elif len(head) > 120:
        k = max(head.rfind(" (", 0, 120), head.rfind(" {", 0, 120))
        b = head[:k] + "\n    " + head[k + 1:] + ("\n" + rest if rest else "")
    return "%s\n%s\n" % (textwrap.fill("/-- %s -/" % doc, 120), b)


C = " (check_p4rate.py computes both)"
MUTS = [
    ("norm_prod_one_add_sub_one_sub_sum_le", "- 1 - ∑ i ∈ S, ‖u i‖", "- 1 - 2 * ∑ i ∈ S, ‖u i‖",
     "2Σ‖u_i‖ in place of Σ‖u_i‖: false at S = {0}, u = 1, 0 against e − 3."),
    ("exp_sub_one_sub_mono", "(hσ : 0 ≤ σ)", "(hσ : -2 ≤ σ)",
     "σ ≥ −2 in place of σ ≥ 0: false at σ = −2, U = 0, e⁻² + 1 against 0."),
    ("telescope_eq", "f 0 = f N *", "f 0 = f (N + 1) *",
     "f(N + 1) in place of f(N): false at f(n) = 2⁻ⁿ, u = 1, N = 0, 1 against 1/2."),
    ("telescope_bound", "‖f 0 - 1‖ ≤ Real.exp U - 1", "‖f 0 - 1‖ ≤ Real.exp U - 1 - U",
     "e^U − 1 − U in place of e^U − 1: false at f(0) = 2, f(n) = 1 for n ≥ 1, u₀ = 1, u_n = 0 for n ≥ 1, U = 1, "
     "1 against e − 2."),
    ("telescope_bound2", "- 1 - U + δ", "- 1 - U",
     "without δ: false at f = 1, u = 0, U = 0, L = 1, δ = 1, g = 0, 1 against 0."),
    ("inv_sq_le_telescope", "(hx : 1 ≤ x)", "(hx : 1 / 2 ≤ x)",
     "x ≥ 1/2 in place of x ≥ 1: false at x = 1/2, 4 against 8/3."),
    ("sum_inv_sq_le", "≤ 2 / κ", "≤ 1 / κ", "1/κ in place of 2/κ: false at κ = 1, N = 2, 5/4 against 1."),
    ("sum_inv_cube_le", "≤ 2 / κ ^ 2", "≤ 1 / κ ^ 2", "1/κ² in place of 2/κ²: false at κ = 1, N = 2, 9/8 against 1."),
    ("sum_telescope", "q / ((κ + N : ℝ) : ℂ)", "q / ((κ + N + 1 : ℝ) : ℂ)",
     "κ + N + 1 in place of κ + N: false at q = κ = 1, N = 0, 0 against 1/2."),
    ("norm_mul_add_ge", "x ^ 2 / 4 ≤", "x ^ 2 / 2 ≤", "x²/2 in place of x²/4: false at x = 2, a = b = −1, 2 against 1."),
    ("Gamma_add_ne_zero", "(he : NoPole e)", "(he : e ≠ 0)",
     "e ≠ 0 in place of no poles: false at e = −1, k = 1, where Γ(0) = 0 (`Complex.Gamma_zero`)."),
    ("Fr_step", "(1 + (c * d - a * b) /", "(1 + (c * d + a * b) /",
     "cd + ab in place of cd − ab: false at a = b = c = d = 1, k = 0, where F ≡ 1, 1 against 3."),
    ("Fr_tendsto", "(𝓝 1)", "(𝓝 0)", "limit 0 in place of 1: false at a = b = c = d = 1, where F ≡ 1."),
    ("Fr_tendsto_shift", "(𝓝 1)", "(𝓝 0)", "limit 0 in place of 1: false at a = b = c = d = 1, k = 0, where F ≡ 1."),
    ("natCast_add_eq", "(((k : ℝ) + n : ℝ) : ℂ)", "(((k : ℝ) + n + 1 : ℝ) : ℂ)",
     "k + n + 1 in place of k + n: false at k = n = 0, 0 against 1."),
    ("norm_u_le", "≤ 4 * ‖q‖ * (1 / x ^ 2)", "≤ ‖q‖ * (1 / x ^ 2)",
     "‖q‖/x² in place of 4‖q‖/x²: false at x = 2, a = b = −1, q = 1, 1 against 1/4."),
    ("norm_e_le", "4 * ‖q‖ * (‖1 - a - b‖ + ‖a * b‖) * (1 / x ^ 3)", "‖q‖ * (‖1 - a - b‖ + ‖a * b‖) * (1 / x ^ 3)",
     "without the factor 4: false at x = 2, a = b = −1, q = 1, 5/6 against 1/2."),
    ("sum_norm_u_le", "≤ 8 * ‖q‖ / k", "≤ ‖q‖ / k",
     "‖q‖/k in place of 8‖q‖/k: false at k = 2, a = b = −1, q = 1, N = 1, 1 against 1/2."),
    ("Fr_bound", "Real.exp (8 * ‖c * d - a * b‖ / k) - 1", "Real.exp (‖c * d - a * b‖ / (4 * k)) - 1",
     "‖q‖/(4k) in place of 8‖q‖/k: false at a = b = 2, c = 1, d = 3, k = 4, where F(4) = 5/6, 1/6 against "
     "e^{1/16} − 1 ≈ 0.0645."),
    ("Fr_bound2", "- 1 - (c * d - a * b) / k‖", "- 1 - (a * b - c * d) / k‖",
     "ab − cd in place of cd − ab: false at a = b = 2, c = 1, d = 3, k = 100, where F(100) = 101/102, 0.0198 against "
     "120/k² = 0.012."),
    ("ratio_hyp", "NoPole 1 ∧", "NoPole 0 ∧", "NoPole 0 in place of NoPole 1: false for every s, 0 + 0 = 0."),
    ("ratio_q", "= s * (1 - s) / 4", "= s * (1 + s) / 4", "s(1 + s) in place of s(1 − s): false at s = 1, 0 against 1/2."),
    ("norm_q", "= ‖s * (1 - s)‖ / 4", "= ‖s * (1 - s)‖ / 2", "/2 in place of /4: false at s = −1, 1/2 against 1."),
    ("k0_hyp", "8 * ‖s * (1 - s) / 4‖ ≤ k", "16 * ‖s * (1 - s) / 4‖ ≤ k",
     "16 in place of 8: false at s = 10i, k = 223 ≥ k₀ ≈ 222.25, where 16‖s(1 − s)/4‖ = 40√101 ≈ 402."),
    ("ratio_bound", "Real.exp (2 * ‖s * (1 - s)‖ / k) - 1", "Real.exp (‖s * (1 - s)‖ / (8 * k)) - 1",
     "‖s(1 − s)‖/(8k) in place of 2‖s(1 − s)‖/k: false at s = i, k = 8 ≥ k₀ ≈ 7.48, 0.0434 against "
     "e^{√2/64} − 1 ≈ 0.0223" + C + "."),
    ("ratio_second", "‖ratio s k - 1 - s * (1 - s) / (4 * k)‖", "‖ratio s k - 1 + s * (1 - s) / (4 * k)‖",
     "+s(1 − s)/(4k) in place of −s(1 − s)/(4k): false at s = i, k = 100, 0.00707 against C₂/k² ≈ 0.00134" + C + "."),
    ("eventually_k0", "k0 s ≤ k", "(k : ℝ) ≤ k0 s",
     "k ≤ k₀(s) in place of k₀(s) ≤ k: false at s = 0, where k₀ = 4 and every k ≥ 5 fails."),
    ("ratio_isBigO", "(fun k : ℕ => 1 / (k : ℝ))", "(fun k : ℕ => 1 / (k : ℝ) ^ 2)",
     "O(1/k²) in place of O(1/k): false for every s with Im s ≠ 0 (`control_ratio_rate`)."),
    ("ratio_second_isBigO", "s * (1 - s) / (4 * k)", "s * (1 - s) / (2 * k)",
     "s(1 − s)/(2k) in place of s(1 − s)/(4k): false for every s with Im s ≠ 0 (`control_ratio_coeff` with "
     "c = s(1 − s)/2)."),
    ("not_isBigO_inv", "(fun k : ℕ => 1 / (k : ℝ) ^ 2)", "(fun k : ℕ => 1 / (k : ℝ))",
     "O(1/k) in place of O(1/k²): false for every q, since q/k = O(1/k)."),
    ("Gamma_sub_ne_zero", "(hβ : β.im ≠ 0)", "(hβ : β.re ≠ 0)",
     "Re β ≠ 0 in place of Im β ≠ 0: false at β = 1, x = 1, where Γ(0) = 0."),
    ("ofReal_cpow_ne_zero", "((x : ℂ)) ^ β ≠ 0", "((x : ℂ) - 1) ^ β ≠ 0",
     "x − 1 in place of x: false at x = 1, β = 1, 0¹ = 0."),
    ("g_step", "(1 - β * ((1 / κ : ℝ) : ℂ))", "(1 + β * ((1 / κ : ℝ) : ℂ))",
     "1 + β/κ in place of 1 − β/κ: false at β = i, κ = 1, where g(1) ≠ 0 and the right side is i·g(1)."),
    ("u_bound", "(2 * ‖β‖ + 8 * ‖β‖ ^ 2) * t ^ 2", "(2 * ‖β‖ + 8 * ‖β‖ ^ 2) * t ^ 3",
     "t³ in place of t²: false at β = 1, t = 1/20, where u = −t², 1/400 against 1/800."),
    ("g_tendsto", "(𝓝 1)", "(𝓝 0)",
     "limit 0 in place of 1: false for every β with Im β ≠ 0 and κ > 1, where the true statement gives 1."),
    ("g_bound", "/ κ) - 1", "/ κ ^ 2) - 1",
     "1/κ² in place of 1/κ: false at β = i, κ = 100, 0.00710 against e^{20/κ²} − 1 ≈ 0.00200" + C + "."),
    ("Gamma_ne_zero_of_im", "(hβ : β.im ≠ 0)", "(hβ : β.re ≠ 0)",
     "Re β ≠ 0 in place of Im β ≠ 0: false at β = −1, where Γ(−1) = 0."),
    ("kap_pos", "(hε : 0 < ε)", "(hε : ε ≠ 0)", "ε ≠ 0 in place of ε > 0: false at ε = −1/2, where κ = −1/2."),
    ("Q_eq", "Q β ε = g β (kap ε)", "Q β ε = g β (kap ε + 1)",
     "κ + 1 in place of κ: false at β = i, ε = 1/2 (κ = 3/2), where ‖g(3/2)/g(5/2)‖ = ‖1 − 2i/3‖ = √13/3."),
    ("Q_bound", "* ε) - 1", "* ε ^ 2) - 1",
     "ε² in place of ε: false at β = i, ε = 10⁻³, 0.00141 against e^{40ε²} − 1 ≈ 0.00004" + C + "."),
    ("Q_isBigO", "(fun ε : ℝ => ε)", "(fun ε : ℝ => ε ^ 2)",
     "O(ε²) in place of O(ε): false at β = i, where (Q(ε) − 1)/ε → −β(β + 1) = 1 − i (check_p4rate.py: 1 − i to "
     "10⁻⁶ at ε = 10⁻¹², and ‖Q − 1‖/ε² grows tenfold per decade)."),
    ("Q_tendsto", "(𝓝 1)", "(𝓝 0)",
     "limit 0 in place of 1: false for every β with Im β ≠ 0, where the true statement gives 1."),
    ("prefactor_isBigO", "(hs : s.im ≠ 0)", "(hs : s.re ≠ 0)",
     "Re s ≠ 0 in place of Im s ≠ 0: false at s = −2, where β = 0, Γ(0) = 0 in Lean and so Q ≡ 0."),
    ("Q0_mul", "= Q β ε", "= Q0 β ε",
     "Q0 in place of Q on the right: false at β = 1, ε = 1/3 (κ = 2), where Q0 = 1/4, 1/2 against 1/4."),
]
src = open(PATH, encoding="utf-8").read()
copied = set(src.split("\n"))
nerr = int(sys.argv[1])
n = len(MUTS)
para = textwrap.fill("#1135: %d mutated statements under the proof scripts of the true ones in `DSS/Proposition4Rate.lean` "
                     "(the rates of Proposition 4's steps (vi) and (iv), FORMAL.md row 8; the controls are not "
                     "copied). This file must NOT compile. From `lean/`:" % n, 120)
out = ["import DSS\n", """/-!
%s

    lake env lean review/MustFail1135zd.lean      -- exit 1, with %d errors (a script can fail at several steps)

It shows that those proof scripts do not close a false goal. Each mutated statement is false at the point its
docstring names. Made by the scratch script `mkmustfail1135zd.py`, which copies each true theorem and changes only its
statement.
-/
""" % (para, nerr)]
out.append("open Complex Filter Topology Finset Asymptotics\n\nnoncomputable section\n\n"
           "namespace DSS.Proposition4Rate\n\nopen DSS.Proposition4 (R R_tendsto add_nat_ne_zero)\n\n")
pos = {m[0]: block(src, m[0])[2] for m in MUTS}
out += [mutate(src, *m) for m in sorted(MUTS, key=lambda m: pos[m[0]])]
out.append("end DSS.Proposition4Rate\n")
names = [x for x in re.findall(r"\n(?:@\[simp\] )?(?:theorem|lemma) (\S+)", src) if not x.startswith("control_")]
done = [m[0] for m in MUTS]
assert len(done) == len(set(done)) and set(done) <= set(names), set(done) - set(names)
text = "\n".join(out)
long = [l for l in text.split("\n") if len(l) > 120 and l not in copied]
assert not long, long
open("review/MustFail1135zd.lean", "w", encoding="utf-8").write(text)
print("MustFail1135zd:", n, "mutations")
print("not covered:", [x for x in names if x not in done])
