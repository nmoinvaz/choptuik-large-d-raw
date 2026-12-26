import re, sys
LEAN = '/home/sprite/wleannode/lean/DSS/'
# (file, theorem) -> (old, new) applied to the statement only
M = {
 ('EchoFreeCont','coeff_cont_built'): ("Continuous (fun a => coeff i (pS n a)) ∧", "Continuous (fun a => coeff i (pS n a) / a) ∧"),
 ('EchoFreeCont','ev_joint'): ("(s ×ˢ Metric.closedBall (0 : ℝ) r) := by", "(s ×ˢ Metric.closedBall (0 : ℝ) (2 * r)) := by"),
 ('EchoFreeCont','center_ev_joint'): ("(∀ a, |a - a₀| < δ → 4 * r ≤ rho0 n a)", "(∀ a, |a - a₀| < δ → 8 * r ≤ rho0 n a)"),
 ('EchoFreeCont','center_start_unif'): ("dyc n a x < 0)", "0 < dyc n a x)"),
 ('EchoFreeFlow','fld_lip_joint'): ("(ha : 1 < a)", "(ha : 0 < a)"),
 ('EchoFreeFlow','flow_compare'): ("gronwallBound δ K (K * (|κ - κ'| + |N - N'|)) (c - y)", "gronwallBound δ K 0 (c - y)"),
 ('EchoFreeFlow','chi_lip'): ("|χ y - χ y'| ≤ 2 * N / (a ^ 2 - 1) * |y - y'|", "|χ y - χ y'| ≤ N / (a ^ 2 - 1) * |y - y'|"),
 ('EchoFreeFlow','flow_cont'): ("ContinuousAt (fun N => χ N y0) N0 :=", "ContinuousAt (fun N => χ N y0 + 1 / (N - N0)) N0 :="),
 ('EchoFreeSlowCont','Rj_cont'): ("(hJ : 1 ≤ J)", "(hJ : 0 ≤ J)"),
 ('EchoFreeSlowCont','echoA_cont'): ("(hint : ∀ k : ℕ, N₀ ≠ k)", "(hint : ∀ k : ℕ, N₀ ≠ k + 1000)"),
 ('EchoFreeSlowCont','slow_unif'): ("ρm < slowRho n N c ∧", "2 * slowRho n N c < ρm ∧"),
 ('EchoFreeUnif','rate_lemma'): ("|r w - C| ≤ L * R / ε * w ^ ε", "|r w - C| ≤ L * R * w ^ ε"),
 ('EchoFreeUnif','s_decay_explicit'): ("ψ w1 ^ 2 / w1 ^ (1 + (n - 1) / (2 * (n + 1)))", "ψ w1 ^ 2 / w1 ^ (2 + (n - 1) / (2 * (n + 1)))"),
 ('EchoFreeUnif','rderiv'): ("(2 * N * (1 + w) - κ * (2 * (w + ψ0 w) + (ψ w - ψ0 w)) * ψ0' w) /\n        (w * (w + 2) + κ * ((w + ψ0 w) + (ψ w - ψ0 w)) ^ 2) - N / w)) w :=", "(2 * N * (1 + w) - κ * (2 * (w + ψ0 w) + (ψ w - ψ0 w)) * ψ0' w) /\n        (w * (w + 2) + κ * ((w + ψ0 w) + (ψ w - ψ0 w)) ^ 2) - N / (2 * w))) w :="),
 ('EchoFreeUnif','H_bound_explicit'): ("≤ Lf n N T * w ^ ((n - 1) / (2 * (n + 1)) - 1) :=", "≤ Lf n N T * w ^ ((n - 1) / (2 * (n + 1))) :="),
 ('EchoFreeUnif','dev_explicit'): ("        w ^ ((n - 1) / (2 * (n + 1))) :=", "        w ^ (((n - 1) / (2 * (n + 1))) / 2) :="),
 ('EchoFreeUnif','cone_s_decay_explicit'): ("(hw1b : w1 ≤ b - 1)", "(hw1b : w1 ≤ b)"),
 ('EchoFreeUnif','plane_sol'): ("(hn : 1 < n) (hN : n / 2 < N) (hy : 1 < y₁)", "(hn : 1 < n) (hN : 0 < N) (hy : 1 < y₁)"),
 ('EchoFreeUnif','valid_of_start'): ("∃ χ : ℝ → ℝ, ValidCenter n N a x₁ χ ∧", "∃ χ : ℝ → ℝ, ValidCenter n (N + 1) a x₁ χ ∧"),
 ('EchoFreeUnif','valid_agree'): ("(hx : x₂ ≤ x₁)", "(hx : x₁ ≤ x₂)"),
 ('EchoFreeUnif','decay_unif'): ("(hN : Nlo ≤ N)", "(hN : N ≤ Nlo)"),
 ('EchoFreeUnif','cont_of_rate'): ("|r N w - C N| ≤ A * w ^ ε", "|r N w - C N| ≤ A"),
 ('EchoFreeUnif','center_data_exists'): ("∃ a x₁ : ℝ, ∃ χ : ℝ → ℝ, ValidCenter n N a x₁ χ ∧", "∃ a x₁ : ℝ, ∃ χ : ℝ → ℝ, ValidCenter n (N + 1) a x₁ χ ∧"),
 ('EchoFreeUnif','limit_exists_valid'): ("(hint : ∀ k : ℕ, N ≠ k)", "(hint : ∀ k : ℕ, N ≠ k + 1000)"),
 ('EchoFreeUnif','center_const_exists'): ("(hint : ∀ k : ℕ, N ≠ k) :", "(hint : ∀ k : ℕ, N ≠ k + 1000) :"),
 ('EchoFreeUnif','Cc_spec'): ("CenterConstProp n N (Cc n N) :=", "CenterConstProp n N (Cc n N + 1) :="),
 ('EchoFreeUnif','Lf_cont'): ("(hN1 : 1 < N₀)", "(hN1 : 0 < N₀)"),
 ('EchoFreeUnif','aof_cont'): ("ContinuousAt (aof n) N₀ :=", "ContinuousAt (fun N => aof n N / (N - N₀)) N₀ :="),
 ('EchoFreeUnif','Cc_continuousAt'): ("(hint : ∀ k : ℕ, N₀ ≠ k) :", "(hint : ∀ k : ℕ, N₀ ≠ k + 1000) :"),
 ('EchoFreeUnif','Cc_continuousOn_gap'): ("(hk : 2 ≤ k)", "(hk : 0 ≤ k)"),
 ('EchoFreePole','one_sub_rpow_bound'): ("|1 - w ^ τ| ≤ 4 * |τ| * w ^ (-(1 / 2 : ℝ))", "|1 - w ^ τ| ≤ 4 * |τ| * w ^ (1 / 2 : ℝ)"),
 ('EchoFreePole','theta_deriv'): ("HasDerivAt (theta R N k) (theta' R N k w) w", "HasDerivAt (theta R N k) (-(theta' R N k w)) w"),
 ('EchoFreePole','theta_resonance'): ("- 2 * N * theta R N k w = 0", "- 2 * N * theta R N k w = 1"),
 ('EchoFreePole','theta_bound'): ("|theta R N k w| ≤ 2 * |R| * w ^ k * w ^ (-(1 / 2 : ℝ))", "|theta R N k w| ≤ |R| * w ^ k * w ^ (-(1 / 2 : ℝ))"),
 ('EchoFreePole','theta\'_bound'): ("(1 + 4 * |N|) * w ^ (k - 1)", "(1 + 2 * |N|) * w ^ (k - 1)"),
 ('EchoFreePole','EPhi_abstract'): ("2 * |N| * c0 + 2 * κ * (1 + Mp) * c0 * (Mp' + c1) + κ * c0 ^ 2 * (Mp' + c1)) *\n        (w ^ 2 * a) * s := by", "|N| * c0 + 2 * κ * (1 + Mp) * c0 * (Mp' + c1) + κ * c0 ^ 2 * (Mp' + c1)) *\n        (w ^ 2 * a) * s := by"),
 ('EchoFreePole','forced_bound'): ("4 * M * u ^ (1 / 4 : ℝ))", "2 * M * u ^ (1 / 4 : ℝ))"),
 ('EchoFreePole','rderiv_forced'): ("(-E / ((w * (w + 2) + κ * (w + ψ w) ^ 2) * w ^ N))) w :=", "(E / ((w * (w + 2) + κ * (w + ψ w) ^ 2) * w ^ N))) w :="),
 ('EchoFreePole','coe_Ppoly'): ("= ser (trunc' k a) :=", "= ser a :="),
 ('EchoFreePole','coe_Epoly'): ("= Eser n N (trunc' k a) :=", "= Eser n N a :="),
 ('EchoFreePole','coeff_Eser_congr'): ("(h : ∀ i ≤ j, a i = b i)", "(h : ∀ i < j, a i = b i)"),
 ('EchoFreePole','Eser_trunc_low'): ("{j : ℕ} (hj : j < k) :", "{j : ℕ} (hj : j ≤ k) :"),
 ('EchoFreePole','Eser_trunc_k'): ("= Rj n N a k :=", "= Rj n N a (k + 1) :="),
 ('EchoFreePole','tt_trunc_zero'): ("(hi : k ≤ i)", "(hi : k ≤ i + 1)"),
 ('EchoFreePole','sq2_trunc_zero'): ("(hm : 2 * k ≤ m)", "(hm : k ≤ m)"),
 ('EchoFreePole','Eser_trunc_high'): ("(hj : 3 * k ≤ j)", "(hj : 2 * k ≤ j)"),
 ('EchoFreePole','Pv_deriv'): ("HasDerivAt (Pv k a) (Pd k a w) w", "HasDerivAt (Pv k a) (Pd k a w + 1) w"),
 ('EchoFreePole','eval_Ppoly'): ("= Pd k a w := by", "= Pd k a w + 1 := by"),
 ('EchoFreePole','eval_Epoly'): ("- 2 * N * ((1 + w) * Pv k a w - w) := by", "- N * ((1 + w) * Pv k a w - w) := by"),
 ('EchoFreePole','Epoly_coeff'): ("= coeff j (Eser n N (trunc' k a)) := by", "= coeff (j + 1) (Eser n N (trunc' k a)) := by"),
 ('EchoFreePole','Epoly_resid'): ("- Rj n N a k * w ^ k| ≤", "- Rj n N a k * w ^ (k + 1)| ≤"),
 ('EchoFreePole','Pv_bound'): ("|Pd k a w| ≤ ∑ i ∈ Finset.range k, |a i| * i := by", "|Pd k a w| ≤ ∑ i ∈ Finset.range k, |a i| := by"),
 ('EchoFreePole','tail_bound'): ("(2 * slowB N / slowRho n N c ^ k) * w ^ (k + 1) :=", "(2 * slowB N / slowRho n N c ^ k) * w ^ (k + 2) :="),
 ('EchoFreePole','echoA_cont_le'): ("2 ≤ i → i ≤ j → N₀ ≠ i)", "2 ≤ i → i < j → N₀ ≠ i)"),
 ('EchoFreePole','pole_one'): ("(hτ : |N - K| ≤ 1 / 4) (hNn : n / 2 < N) (hN1 : 1 < N)\n    (hv : ValidCenter", "(hτ : |N - K| ≤ 1 / 2) (hNn : n / 2 < N) (hN1 : 1 < N)\n    (hv : ValidCenter"),
 ('EchoFreePole','coeff_trunc_high'): ("(hKj : K ≤ j)", "(hKj : K ≤ j + 1)"),
 ('EchoFreePole','pole_consts_cont'): ("{n : ℝ} {K : ℕ} (hK : 2 ≤ K) :\n    ContinuousAt (fun N => ∑ i ∈ Finset.range K, |echoA n N i|) (K : ℝ) ∧", "{n : ℝ} {K : ℕ} (hK : 1 ≤ K) :\n    ContinuousAt (fun N => ∑ i ∈ Finset.range K, |echoA n N i|) (K : ℝ) ∧"),
 ('EchoFreePole','Bpole_cont'): ("ContinuousAt (fun N => Bpole n N K wd Tb Mp Mp' Mres RR) N₀ := by", "ContinuousAt (fun N => Bpole n N K wd Tb Mp Mp' Mres RR + 1 / N) N₀ := by"),
 ('EchoFreePole','pole_bound_at'): ("(hKn : n / 2 < K) :", "(hKn : 0 < n / 2) :"),
 ('EchoFreePole','pole_limit'): ("(𝓝 (-(DSS.EchoFreeZero.Rk n K) / 2)) := by", "(𝓝 ((DSS.EchoFreeZero.Rk n K) / 2)) := by"),
 ('EchoFreePole','normalFormData_Cc'): ("(hk₀ : 2 ≤ k₀) :\n    DSS.EchoFreeZero.NormalFormData", "(hk₀ : 1 ≤ k₀) :\n    DSS.EchoFreeZero.NormalFormData"),
 ('EchoFreePole','echoFree_zeros_center'): ("(h4 : n < 4) (hk1 : 1 < k₀)", "(h4 : n < 4) (hk1 : 0 < k₀)"),
}
NS = {'EchoFreePole':'DSS.EchoFreeUnif','EchoFreeCont':'DSS.EchoFreeCont','EchoFreeFlow':'DSS.EchoFreeFlow','EchoFreeSlowCont':'DSS.EchoFreeSlowCont','EchoFreeUnif':'DSS.EchoFreeUnif'}
def chunks(text):
    # split at blank line followed by a non-space char
    parts = re.split(r"\n\n(?=\S)", text)
    return parts
