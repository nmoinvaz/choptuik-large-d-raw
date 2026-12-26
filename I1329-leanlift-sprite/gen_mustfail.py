import json,re,sys
bodies=json.load(open('/home/sprite/outleanlift/bodies.json'))
MUT={
'bw_sub_one':("= qw a w ψ","= 2 * qw a w ψ"),
'lift_M':("= 0","= 1"),
'lift_eqs':("(jc a w ψ) (jp","(jc a w ψ + 1) (jp"),
'hasDerivAt_qw':("(2 * a ^ 2 * (((2 * w'","(a ^ 2 * (((2 * w'"),
'hasDerivAt_lift':("HasDerivAt (fun t => cw t (w t)) (jc a (w x) (ψ x)) x","HasDerivAt (fun t => cw t (w t)) (jm n a x (w x) (ψ x)) x"),
'qw_bounds':("qw a w ψ ≤ 2 * a ^ 2","qw a w ψ ≤ a ^ 2"),
'hq_eq':("= 2 * a ^ 2 * gg","= a ^ 2 * gg"),
'hq_bounds':("hq a χ y ≤ 2 * a ^ 2","hq a χ y ≤ a ^ 2"),
'hint_pos':("1 / ((1 - 2 * a ^ 2) * y)","1 / ((1 + 2 * a ^ 2) * y)"),
'hint_continuousOn':("ContinuousOn (hint a χ) (Ioc 1 y₁)","ContinuousOn (hint a χ) (Icc 1 y₁)"),
'Lint_hasDerivAt':("(-hint a χ y)","(hint a χ y)"),
'Lint_continuousOn':("ContinuousOn (Lint a χ y₁) (Ioc 1 y₁)","ContinuousOn (Lint a χ y₁) (Icc 1 y₁)"),
'x_along_curve':("(hq a χ y - 1)) < 0","(hq a χ y - 1)) > 0"),
'inv_anti':("Tendsto Y (𝓝[<] xc) (𝓝 1)","Tendsto Y (𝓝[<] xc) (𝓝 0)"),
'solvesAt_congr':("(hm : m =ᶠ[𝓝 x] m₀)","(hm : m =ᶠ[𝓝 x] p₀)"),
'eqs_solve':("b' = Gb n x b p m ∧","b' = Gc n x b c ∧"),
'eqs_of_G':("(Gc n x b c) (Gp","(Gc n x b c + 1) (Gp"),
'hasDerivAt_of_local':("HasDerivAt f (g x) x","HasDerivAt f (g x + 1) x"),
'glue_solves':("(hx : x₀ ≠ 0)","(hx : x₀ = x₀)"),
'fld_dpx':("      dpx n x (y - 1) (1 - χ)","      -dpx n x (y - 1) (1 - χ)"),
'formula_solves':("(hx₁ : 0 < x₁)","(hx₁ : x₁ < 0)"),
'series_eq_formula':("ev (bS n a) x = bw n a","ev (bS n a) x = 1 + bw n a"),
'formula_tendsto':("(𝓝 (bw n a w₁ ψ₁))","(𝓝 (bw n a w₁ ψ₁ + 1))"),
'continuousAt_glue':("(hleft : ∀ y ≤ x₁, f y = g y)","(hleft : ∀ y ≤ xc, f y = g y)"),
'lift_core':("x₁ < xc ∧\n      Tendsto","xc < x₁ ∧\n      Tendsto"),
'exists_solution_to_cone':("2 * a ^ 2 = 1 - n / (2 * N)","2 * a ^ 2 = 1 + n / (2 * N)"),
'valid_zero':("= ev (ser (echoA n N)) w","= ev (ser (echoA n N)) w + 1"),
'contDiffOn_ev_nat':("ContDiffOn ℝ k (ev f) (Ioo (-ρ) ρ)","ContDiffOn ℝ k (ev f) (Ioo (-ρ) (2 * ρ))"),
'contDiffOn_ev':("ContDiffOn ℝ ∞ (ev f) (Ioo (-ρ) ρ)","ContDiffOn ℝ ∞ (ev f) (Ioo (-ρ) (2 * ρ))"),
'contDiffAt_ev':("(hx : |x| < ρ)","(hx : |x| < 2 * ρ)"),
'solves_smooth':("(hx : ∀ x ∈ U, x ≠ 0 ∧ x - c x ≠ 0 ∧ x + c x ≠ 0)","(hx : ∀ x ∈ U, x ≠ 0 ∧ x - c x ≠ 0)"),
'qs_eq':("qs a w s = qw a w (w * s)","qs a w s = qw a w (2 * w * s)"),
'psi0_eq':("= w * Sf n N w","= 2 * w * Sf n N w"),
'Sf_contDiffOn':("(Ioo (-slowRho n N c) (slowRho n N c))","(Ioo (-slowRho n N c) (2 * slowRho n N c))"),
'exists_r0':("∀ w ∈ Ioo (-r₀) r₀, qs a w (Sf n N w) < 1","∀ w ∈ Ioo (-r₀) r₀, qs a w (Sf n N w) < 0"),
'Q_contDiffOn':("(hr₀ : r₀ ≤ 1 / 2)","(hr₀ : r₀ ≤ 3)"),
'Gf_contDiffOn':("(hr₀ : r₀ ≤ 1 / 2)","(hr₀ : r₀ ≤ 3)"),
'Gf_neg':("Gf a n N w < 0","0 < Gf a n N w"),
'Phi_hasDerivAt':("(Phi a n N) (Gf a n N w) w","(Phi a n N) (2 * Gf a n N w) w"),
'Phi_zero':("Phi a n N 0 = 0","Phi a n N 0 = 1"),
'Xt_contDiffOn':("ContDiffOn ℝ ∞ (Xt a n N xc) (Ioo (-r₀) r₀)","ContDiffOn ℝ ∞ (Xt a n N xc) (Ioo (-r₀) (2 * r₀))"),
'Xt_hasDerivAt':("(Xt a n N xc w * Gf a n N w) w","(Xt a n N xc w + Gf a n N w) w"),
'Xt_zero':("Xt a n N xc 0 = xc","Xt a n N xc 0 = 2 * xc"),
'Xt_pos':(": 0 < Xt a n N xc w",": 0 < Xt a n N xc w - 1"),
'Xt_strictAnti':("StrictAntiOn (Xt a n N xc)","StrictMonoOn (Xt a n N xc)"),
'X_eq_Xt':("X (1 + w) = Xt a n N xc w","X (1 + w) = 2 * Xt a n N xc w"),
'inverse_near':("|Wt x| < r₂ ∧","|Wt x| < r₂ / 2 ∧"),
'psi0_dpx':("ψ' * dwx a x w ψ = dpx n x w ψ","ψ' * dwx a x w ψ = 2 * dpx n x w ψ"),
'solvesAt_limit':("(hx0 : x₀ ≠ 0)","(hx0 : x₀ = x₀)"),
'kN_rel':("2 * a ^ 2 / (1 - 2 * a ^ 2) = 2 * N / n - 1","2 * a ^ 2 / (1 - 2 * a ^ 2) = 2 * N / n"),
'fields_eq':("pw a w (w * s) = a * s","pw a w (w * s) = 2 * a * s"),
'tilde_contDiffAt':("(hx : |Wt x| < r₀)","(hx : |Wt x| < 3)"),
'tilde_solvesAt_ne':("(hw0 : Wt x ≠ 0)","(hw0 : Wt x = Wt x)"),
'solution_smooth_at_cone':("c xc = xc ∧","c xc = 2 * xc ∧"),
'taylor_lim':("(hi : i ≤ M)","(hi : i ≤ M + 1)"),
'rpow_split':("w ^ N = w ^ i * w ^ (N - i)","w ^ N = w ^ i * w ^ (N + i)"),
'tendsto_rpow_zero':("(𝓝[>] 0) (𝓝 0)","(𝓝[>] 0) (𝓝 1)"),
'lim_lower':("(hi : (i : ℝ) < N)","(hi : (i : ℝ) ≤ N)"),
'flat_zero':("(hnw : ∀ k : ℕ, N ≠ k)","(hnw : N = N)"),
'lift_isLift':("(hN : n / 2 < N)\n    (hv","(hN : 0 < N)\n    (hv"),
'converse_smooth':("(hK : N < K)","(hK : N ≤ K)"),
'smooth_extension_of_Cc_zero':("(hC : Cc n N = 0)","(hC : Cc n N = 1)"),
'smooth_iff_Cc_zero':("Cc n N = 0 ↔","Cc n N = 1 ↔"),
'coneSolution_of_Cc_zero':("(hC : Cc n N = 0)","(hC : Cc n N = 1)"),
'theorem1_in_x':("(hk1 : 1 < k₀)","(hk1 : 0 < k₀)"),
}
files=[("EchoFreeLiftAlg",),("EchoFreeLiftX",),("EchoFreeLiftGlue",),("EchoFreeLiftSol",),("EchoFreeLift",),("EchoFreeLiftZero",),("EchoFreeLiftSmooth",),("EchoFreeLiftCone",),("EchoFreeLiftFlat",),("EchoFreeLiftConv",),("EchoFreeLiftThm",)]
def header(f):
    t=open(f'/home/sprite/wleanlift/lean/DSS/{f}.lean').read()
    m=re.search(r'^namespace (\S+)\n(.*?)^noncomputable section',t,re.S|re.M)
    return m.group(1),m.group(2)
