"""Write review/MustFail1135j.lean: each theorem of DSS/L2Forcing.lean (controls excepted) copied with one
change to its statement, under its own proof script. Run from lean/: python3 scratch1135/mkmustfail1135j.py N_ERRORS"""
import re
import sys
import textwrap

src = open("DSS/L2Forcing.lean", encoding="utf-8").read()


def block(name):
    i = src.index("theorem %s " % name)
    m = re.compile(r"\n\n(?=\S)").search(src, i)
    return src[i:m.start()]


def split(b):
    m = re.search(r" :=(?=[ \n])", b)
    return b[:m.start()], b[m.start():]


def mutate(name, old, new, doc):
    stmt, body = split(block(name))
    assert stmt.count(old) == 1, (name, old, stmt.count(old))
    b = (stmt.replace(old, new) + body).replace("theorem %s " % name, "theorem wrong_%s " % name, 1)
    omit = "omit B in\n" if name == "S_s" else ""
    return "%s%s\n%s\n" % (omit, textwrap.fill("/-- %s -/" % doc, 120), b)


WAVE = "on the travelling background `wave` at (0, 0)"
CALC = [
    ("near_s", "(x, t) ∈ U", "(x, t + 1) ∈ U", "Points near (s, t) moved by 1 in t: false for U the unit ball, s = t = 0."),
    ("near_t", "(s, x) ∈ U", "(s + 1, x) ∈ U", "Points near (s, t) moved by 1 in s: false for U the unit ball, s = t = 0."),
    ("contDiffAt_of", "(U2 g) (s, t)", "(U2 g) (s + 1, t)",
     "Smoothness at (s + 1, t): false for U = {s < ½}, g = |s − 1|, s = t = 0."),
    ("line_s", "(fderiv ℝ F (s, t) (1, 0))", "(fderiv ℝ F (s, t) (0, 1))",
     "The s-line's derivative as the t-direction: false for F = Prod.fst at (0, 0), 1 against 0."),
    ("line_t", "(fderiv ℝ F (s, t) (0, 1))", "(fderiv ℝ F (s, t) (1, 0))",
     "The t-line's derivative as the s-direction: false for F = Prod.snd at (0, 0), 1 against 0."),
    ("has_ps", "(ps g s t)", "(pt g s t)", "∂_s as ∂_t: false for U = ℝ², g(s, t) = s."),
    ("has_pt", "(pt g s t)", "(ps g s t)", "∂_t as ∂_s: false for U = ℝ², g(s, t) = t."),
    ("smooth_pt", ") : SmoothOn U (pt g)", ") :\n    SmoothOn Set.univ (pt g)",
     "∂_t g smooth on all of ℝ²: false for U = {t > 0}, g(s, t) = |t|, where ∂_t g is the sign of t."),
    ("smooth_ps", ") : SmoothOn U (ps g)", ") :\n    SmoothOn Set.univ (ps g)",
     "∂_s g smooth on all of ℝ²: false for U = {s > 0}, g(s, t) = |s|, where ∂_s g is the sign of s."),
    ("comm", "= pt (ps g) s t", "= pt (pt g) s t", "∂_s∂_t g = ∂_t∂_t g: false for U = ℝ², g(s, t) = st, 1 against 0."),
    ("pt_of_eq", "pt g s t = v", "pt g s t = 2 * v", "Twice the derivative: false for U = ℝ², g(s, t) = t, e = id, v = 1."),
    ("ps_of_eq", "ps g s t = v", "ps g s t = 2 * v", "Twice the derivative: false for U = ℝ², g(s, t) = s, e = id, v = 1."),
    ("pt_congr", "pt f s t = pt g s t", "ps f s t = ps g s t",
     "Agreement on the t-line fixing ∂_s: false for U = ℝ², s = 0, f = 0, g(s, t) = s."),
    ("pt_zero", "= fun _ _ => 0", "= fun _ _ => 1", "∂_t 0 = 1: false."),
    ("ps_zero", "= fun _ _ => 0", "= fun _ _ => 1", "∂_s 0 = 1: false."),
    ("sum_W_jet", "F2W j + F0W j", "F2W j - F0W j",
     "F̃⁽²⁾ − F̃⁽⁰⁾ = G in W: false at P₁ = P₂ = C₀ = 1, the other jets 0, where it is −16 against −4."),
    ("sum_E_jet", "F2E j + F0E j", "F2E j - F0E j",
     "F̃⁽²⁾ − F̃⁽⁰⁾ = G in E^t_t: false at P₁ = C₀ = 1, the other jets 0, where it is 8 against 0."),
]
ON = [
    ("phi_s", "= phiS (jet c Φ s t)", "= -phiS (jet c Φ s t)", "Φ_s with the sign flipped: false %s, where Φ_s = 1."),
    ("c_s", "= cS (jet c Φ s t)", "= 2 * cS (jet c Φ s t)", "Twice c_s: false %s, where c_s = 1."),
    ("phi_st", "= phiST (jet c Φ s t)", "= phiSTT (jet c Φ s t)", "Φ_st as Φ_stt: false %s, 2 against 8."),
    ("phi_stt", "= phiSTT (jet c Φ s t)", "= phiST (jet c Φ s t)", "Φ_stt as Φ_st: false %s, 8 against 2."),
    ("c_st", "= cST (jet c Φ s t)", "= cS (jet c Φ s t)", "c_st as c_s: false %s, 3 against 1."),
    ("ps_P1", "= phiST (jet c Φ s t)", "= phiS (jet c Φ s t)", "∂_sΦ_t as Φ_s: false %s, 2 against 1."),
    ("ps_C1", "= cST (jet c Φ s t)", "= cS (jet c Φ s t)", "∂_s c_t as c_s: false %s, 3 against 1."),
    ("ps_P2", "= phiSTT (jet c Φ s t)", "= phiST (jet c Φ s t)", "∂_sΦ_tt as Φ_st: false %s, 8 against 2."),
    ("phi_ss", "= phiSS (jet c Φ s t)", "= phiSTT (jet c Φ s t)", "Φ_ss as Φ_stt: false %s, 2 against 8."),
    ("c_ss", "= cSS (jet c Φ s t)", "= cS (jet c Φ s t)", "c_ss as c_s: false %s, 3 against 1."),
    ("sum_W", "F2W (jet c Φ s t) + F0W", "F2W (jet c Φ s t) - F0W",
     "F̃⁽²⁾ − F̃⁽⁰⁾ = 𝓛₀[(0, Φ_s)] in W: false %s, 8 against −4."),
    ("sum_E", "F2E (jet c Φ s t) + F0E", "F2E (jet c Φ s t) - F0E",
     "F̃⁽²⁾ − F̃⁽⁰⁾ = 𝓛₀[(0, Φ_s)] in E^t_t: false %s, 0 against 4."),
    ("G_W", "= -4 * ps c s t", "= 4 * ps c s t", "G[W] = +4c_sΦ_s/c: false %s, −4 against 4."),
    ("G_E", "* ps (pt Φ) s t", "* ps Φ s t", "G[E^t_t] with Φ_s for Φ_ts: false %s, 4 against 2."),
    ("GW_eq", "GW (jet c Φ s t) =", "GE (jet c Φ s t) =", "The stored G[E^t_t] as the W row: false %s, 4 against −4."),
    ("GE_eq", "GE (jet c Φ s t) =", "GW (jet c Φ s t) =", "The stored G[W] as the E^t_t row: false %s, −4 against 4."),
    ("translation_W", "W0 c Φ (ps c) (ps Φ)", "W0 c Φ (ps c) (fun s t => -ps Φ s t)",
     "The translation with its scalar half's sign flipped solving W: false %s, where it is −2G[W] = 8."),
    ("translation_E", "E0 1 c Φ (ps c) (ps Φ)", "E0 1 c Φ (ps c) (fun s t => -ps Φ s t)",
     "The translation with its scalar half's sign flipped solving E^t_t: false %s, where it is −2G[E^t_t] = −8."),
    ("lapse_W", "= -(F2W (jet c Φ s t) + F0W (jet c Φ s t))", "= F2W (jet c Φ s t) + F0W (jet c Φ s t)",
     "𝓛₀[(c_s, 0)] = +(F̃⁽²⁾ + F̃⁽⁰⁾) in W: false %s, 4 against −4."),
    ("lapse_E", "= -(F2E (jet c Φ s t) + F0E (jet c Φ s t))", "= F2E (jet c Φ s t) + F0E (jet c Φ s t)",
     "𝓛₀[(c_s, 0)] = +(F̃⁽²⁾ + F̃⁽⁰⁾) in E^t_t: false %s, −4 against 4."),
    ("Y_s", "= YS (jet c Φ s t)", "= phiS (jet c Φ s t)", "Y_s as Φ_s: false %s, 2 against 1."),
    ("S_s", "= 2 * ps (ps Φ) s t", "= ps (ps Φ) s t", "S_s = Φ_ss: false for Φ = s²/2, 2 against 1."),
    ("F2W_heat", "- Yh c Φ s t ^ 2", "+ Yh c Φ s t ^ 2", "F̃⁽²⁾[W] = S_s + ¼Y²S: false %s, 2 against 6."),
    ("F0W_heat", "= -ps (Sh Φ) s t", "= ps (Sh Φ) s t", "F̃⁽⁰⁾[W] = S_s − ¼Y²S: false %s, −6 against 2."),
    ("F2E_heat", "- Yh c Φ s t * ps", "+ Yh c Φ s t * ps", "F̃⁽²⁾[E^t_t] = ½S² + ½YY_s + ⅛Y⁴: false %s, 2 against 6."),
    ("F0E_heat", "= -(Sh Φ s t ^ 2 / 2)", "= Sh Φ s t ^ 2 / 2", "F̃⁽⁰⁾[E^t_t] = ½S² + YY_s: false %s, 2 against 6."),
    ("G_W_heat", "* Sh Φ s t / 2)", "* Sh Φ s t / 4)", "𝓛₀[(0, Φ_s)] = −¼Y²S in W: false %s, −4 against −2."),
    ("G_E_heat", "+ Yh c Φ s t ^ 4 / 8", "- Yh c Φ s t ^ 4 / 8",
     "𝓛₀[(0, Φ_s)] = ½YY_s − ⅛Y⁴ in E^t_t: false %s, 4 against 0."),
]
ON = [(a, b, c, d % WAVE if "%s" in d else d) for a, b, c, d in ON]
WV = [
    ("dw_s", "(-2) s", "2 s", "∂_s w = 2: false, it is −2."),
    ("dw_t", "(-2) t", "2 t", "∂_t w = 2: false, it is −2."),
    ("cw_ne", "cw s t ≠ 0", "cw s t ≠ 1", "c ≠ 1 on w > 0: false at (0, 0)."),
    ("ps_cw", "= cw s t ^ 3", "= cw s t ^ 2", "c_s = c²: false at (0, 3/8), where c = 2."),
    ("pt_cw", "= cw s t ^ 3", "= cw s t ^ 2", "c_t = c²: false at (0, 3/8), where c = 2."),
    ("ps_Φw", "= cw s t ^ 2", "= cw s t ^ 3", "Φ_s = c³: false at (0, 3/8), where c = 2."),
    ("pt_Φw", "= cw s t ^ 2", "= cw s t ^ 3", "Φ_t = c³: false at (0, 3/8), where c = 2."),
    ("wave", "Background Uw cw Φw", "Background Uw cw (fun s t => 2 * Φw s t)",
     "(c, 2Φ) as a background: false, c_s = c³ while (2Φ_t)²/c = 4c³."),
    ("mem0", "((0 : ℝ), (0 : ℝ)) ∈ Uw", "((1 : ℝ), (0 : ℝ)) ∈ Uw", "(1, 0) in w > 0: false, w = −1."),
    ("cw0", "cw 0 0 = 1", "cw 0 0 = 2", "c(0, 0) = 2: false, it is 1."),
    ("wave_GW", "= -4", "= 4", "G[W] = 4 at (0, 0): false, it is −4."),
    ("wave_GE", "= 4", "= -4", "G[E^t_t] = −4 at (0, 0): false, it is 4."),
]
n = len(CALC) + len(ON) + len(WV)
out = ["import DSS\n", """/-!
#1135: %d mutated statements under the proof scripts of the true ones in `DSS/L2Forcing.lean` (row 23 of
proof/FORMAL.md, the ℓ = 2 forcing identity F̃⁽²⁾ + F̃⁽⁰⁾ = 𝓛₀[(0, Φ_s)]; the controls are not copied). This file
must NOT compile. From `lean/`:

    lake env lean review/MustFail1135j.lean      -- exit 1, with %d errors (a script can fail at several steps)

It shows that those proof scripts do not close a false goal. Each mutated statement is false at the point its
docstring names; on the travelling background `wave` at (0, 0) the jets are P = (1, 2, 8, 48) and C = (1, 1, 3, 15),
and Φ_s = c_s = 1, Φ_st = 2, Φ_stt = 8, Φ_ss = 2, c_st = c_ss = 3, Y = S = Y_s = 2. Made by the scratch script
`mkmustfail1135j.py`, which copies each true theorem and changes only its statement.
-/
""" % (n, int(sys.argv[1])),
       "namespace DSS.L2Forcing\n\nopen DSS.L2Operator Filter Topology\nopen scoped ContDiff\n\nnoncomputable section\n"]
out += [mutate(*m) for m in CALC]
out.append("section OnShell\n\nvariable {U : Set (ℝ × ℝ)} {c Φ : ℝ → ℝ → ℝ} (B : Background U c Φ) {s t : ℝ}\n\n"
           "include B\n")
out += [mutate(*m) for m in ON]
out.append("end OnShell\n")
out += [mutate(*m) for m in WV]
out.append("end\n\nend DSS.L2Forcing\n")
text = "\n".join(out)
long = [i + 1 for i, l in enumerate(text.split("\n")) if len(l) > 120]
assert not long, long
open("review/MustFail1135j.lean", "w", encoding="utf-8").write(text)
names = re.findall(r"\n(?:@\[[^\]]*\] )?theorem (\S+)", src)
skip = {x for x in names if x.startswith("control_")}
done = {m[0] for m in CALC + ON + WV}
missing = [x for x in names if x not in skip and x not in done]
print(n, "mutations;", len(skip), "controls skipped; not covered:", missing)