def opens(text, ns):
    i = text.index("namespace " + ns)
    seg = text[i:]
    ops = [l for l in seg.split("\n")[:12] if l.startswith("open ")]
    return ops
def gen(files, exclude=()):
    out = ""
    for f in files:
        text = open(LEAN + f + '.lean').read()
        ns = NS[f]
        out += f"\nnamespace {ns}\n\n" + "\n".join(opens(text, ns)) + "\n\nnoncomputable section\n\n"
        for c in chunks(text):
            m = re.match(r"(?:/--.*?-/\n)?(?:set_option[^\n]*\n)?theorem ([\w']+)", c, re.S)
            if not m: continue
            name = m.group(1)
            if (f, name) not in M: 
                print("NO MUTATION", f, name, file=sys.stderr); continue
            pre = ""
            if "set_option" in c[:c.index("theorem " + name)]:
                pre = re.search(r"set_option[^\n]*\n", c).group(0)
            i = c.index("theorem " + name)
            c = pre + c[i:]
            j = c.index(":= by\n") + len(":= by\n") if ":= by\n" in c else c.index(":=\n") + len(":=\n")
            st, pf = c[:j], c[j:]
            old, new = M[(f, name)]
            if old not in st and old.replace(" :=", " := by\n") not in st:
                # statement may end before ':= by'
                pass
            full = st + pf
            assert old in st, (f, name, old)
            st2 = st.replace(old, new, 1)
            st2 = st2.replace("theorem " + name, "theorem wrong_" + name, 1)
            out += st2 + pf.rstrip() + "\n\n"
        out += "end\n\nend " + ns + "\n"
    return out
if __name__ == '__main__':
    which = sys.argv[1]
    files = {'1': ['EchoFreeCont','EchoFreeFlow','EchoFreeSlowCont'], '2': ['EchoFreeUnif'], '3': ['EchoFreePole']}[which]
    print(gen(files))