def block(f):
    ns,hd=header(f)
    out=[f"namespace {ns}\n{hd}noncomputable section\n"]
    if f=="EchoFreeLiftCone": out.append("variable {n N c a : ℝ}\n")
    if f=="EchoFreeLiftThm": pass
    cnt=0
    for full,(ff,b) in bodies.items():
        if ff!=f: continue
        short=full.rsplit('.',1)[1]
        old,new=MUT[short]
        # statement part: up to first ':= by' or ':=' (or the pattern-match bars)
        k=b.find(':= by'); k2=b.find(':=\n'); 
        cand=[x for x in (k,b.find(':=')) if x>=0]
        j=min(cand) if short!='contDiffOn_ev_nat' else b.index('\n  | 0')
        st,rest=b[:j],b[j:]
        assert old in st,(short,old)
        st=st.replace(old,new,1)
        st=re.sub(r'^theorem '+re.escape(short)+r'\b','theorem wrong_'+short,st,count=1)
        pre = "open DSS.EchoFreeLift in\n" if short=='solution_smooth_at_cone' else ""
        out.append(pre+st+rest+"\n\n"); cnt+=1
    out.append(f"end\n\nend {ns}\n")
    return "".join(out),cnt
parts={1:["EchoFreeLiftAlg","EchoFreeLiftX","EchoFreeLiftGlue","EchoFreeLiftSol","EchoFreeLift","EchoFreeLiftZero","EchoFreeLiftSmooth"],
       2:["EchoFreeLiftCone","EchoFreeLiftFlat","EchoFreeLiftConv","EchoFreeLiftThm"]}
