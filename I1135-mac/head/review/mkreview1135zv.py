"""Write the #1135 review files of the head enclosures (FORMAL.md row 21): review/MustFail1135zv.lean (Route3Ball),
zw and zx (Route3HeadKernel), zy (Route3HeadB7), zz (Route3HeadBound and Route3HeadChecks), each theorem copied with
one change to its statement under its own proof script, and review/Axioms1135zv.lean (`#print axioms` for every
theorem of the five modules). Blocks are found by position, with the qualified name from the namespace stack, and
the files keep each module's namespace, open, section and variable lines. Run from lean/:
    python3 scratch1135/head/review/mkreview1135zv.py [--dev] [zv=E zw=E ...]
E is the error count a run of the file gave (written into its header); --dev writes scratch1135/head/review/dev_*.lean
with `import DSS.Route3HeadChecks` in place of `import DSS`, line for line the same."""
import os
import re
import sys
import textwrap

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from zvlib import MODS, parse, split  # noqa: E402

DEV = "--dev" in sys.argv
NERR = dict(a.split("=") for a in sys.argv[1:] if "=" in a)
B = "DSS.Route3.Ball."
K = "DSS.Route3.HeadK."
S = "DSS.Route3HeadB7."
H = "DSS.Route3HeadBound."
ARB = "`check_head_arb.py`"
MP = "`mutpoints.py`"