for idx,fs in parts.items():
    txt=[];total=0
    for f in fs:
        b,c=block(f); txt.append(b); total+=c
    name="MustFail_leanlift.lean" if idx==1 else "MustFail_leanlift_2.lean"
    hdr=f"""import DSS

/-!
#1329, the lift of the plane curve to x (proof/FORMAL.md rows 97 to 99): {total} mutated statements under the proof scripts of the true
ones in {", ".join("`DSS/%s.lean`"%f for f in fs)}. This file must NOT compile. From `lean/`:

    lake env lean review/MustFail_leanlift{"" if idx==1 else "_2"}.lean     -- exit 1, with ERRORS errors

It shows that those proof scripts do not close a false goal. Each mutation changes only the statement, as the `wrong_*` name says:
`wrong_x` in namespace N breaks `N.x`. Made by copying the true theorems and changing one thing in each statement (a factor, a
hypothesis weakened, a conclusion changed). The count is Lean's. The review is in two files because the proofs are heavy
(`MustFail_leanlift_2.lean`: `DSS/EchoFreeLiftCone.lean`, `EchoFreeLiftFlat.lean`, `EchoFreeLiftConv.lean`, `EchoFreeLiftThm.lean`).
-/

set_option autoImplicit false

"""
    open(f'/home/sprite/wleanlift/lean/review/{name}','w').write(hdr+"".join(txt))
    print(name,total)