MUTS = {
    # Route3Ball: dyadic balls of radius r/2^S about m/2^S, S = 256, P = 2^S.
    B + "P_pos": ("0 < P", "P < 0", "P < 0 in place of 0 < P: false, P = 2^256."),
    B + "P_posR": ("(0 : ℝ) < P", "(P : ℝ) < 0", "P < 0 in place of 0 < P: false, P = 2^256."),
    B + "int_div_near": ("≤ 1", "≤ 1 / 4", "1/4 in place of 1: false at z = 1, n = 2, where 1/2 − 0 = 1/2."),
    B + "nat_div_up": ("≤ ((a / n : ℕ) : ℝ) + 1", "≤ ((a / n : ℕ) : ℝ)",
                       "without the + 1: false at a = 1, n = 2, 1/2 against 0."),
    B + "Rb.mem_add": ("Rb.mem (x + y) (a.add b)", "Rb.mem (x - y) (a.add b)",
                       "x − y in place of x + y: false at x = y = 1, a = b = ⟨P, 0⟩, where a.add b = ⟨2P, 0⟩ does not "
                       "hold 0."),
    B + "Rb.mem_neg": ("Rb.mem (-x) a.neg", "Rb.mem x a.neg", "x in place of −x: false at x = 1, a = ⟨P, 0⟩."),
    B + "Rb.mem_sub": ("Rb.mem (x - y) (a.sub b)", "Rb.mem (x + y) (a.sub b)",
                       "x + y in place of x − y: false at x = y = 1, a = b = ⟨P, 0⟩."),
    B + "Rb.mem_smul": ("Rb.mem (k * x) (a.smul k)", "Rb.mem x (a.smul k)",
                        "x in place of kx: false at k = 2, x = 1, a = ⟨P, 0⟩."),
    B + "Rb.mem_mul": ("Rb.mem (x * y) (a.mul b)", "Rb.mem (x + y) (a.mul b)",
                       "x + y in place of xy: false at x = y = 1, a = b = ⟨P, 0⟩, where a.mul b is ⟨P, 2⟩."),
    B + "Rb.mem_divNat": ("Rb.mem (x / n) (a.divNat n)", "Rb.mem (x * n) (a.divNat n)",
                          "xn in place of x/n: false at n = 2, x = 1, a = ⟨P, 0⟩."),
    B + "Rb.mem_exact": ("⟨z * P, 0⟩", "⟨z * P + 1, 0⟩", "the centre one unit off: false at every z."),
    B + "Rb.mem_bracket": ("(hi - lo) / 2 + 1⟩", "(hi - lo) / 2⟩",
                           "without the + 1: false at lo = 0, hi = 1, x = 1/P, the ball ⟨0, 0⟩."),
    B + "Rb.abs_le_absUp": ("|x| * P ≤ b.absUp", "|x| * P ≤ (b.m.natAbs : ℝ)",
                            "|m| in place of |m| + r: false at b = ⟨0, 1⟩, x = 1/P."),
    B + "Rb.absLo_le_abs": ("(b.absLo : ℝ) ≤", "(b.absLo : ℝ) + 1 ≤", "one more: false at b = ⟨0, 0⟩, x = 0."),
    B + "Cb.mem_congr": ("Cb.mem z' a", "Cb.mem (z' + 1) a", "z′ + 1 in place of z′: false at z = z′ = 0, a = zero."),
    B + "Cb.mem_zero": ("Cb.mem 0 zero", "Cb.mem 1 zero", "1 in place of 0: false, zero is the exact ball of 0."),
    B + "Cb.mem_ofInt": ("Cb.mem ((x : ℂ) + (y : ℂ) * I)", "Cb.mem ((y : ℂ) + (x : ℂ) * I)",
                         "x and y exchanged: false at x = 1, y = 0."),
    B + "Cb.mem_add": ("Cb.mem (z + w) (a.add b)", "Cb.mem (z - w) (a.add b)",
                       "z − w in place of z + w: false at z = w = 1, a = b = ofInt 1 0."),
    B + "Cb.mem_sub": ("Cb.mem (z - w) (a.sub b)", "Cb.mem (z + w) (a.sub b)",
                       "z + w in place of z − w: false at z = w = 1, a = b = ofInt 1 0."),
    B + "Cb.mem_neg": ("Cb.mem (-z) a.neg", "Cb.mem z a.neg", "z in place of −z: false at z = 1, a = ofInt 1 0."),
    B + "Cb.mem_mul": ("Cb.mem (z * w) (a.mul b)", "Cb.mem (z + w) (a.mul b)",
                       "z + w in place of zw: false at z = w = 1, a = b = ofInt 1 0."),
    B + "Cb.mem_mulI": ("Cb.mem (I * z) a.mulI", "Cb.mem z a.mulI", "z in place of iz: false at z = 1, a = ofInt 1 0."),
    B + "Cb.mem_smul": ("Cb.mem (k * z) (a.smul k)", "Cb.mem z (a.smul k)",
                        "z in place of kz: false at k = 2, z = 1, a = ofInt 1 0."),
    B + "Cb.mem_divNat": ("Cb.mem (z / n) (a.divNat n)", "Cb.mem (z * n) (a.divNat n)",
                          "zn in place of z/n: false at n = 2, z = 1, a = ofInt 1 0."),
    B + "Cb.mem_div": ("Cb.mem (z / w) (a.div b)", "Cb.mem (z * w) (a.div b)",
                       "zw in place of z/w: false at z = 1, w = 2, a = ofInt 1 0, b = ofInt 2 0, 2 against 1/2."),
    B + "Cb.mem_ofInt_real": ("(ofInt x 0)", "(ofInt 0 x)", "ix in place of x: false at x = 1."),
    B + "ω_mul_P": ("(2 * 100000000)", "100000000", "half of ω: false, ω > 0."),
    B + "Wlo_le": ("(Wlo : ℝ) ≤ ω * P", "ω * P ≤ (Wlo : ℝ)",
                   "the order reversed: false, Wlo is an integer and ωP is irrational."),
    B + "le_Whi": ("ω * P ≤ Whi", "(Whi : ℝ) ≤ ω * P", "the order reversed: false, Whi is an integer and ωP is irrational."),
    B + "mem_Wb": ("Cb.mem (ω : ℂ) Wb", "Cb.mem (2 * ω : ℂ) Wb", "2ω in place of ω: false, ω = 3.8221 and Wb's radius is 6.1·10⁻²¹."),
    B + "normUp_sound": ("‖z‖ * P ≤ (normUp b).1", "‖z‖ * P + P ≤ (normUp b).1",
                         "P more: false at z = 0, b = zero, where normUp zero = (1, true)."),
    # Route3HeadKernel
    K + "LMem.mono": ("(hm : m ≤ n) : LMem v L m", "(hm : m ≤ n) : LMem v L (m + 1)",
                      "m + 1 in place of m: false at L = [], n = m = 0."),
    K + "LMem.congr": ("LMem v' L n", "LMem v' L (n + 1)", "n + 1 in place of n: false at L = [], n = 0."),
    K + "v3_eq": ("v3 f = f", "v3 f = fun _ => f 0", "the constant f 0: false at f = id on Fin 3."),
    K + "orbit_length": ("= n + 1", "= n", "n in place of n + 1: false at n = 0, [x] has length 1."),
    K + "orbit_mem": ("Cb.mem (v (k + i))", "Cb.mem (v (k + i + 1))",
                      "the next index: false at n = k = i = 0, x = zero, v i = i, where 1 is not in zero."),
    K + "dot_nil": ("= Cb.zero", "= Cb.ofInt 1 0", "1 in place of zero: false at every A."),
    K + "dot_mem": ("Cb.mem (∑ k ∈ range B.length", "Cb.mem (1 + ∑ k ∈ range B.length",
                    "1 more: false at A = B = [], where dot [] [] = zero."),
    K + "g_rev_take": ("= g B (n - 1 - l)", "= g B (n - l)",
                       "n − l in place of n − 1 − l: false at B = [zero, ofInt 1 0], n = 1, l = 0."),
    K + "dot_rev_mem": ("Cb.mem (∑ l ∈ range n", "Cb.mem (1 + ∑ l ∈ range n",
                        "1 more: false at n = 0, A = B = [], where the ball is zero."),
    K + "g_map_range": ("l = f l", "l = f (l + 1)", "f (l + 1) in place of f l: false at n = 2, l = 0, f k = ofInt k 0."),
    K + "nsum_sound": ("* P ≤ (nsum f n).1", "* P < (nsum f n).1", "< in place of ≤: false at n = 0, 0 < 0."),
    K + "nsum_lo": ("((nsum f n).1 : ℝ) ≤", "((nsum f n).1 : ℝ) <", "< in place of ≤: false at n = 0, 0 < 0."),
    K + "toNat_le": ("(k.toNat : ℝ) ≤ y", "(k.toNat : ℝ) < y", "< in place of ≤: false at k = 0, y = 0."),
    K + "normDown_sound": ("((normDown b).1 : ℝ) ≤", "((normDown b).1 : ℝ) + 1 ≤",
                           "one more: false at z = 0, b = zero, where normDown zero = (0, true)."),
    K + "b3_mem": ("Cb.mem (∑ r, f r)", "Cb.mem (1 + ∑ r, f r)",
                   "1 more: false at f = 0, B = zero, where b3 B = zero."),
    K + "ite_mem": ("(if c then z else 0)", "(if c then z else 1)",
                    "1 in place of 0: false at c = c′ = False, where the ball is zero."),
    K + "sum_Icc_one": ("F (l + 1)", "F l", "F l in place of F (l + 1): false at j = 1, F i = i, 1 against 0."),
    K + "lam_cast": ("= ((ilab nu sh r : ℤ) : ℝ)", "= ((ilab nu sh r : ℤ) : ℝ) + 1", "one more: false everywhere."),
    K + "d_mem": ("Cb.mem ((Mh nu sh).d r)", "Cb.mem (2 * (Mh nu sh).d r)",
                  "2d in place of d: false at r = 2, d = 1 and the ball ofInt 1 0."),
    K + "uB_mem": ("2 * (l : ℂ) + 1 +", "2 * (l : ℂ) + 2 +", "2l + 2 in place of 2l + 1: false at l = 0, λ = 0."),
    K + "vB_mem": ("2 * (l : ℂ) + 2 +", "2 * (l : ℂ) + 1 +", "2l + 1 in place of 2l + 2: false at l = 0, λ = 0."),
    K + "aB_mem": ("Cb.mem (a ω (lam : ℝ) m)", "Cb.mem (2 * a ω (lam : ℝ) m)",
                   "2a in place of a: false at λ = 0, m = 0, where a = 1/2 and the ball has radius 3/P."),
    K + "cjB_mem": ("Cb.mem (cj ω nu j)", "Cb.mem (2 * cj ω nu j)",
                    "2c in place of c: false at ν = 0, j = 0, where c = 1/2."),
    K + "XL_mem": ("(XL lam d N) (N + 1)", "(XL lam d N) (N + 2)", "N + 2 entries: false everywhere, XL has N + 1."),
    K + "UL_mem": ("(UL lam X N) (N + 1)", "(UL lam X N) (N + 2)",
                   "N + 2 entries: false at N = 0, X = [zero], x = 0, UL has N + 1."),
    K + "GLp_mem": ("(GLp A B N) N", "(GLp A B N) (N + 1)",
                    "N + 1 entries: false at N = 0, A = B = [], GLp has N."),
    K + "adm_iff": ("↔ admB nu sh p q r = true", "↔ admB nu sh p q r = false", "false in place of true: false everywhere."),
    K + "f2_iff": ("↔ f2B nu sh p q r = true", "↔ f2B nu sh p q r = false", "false in place of true: false everywhere."),
    K + "SsB_mem": ("Cb.mem (Ss (Mh nu sh) ω nu j)", "Cb.mem (1 + Ss (Mh nu sh) ω nu j)",
                    "1 more: false at N = j = 0, G = [], U = [], where Ss = 0 and the ball is zero."),
    K + "SdB_mem": ("Cb.mem (Sd (Mh nu sh) ω nu j)", "Cb.mem (1 + Sd (Mh nu sh) ω nu j)",
                    "1 more: false at ν = 3, sh = 100, N = 1, j = 0 with the kernel's own lists, where no triple is "
                    "admissible, so Sd = 0 and the ball is zero."),
    K + "D3L_mem": ("(D3L nu Ssl Sdl N) (N + 1)", "(D3L nu Ssl Sdl N) (N + 2)",
                    "N + 2 entries: false at N = 0, D3L has N + 1."),
    K + "F2B_mem": ("Cb.mem ((Mh nu sh).F2 nu r)", "Cb.mem (1 + (Mh nu sh).F2 nu r)",
                    "1 more: false at ν = 3, sh = 100, r = 0, where no pair with one of p, q equal to 2 has λ_p + λ_q = 2, "
                    "so F2 = 0 and the ball is zero."),
    K + "EB_mem": ("Cb.mem (E (Mh nu sh) ω nu r)", "Cb.mem (1 + E (Mh nu sh) ω nu r)",
                   "1 more: false at sh = 0, r = 2, F = F2B, where λ_r = ν, so E = 0 and the ball is zero."),
    K + "RL_mem": ("(RL D Tn X Ev N) (N + 1)", "(RL D Tn X Ev N) (N + 2)",
                   "N + 2 entries: false at N = 0 with the kernel's own lists, RL has N + 1."),
    K + "dpsiB_mem": ("Cb.mem (dpsi (Mh nu sh) ω nu j)", "Cb.mem (1 + dpsi (Mh nu sh) ω nu j)",
                      "1 more: false at ν = 3, sh = 100, F = F2B, where no λ_r is ν, so ψ's term is 0 and the ball is "
                      "zero."),
    K + "Rl_mem": ("(Rl nu sh N X U G Tn Ev) (N + 1)", "(Rl nu sh N X U G Tn Ev) (N + 2)",
                   "N + 2 entries: false at N = 0 with the kernel's own lists, Rl has N + 1."),
    K + "headAcc_eq": ("(max (2 * nu) 10)", "(2 * nu)",
                       "2ν terms in place of max(2ν, 10): false at ν = 0, nf = fun _ => (1, true), 10 against 0."),
    K + "headTerm_mem": ("Cb.mem (dR (Mh nu sh) ω nu j)", "Cb.mem (2 * dR (Mh nu sh) ω nu j)",
                         "2ΔR in place of ΔR: false at ν = 3, sh = −2, j = 0, where |ΔR_0| is in %s and the ball's "
                         "radius is below 10⁻²¹ (the dump of %s)." % ("[0.0857721, 0.0857722]", ARB)),
    K + "headSum_sound": ("Hmu sh nu * P ≤", "Hmu sh nu * P + P ≤",
                          "P more: false at ν = 3, sh = −2, where `chk_minus_3` gives (headSum 3 (−2)).1 ≤ "
                          "0.011013 L³ P < P."),
    K + "headLo_sound": ("((headLo nu sh).1 : ℝ) ≤", "((headLo nu sh).1 : ℝ) + P ≤",
                         "P more: false at ν = 3, sh = −2, where the flag is set (`control_head_tenth`) and "
                         "H ≤ 0.011013 L³ < 1 (`chk_minus_3`)."),
    K + "chk_sound": ("≤ (num : ℝ) / den * (Lexp : ℝ) ^ nu", "≤ (num : ℝ) / den / 2 * (Lexp : ℝ) ^ nu",
                      "half the bound: false at ν = 3, sh = −2, num/den = 11013/10⁶, where chk holds "
                      "(`chk_minus_3`) and 0.0055065 L³ < 1/10 < H (`control_head_tenth`)."),
    K + "above_sound": ("(num : ℝ) / den < Hmu sh nu", "(num : ℝ) / den * 2 < Hmu sh nu",
                        "twice the bound: false at ν = 3, sh = −2, num/den = 1/10, where above holds "
                        "(`control_head_tenth`) and H ≤ 0.011013 L³ < 1/5 (`chk_minus_3`)."),
    # Route3HeadB7
    S + "dR_eq": ("M.F2 nu r / 2 * M.d r", "M.F2 nu r / 3 * M.d r",
                  "F2/3 in place of F2/2: false at M = M3 3 1, w = 0, ν = 3, j = 0, where only r = 2 has λ = ν, with "
                  "F2 = 1/2, d = 1 and α⁻¹ + β⁻¹ = 3, so the sides differ by 1/4."),
    S + "sum_Icc_shift": ("f (i - 1) (n + 1 - i)", "f (i - 1) (n - i)",
                          "n − i in place of n + 1 − i: false at n = 1, f k m = m, 0 against 1."),
    S + "ss_le": ("(2 * j - 1 + Λ * w)", "(2 * j - 2 + Λ * w)",
                  "2j − 2 in place of 2j − 1: false at j = 1, w = 0, u = v = z = t 0, k = 1, lr = Λ = 0, 1/8 "
                  "against 0."),
    S + "sd_le": ("^ 2 / 8) * t w j", "^ 2 / 64) * t w j",
                  "/64 in place of /8: false at j = 0, w = 0, u = v = z = t 0, k = 1, 1/8 against 25/256."),
    S + "sum_adm_eq": ("= ∑ τ ∈ trip nu mu", "= (2 : ℂ) * ∑ τ ∈ trip nu mu",
                       "twice the sum: false at f = 1, ν = 3, μ = 1, where trip has 3 elements, 3 against 6."),
    S + "norm_sum_adm_le": ("≤ (trip nu mu).card * B", "≤ (trip nu mu).card * B / 2",
                            "half the bound: false at f = 1, B = 1, ν = 3, μ = 1, 3 against 3/2."),
    S + "Ss_M3_le": ("(2 * j - 1 + (nu + 2) * w)", "(2 * j - 2 + (nu + 2) * w)",
                     "2j − 2 in place of 2j − 1: false at w = 0, j = 1, ν = 3, μ = 1, p = 1, P = 1, where Ss = −3/8 "
                     "against 0."),
    S + "Sd_M3_le": ("((2 + t w 1) ^ 2 / 8) * t w j)", "((2 + t w 1) ^ 2 / 64) * t w j)",
                     "/64 in place of /8: false at j = 0, w = 0, ν = 3, μ = 1, p = 1, P = 1, where ‖Sd‖ = 3/8 against "
                     "75/256."),
    S + "Ss_zero": ("nu 0 = 0", "nu 0 = 1", "1 in place of 0: false at every M."),
    S + "norm_amp_le": ("‖amp p i‖ ≤ 1", "‖amp p i‖ < 1", "< in place of ≤: false at i = 0, ‖−i‖ = 1."),
    S + "norm_sum33_le": ("≤ 9 * B", "≤ 8 * B", "8B in place of 9B: false at f = 1, B = 1."),
    S + "norm_F2_le": ("≤ 9 / 4", "≤ 1 / 4", "1/4 in place of 9/4: false at ν = μ = 3, p = 1, r = 2, where F2 = 1/2."),
    S + "norm_E_le": ("≤ 9 / (4 * w)", "≤ 1 / (4 * w)",
                      "1/(4w) in place of 9/(4w): false at ν = μ = 2, p = 1, r = 0, w = 1, where ‖E‖ = 1/2."),
    S + "gap_lab": ("→ 1 ≤ |nu - (M3 mu p).lam r|", "→ 2 ≤ |nu - (M3 mu p).lam r|",
                    "2 in place of 1: false at ν = 3, μ = 2, r = 2."),
    S + "Xf_div": ("= d * rho w lam nu l", "= 2 * d * rho w lam nu l", "2d in place of d: false at d = 1, l = 0."),
    S + "rho_lab_le": ("(lab mu i) nu l‖ ≤ P", "(lab mu i) nu l‖ < P",
                       "< in place of ≤: false at P = 1, N = l = 0, ν = 1, where ρ_0 = 1."),
    S + "norm_inv_le_of_im": ("‖z⁻¹‖ ≤ 1 / b", "‖z⁻¹‖ ≤ 1 / (2 * b)", "1/(2b) in place of 1/b: false at z = i, b = 1."),
    S + "norm_term_le": ("≤ 9 * P / (2 * w)", "≤ 9 * P / (2 * w * w)",
                         "9P/(2w²) in place of 9P/(2w): false at ν = μ = 3, p = 1, P = 1, w = 100, j = 0, r = 2, where "
                         "the term is ψ's, about 1/(3w)."),
    S + "norm_Dsum_le": ("≤ 27 * P / (2 * w)", "≤ 27 * P / (2 * w * w)",
                         "27P/(2w²) in place of 27P/(2w): false at ν = μ = 3, p = 1, P = 1, w = 100, j = 0, where the "
                         "sum is about 2/(3w) (`norm_term_le`'s point)."),
    S + "c2_nonneg": ("0 ≤ c2 w nu", "0 < c2 w nu", "< in place of ≤: false at w = ν = 0."),
    S + "norm_cj_le": ("(2 * j + 2 + nu * w)", "(2 * j + 2)",
                       "without νw: false at w = ν = 1, j = 0, √5/4 against 1/2."),
    S + "arith_succ": ("≤ 4 / 3 + c2 w nu", "≤ 5 / 4 + c2 w nu",
                       "5/4 in place of 4/3: false at w = ν = n = 0, c = 1/2, where the left side is 4/3."),
    S + "dR_succ_le": ("‖dR (M3 mu p) w nu (n + 1)‖ ≤", "1000000 * ‖dR (M3 mu p) w nu (n + 1)‖ ≤",
                       "10⁶ times the left side: false at w = ω, ν = 3, μ = 1, p = 1, P = 1 (`B2_le_one`), n = 0, "
                       "where |ΔR_1| = 0.0105323 (%s), 10532 against 859.6 (%s)." % (ARB, MP)),
    S + "dR_zero_le": ("‖dR (M3 mu p) w nu 0‖ ≤", "1000 * ‖dR (M3 mu p) w nu 0‖ ≤",
                       "10³ times the left side: false at w = ω, ν = 3, μ = 1, p = 1, P = 1 (`B2_le_one`), where "
                       "|ΔR_0| = 0.0857722 (%s), 85.77 against 32.93 (%s)." % (ARB, MP)),
    S + "sum_dR_le": ("∑ j ∈ range (n + 1), ‖dR (M3 mu p) w nu j‖", "1000 * (∑ j ∈ range (n + 1), ‖dR (M3 mu p) w nu j‖)",
                      "10³ times the left side: false at w = ω, ν = 3, μ = 1, p = 1, P = 1 (`B2_le_one`), n = 0, "
                      "where the sum is |ΔR_0| = 0.0857722 (%s), 85.77 against 32.93 (%s)." % (ARB, MP)),
    # Route3HeadBound
    H + "two_le_L": ("(2 : ℝ) ≤", "(3 : ℝ) ≤", "3 in place of 2: false, L < 2.09."),
    H + "Gq_step": ("≤ (Lexp : ℝ) * Gq N P nu", "≤ Gq N P nu",
                    "without L: false at N = P = 1, ν = 2, where G increases with ν."),
    H + "Gq_le_pow": ("Gq N P n ≤ Λ * (Lexp : ℝ) ^ n", "Gq N P n ≤ Λ * (Lexp : ℝ) ^ n1",
                      "L^{n₁} in place of L^n: false at N = P = 1, n₁ = 2, n = 3, Λ = G(2)/L², G(3) against G(2)."),
    H + "base_minus": ("(21 : ℕ) ≤ 11013 / 1000000 * (Lexp : ℝ) ^ 21", "(19 : ℕ) ≤ 11013 / 1000000 * (Lexp : ℝ) ^ 19",
                       "ν = 19 in place of 21: false by `control_base_minus`."),
    H + "base_zero": ("(19 : ℕ) ≤ 58818 / 1000000 * (Lexp : ℝ) ^ 19", "(17 : ℕ) ≤ 58818 / 1000000 * (Lexp : ℝ) ^ 17",
                      "ν = 17 in place of 19: false by `control_base_zero`."),
    H + "base_plus": ("(31 : ℕ) ≤ 33073 / 10000 * (Lexp : ℝ) ^ 31", "(29 : ℕ) ≤ 33073 / 10000 * (Lexp : ℝ) ^ 29",
                      "ν = 29 in place of 31: false by `control_base_plus`."),
    H + "Hmu_le_Gq": ("Hmu sh nu ≤ Gq (trip nu ((nu : ℝ) + sh)).card P nu",
                      "Gq (trip nu ((nu : ℝ) + sh)).card P nu ≤ Hmu sh nu",
                      "the sides exchanged: false at sh = 0, ν = 5, P = 1 (`rho_self`), where G = 5553.0 and "
                      "H = 0.436437 (%s, %s)." % (ARB, MP)),
    H + "head_minus_far": ("(Lexp : ℝ) ^ nu", "(Lexp : ℝ)⁻¹ ^ nu",
                           "L⁻ᵛ in place of Lᵛ: false at ν = 21, where 0.011013 L⁻²¹ < 3 · 10⁻⁹ and H = 0.0392152 "
                           "(%s, %s)." % (ARB, MP)),
    H + "head_zero_far": ("(Lexp : ℝ) ^ nu", "(Lexp : ℝ)⁻¹ ^ nu",
                          "L⁻ᵛ in place of Lᵛ: false at ν = 19, where 0.058818 L⁻¹⁹ < 10⁻⁷ and H = 0.411916 (%s, %s)."
                          % (ARB, MP)),
    H + "head_plus_far": ("(Lexp : ℝ) ^ nu", "(Lexp : ℝ)⁻¹ ^ nu",
                          "L⁻ᵛ in place of Lᵛ: false at ν = 31, where 3.3073 L⁻³¹ < 10⁻⁹ and H = 13.6283 (%s, %s)."
                          % (ARB, MP)),
    # Route3HeadChecks
    H + "chk_le": ("≤ (num : ℝ) / den * (Lexp : ℝ) ^ nu", "≤ (num : ℝ) / den / 2 * (Lexp : ℝ) ^ nu",
                   "half the bound: false at ν = 3, sh = −2, num/den = 11013/10⁶ (`chk_minus_3`), where "
                   "0.0055065 L³ < 1/10 < H (`control_head_tenth`)."),
    H + "head_minus_L": ("11013 / 1000000", "11012 / 1000000", "one unit lower: false at ν = 3 by `control_head_unit`."),
    H + "head_zero_L": ("58818 / 1000000", "58818 / 10000000",
                        "a tenth: false at ν = 3, where H = 0.535097 (%s) and 0.0058818 L³ = 0.0535097 (%s)." % (ARB, MP)),
    H + "head_plus_L": ("33073 / 10000", "33073 / 100000",
                        "a tenth: false at ν = 3, where H = 30.0880 (%s) and 0.33073 L³ = 3.00882 (%s)." % (ARB, MP)),
    H + "L_le_exp": ("736 / 1000", "735 / 1000", "0.735 in place of 0.736: false at Λ = 1, ν = 1, e^0.735 < 2.0855 < L."),
    H + "head_minus_le": ("11013 / 1000000 * Real.exp", "11013 / 10000000 * Real.exp",
                          "a tenth: false at ν = 3, 0.0011013 e^2.208 < 1/10 < H (`control_head_tenth`)."),
    H + "head_zero_le": ("58818 / 1000000 * Real.exp", "58818 / 10000000 * Real.exp",
                         "a tenth: false at ν = 3, where H = 0.535097 (%s) and 0.0058818 e^2.208 = 0.0535097 (%s)."
                         % (ARB, MP)),
    H + "head_plus_le": ("33073 / 10000 * Real.exp", "33073 / 100000 * Real.exp",
                         "a tenth: false at ν = 3, where H = 30.0880 (%s) and 0.33073 e^2.208 = 3.00882 (%s)." % (ARB, MP)),
    H + "whole_of_L": ("(hnu : 3 ≤ nu)", "(hnu : 1 ≤ nu)",
                       "ν ≥ 1 in place of ν ≥ 3: false at Λh = Λw = 1, C = 0, T = 0, H = 3 at ν = 1 and 0 elsewhere, "
                       "3 against e^0.736."),
    H + "whole_minus_le": ("10534 / 10000 * Real.exp", "10534 / 100000 * Real.exp",
                           "a tenth: false at ν = 3 with T at its bound, T(3) = 9.48 > 0.10534 e^2.208."),
    H + "whole_zero_le": ("21427 / 10000 * Real.exp", "21427 / 100000 * Real.exp",
                          "a tenth: false at ν = 3 with T at its bound, T(3) = 18.96 > 0.21427 e^2.208."),
    H + "whole_plus_le": ("174640 * Real.exp", "17464 * Real.exp",
                          "a tenth: false at ν = 3 with T at its bound, T(3) = 1588703 > 17464 e^2.208."),
}
CTL = {H + n for n in ("control_base_minus", "control_base_zero", "control_base_plus", "control_sum_small",
                       "control_head_tenth", "control_head_unit")}
FILES = [  # suffix, modules, first and last theorem (inclusive) or None, what
    ("zv", ["Route3Ball"], None, "`DSS/Route3Ball.lean`", "the dyadic balls, their operations and ω"),
    ("zw", ["Route3HeadKernel"], ("LMem.mono", "GLp_mem"), "`DSS/Route3HeadKernel.lean`",
     "the lists of balls and the factors of the recursion"),
    ("zx", ["Route3HeadKernel"], ("adm_iff", "above_sound"), "`DSS/Route3HeadKernel.lean`",
     "the convolutions, the de-mixing, ψ and the sums"),
    ("zy", ["Route3HeadB7"], None, "`DSS/Route3HeadB7.lean`", "the per-term bounds past the head"),
    ("zz", ["Route3HeadBound", "Route3HeadChecks"], None, "`DSS/Route3HeadBound.lean` and `DSS/Route3HeadChecks.lean`",
     "the far range, the head checks and the whole bounds; the controls and the `chk_*` instances are not copied: "
     "the controls are the mutations of those instances"),
]


def wrap(b):
    out = []
    for ln in b.split("\n"):
        while len(ln) > 120:
            k = max(ln.rfind(" (", 0, 120), ln.rfind(" {", 0, 120), ln.rfind(" ≤ ", 0, 120))
            assert k > 4, ln
            out.append(ln[:k])
            ln = "    " + ln[k + 1:]
        out.append(ln)
    return "\n".join(out)


def mutblock(src, thm, old, new, doc):
    s, e, kind, name, q = thm
    stmt, body = split(src[s:e])
    assert stmt.count(old) == 1, (q, old, stmt.count(old))
    pre, _, last = name.rpartition(".")
    wname = (pre + "." if pre else "") + "wrong_" + last
    b = (stmt.replace(old, new) + body).replace("%s %s " % (kind, name), "theorem %s " % wname, 1)
    return "%s\n%s\n" % (textwrap.fill("/-- %s -/" % doc, 120), wrap(b))


def main():
    parsed = {m: parse(m) for m in MODS}
    allq = [t[4] for m in MODS for t in parsed[m][1]]
    assert len(allq) == len(set(allq)), "duplicate qualified names"
    assert set(MUTS) <= set(allq), set(MUTS) - set(allq)
    assert not set(MUTS) & CTL
    done = []
    for suf, mods, rng, path, what in FILES:
        pieces = []
        n = 0
        for m in mods:
            src, thms, skel = parsed[m]
            if rng:
                names = [t[3] for t in thms]
                i0, i1 = names.index(rng[0]), names.index(rng[1])
                thms = thms[i0:i1 + 1]
            events = [(p, 0, line) for p, line in skel] + [(t[0], 1, t) for t in thms]
            for p, kind, x in sorted(events, key=lambda e: e[0]):
                if kind == 0:
                    pieces.append(x + "\n")
                elif x[4] in MUTS:
                    pieces.append(mutblock(src, x, *MUTS[x[4]]))
                    done.append(x[4])
                    n += 1
                elif x[4] not in CTL and not x[3].startswith("chk_"):
                    raise SystemExit("no mutation for %s" % x[4])
        nerr = NERR.get(suf, "?")
        para = textwrap.fill("#1135: %d mutated statements under the proof scripts of the true ones in %s (%s; "
                             "FORMAL.md row 21). This file must NOT compile. From `lean/`:" % (n, path, what), 120)
        head = ["import DSS.Route3HeadChecks" if DEV else "import DSS", "", "/-!", para, "",
                "    lake env lean review/MustFail1135%s.lean      -- exit 1, with %s errors (a script can fail at "
                "several steps)" % (suf, nerr), "",
                textwrap.fill("It shows that those proof scripts do not close a false goal. Each mutated statement is "
                              "false at the point its docstring names. Made by the scratch script "
                              "`mkreview1135zv.py`, which copies each true theorem and changes only its statement.",
                              120), "-/", ""]
        text = "\n".join(head) + "\n" + "\n".join(pieces)
        text = re.sub(r"\n{3,}", "\n\n", text)
        long = [l for l in text.split("\n") if len(l) > 120]
        assert not long, long
        left = re.findall(r"\{[A-Z_0-9]+\}", text)
        out = ("scratch1135/head/review/dev_MustFail1135%s.lean" if DEV else "review/MustFail1135%s.lean") % suf
        open(out, "w", encoding="utf-8").write(text)
        print("MustFail1135%s: %d mutations%s" % (suf, n, "; placeholders left: %s" % left if left else ""))
    assert len(done) == len(set(done)) == len(MUTS), (len(done), len(MUTS))
    head = ["import DSS.Route3HeadChecks" if DEV else "import DSS", "", "/-!",
            textwrap.fill("Axioms of the #1135 theorems of the head enclosures (FORMAL.md row 21) and their controls: "
                          "every theorem of `DSS/Route3Ball.lean`, `DSS/Route3HeadKernel.lean`, "
                          "`DSS/Route3HeadB7.lean`, `DSS/Route3HeadBound.lean` and `DSS/Route3HeadChecks.lean`. Run "
                          "from `lean/` after `lake build`:", 120), "",
            "    lake env lean review/Axioms1135zv.lean", "-/", ""]
    out = ("scratch1135/head/review/dev_Axioms1135zv.lean" if DEV else "review/Axioms1135zv.lean")
    open(out, "w", encoding="utf-8").write("\n".join(head) + "\n" + "".join("#print axioms %s\n" % q for q in allq))
    print("Axioms1135zv:", len(allq), "theorems;", sum(".control_" in q for q in allq), "controls;",
          sum(".chk_" in q for q in allq), "chk instances")


if __name__ == "__main__":
    main()
