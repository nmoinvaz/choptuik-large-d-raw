#!/usr/bin/env python3
"""builds proof/A_all_modes_cut.md from the old note, the section pieces in ~/outballclose/sec and the data files"""
import csv, re, sys, os, subprocess, math
R = os.path.expanduser("~/wballclose"); S = os.path.expanduser("~/outballclose/sec"); D = f"{R}/solver/inner_conv/data"
old = subprocess.run(["git", "-C", R, "show", "9e48ee1d0:proof/A_all_modes_cut.md"], capture_output=True, text=True).stdout
def sec(name): return open(f"{S}/{name}").read()
def sci(x, d=2):
    x = float(x)
    if x == 0: return "0"
    if not math.isfinite(x): return str(x).replace('inf', '∞')
    e = int(math.floor(math.log10(abs(x)))); m = x / 10 ** e
    return f"{m:.{d}f}e{e:+d}".replace("e+", "e+").replace("e-0", "e-").replace("e+0", "e+")
def rows(f): return list(csv.DictReader(open(f"{D}/{f}")))
# ---- split the old note
i7 = old.index("## 7. Status of H1 to H4"); i8 = old.index("## 8. Commands"); i9 = old.index("## 9. In balls")
head, s7, s8, s9 = old[:i7], old[i7:i8], old[i8:i9], old[i9:]
lemmas = s9[s9.index("**Lemma T (a Taylor step"):s9.index("**Data and trust.**")]
oldtable = s9[s9.index("| run | result |"):s9.index("Monodromy radius")]
oldctl = s9[s9.index("Controls (`mode_cut_ball.py controls CENTRE`"):s9.index("Cost (one core")]
CTL_OLD_TEXT = "the line of `controls` in the table above (`mode_cut_ball.py controls CENTRE`, the old checks with their mutations)"
J20_TEXT = open(os.path.expanduser("~/outballclose/sec/j20.txt")).read().strip() if os.path.exists(os.path.expanduser("~/outballclose/sec/j20.txt")) else "not run"
REASM_TEXT = open(os.path.expanduser("~/outballclose/sec/reasm.txt")).read().strip() if os.path.exists(os.path.expanduser("~/outballclose/sec/reasm.txt")) else ""
# ---- section 9
t9 = sec("s9.md")
h = rows("mode_cut_h2plain.csv")
tab = ["| J | N | a₁ | a_Δ | a_dat | a_Ω | ε_th | left side | outside |", "|---|---|---|---|---|---|---|---|---|"]
for r in h: tab.append(f"| {r['J']} | {r['N']} | {sci(r['a1'])} | {sci(r['aD'])} | {sci(r['adat'])} | {sci(r['aom'])} | {sci(r['eps_th'])} | **{sci(r['lhs'])}** | {r['sd']} |")
t9 = t9.replace("H2PLAIN_TABLE", "\n".join(tab))
pl = []
try:
    for r in rows("mode_cut_ball2.csv"):
        if r.get('lhs') in (None, '') or r.get('closes') is None: continue
        pl.append(f"| {r['label']} (J {r['J']}, K {r['K']}, m {r['m']}) | left side {sci(r['lhs'])}, a₁ {sci(r['a1'])}, a_Ω {sci(r['aom'])}, {r['sd']} outside, closes {r['closes']} |")
except FileNotFoundError: pass
# the first version's rows of the other stages
pl_old = [l for l in oldtable.splitlines() if l.startswith("| sol")]
t9 = t9.replace("PLANTED_ROWS", "\n".join(pl + [l.replace("| sol.", "| first version, sol.") for l in pl_old]))
# ---- section 10
t10 = sec("s10.md"); hx = rows("mode_cut_h2x.csv"); hxr = []
for r in hx: hxr.append(f"| {r['x']} | {r['J']} | {float(r['theta_hh']):.4f} | {float(r['theta_hh_x1']):.4f} | {float(r['theta_low']):.4g} | {sci(r['s'])} | {float(r['Jstar']):.1f} |")
t10 = t10.replace("H2X_ROWS", "\n".join(hxr))
sc = rows("mode_cut_h2scan.csv") if os.path.exists(f"{D}/mode_cut_h2scan.csv") else []
meta = {"flat": ("none (flat r_t)", "–"), "env147": ("147", "0.2231"), "env180": ("180", "0.2231"), "env200": ("200", "0.2231"), "env220": ("220", "0.2231"), "legacy_F1only": ("first version's relative form, F1 only", "–"), "noomegaz": ("147 (the Z factor of ω dropped: a mutation)", "0.2231")}
scr = []
for r in sc:
    jb, xe = meta.get(r["label"], (r["label"], "")); scr.append(f"| {jb} | {xe} | {r['tail_ok']} | {sci(r['lhs'])} (a_dat {sci(r['adat'])}) |")
t10 = t10.replace("H2SCAN_ROWS", "\n".join(scr))
t10 = t10.replace("SCAN_TEXT", "")
# ---- section 11, 12
t11 = sec("s11.md"); ex = rows("mode_cut_ext.csv"); e0 = {r["seq"]: r for r in ex if float(r["sigma"]) == 0.0}; e6 = {r["seq"]: r for r in ex if float(r["sigma"]) > 0.5}
t11 = t11.replace("EXT_TEXT", "at most " + sci(max(float(r["max_ratio_extension_to_assumed"]) for r in e0.values())) + " of the assumed value at σ = 0 (worst at power " + e0["c"]["at_power"] + "; c " + sci(e0["c"]["ratio_at_129"]) + ", W " + sci(e0["W"]["ratio_at_129"]) + ", Z " + sci(e0["Z"]["ratio_at_129"]) + ", G " + sci(e0["G"]["ratio_at_129"]) + " at 129 and about 1e-8 at 200: the old assumption was safe by 5000 at its worst power). At σ = 0.6 the extension is " + sci(max(float(r["ratio_at_129"]) for r in e6.values())) + " of it at power 129, and above it later (" + sci(e6["c"]["ratio_at_200"]) + " at 200 for c): the weighted sums at σ = 0.6 do not fall by 0.8 per power there, so that part of the first version's assumption is false. It is unused (below).")
t12 = sec("s12.md"); h1 = rows("mode_cut_h1.csv")[-1]
t12 = t12.replace("H1CONST_TEXT", f"γ = {float(h1['gamma']):.1f} for every θ (h ← h {float(h1['gamma_hh']):.1f}, h ← k {float(h1['gamma_hk']):.1f}, k ← h {float(h1['gamma_kh']):.1f}); at σ = {h1['sigma']} γ = {float(h1['gamma_sigma']):.1f}, so Σ|ν|γ_ν ≤ {float(h1['holder']):.0f} (finite, as the Hölder condition needs); the largest singular value of C(θ)D^(−1/2) on the exact block (J = 128, |ν| ≤ 90, 64 values of θ) is {float(h1['measured']):.2f}, below γ (`--mutate=h1small`, γ × 0.05, exits 1); relative bound ‖Cy‖ ≤ 0.01‖Dy‖ + {float(h1['gamma'])**2/0.04:.2g}‖y‖.")
t9 = t9.replace("**What changed in the budget**", lemmas + "**What changed in the budget**", 1)
# controls
cl = [l for l in open(os.path.expanduser("~/outballclose/controls.log")).read().splitlines() if "exit" in l]
def short(l):
    m = re.match(r"\S+ exit (\d+) \(want (\d+)\): (.*?) :: (.*)$", l); rc, want, cmd, last = m.groups()
    cmd = re.sub(r"/home/sprite/in361b/centre_36_m131.json", "CENTRE", cmd); cmd = re.sub(r"--q=0.8 --abs=1.37e-20 --tailmult=2e4 --kappa=1e-4 --JM=128 --sigmas=0.05 --h2env=147:1:0.2231 --h3=extend", "P", cmd); cmd = re.sub(r"--dir=\S+|--csv=\S+|--label=\S+|--work=\S+|--cache=\S+|--oldcache=\S+", "", cmd); cmd = re.sub(r"\s+", " ", cmd).strip()
    return f"| `{cmd}` | {rc} | {want} | {last.strip()[:90].replace('|', chr(92) + '|')} |"
ct = ["| command (mode_cut_ball.py or mode_cut.py, first word) | exit | wanted | last line |", "|---|---|---|---|"] + [short(l) for l in cl]
t9 = t9.replace("CONTROLS_TABLE", "\n".join(ct))
t9 = t9.replace("CONTROLS_OLD", CTL_OLD_TEXT + "\n\n" + oldctl.strip() + "\n")
t9 = t9.replace("J20_TEXT", J20_TEXT); t9 = t9.replace("REASSEMBLY_TEXT", REASM_TEXT)
NEWV = '''**State after the gaps of the ball-arithmetic count were closed (sections 7 and 9 to 12; the verdict above and sections 1 to 6
are the first version's, kept for its lemmas and tables).** Left side of (★★) at J = 80, N = 101: **2.46e-3** (float64
pipeline), against 1.57e-3 in the first version; the review's two missing items (the slack matrix, ω) are in, and
H2 (σ-weighted sums, harmonics above 131, ω), H3 (the decay beyond the stored powers) and H1 (evolution family) are
proved or reduced to named float64 code (§7). The certificate's norm carries no weight in μ and none in the power
beyond ρ^j (§10.1); the budget needs none for the true solution. The count of five stays *conditional* on t5's ball run
and on the trusted float64 code; it is not *certified*.

'''
head = head.replace("## 1. What is shared, what is new", NEWV + "## 1. What is shared, what is new", 1)
out = head.rstrip() + "\n\n" + sec("s7.md") + s8 + t9 + "\n" + t10 + "\n" + t11 + "\n" + t12
open(f"{R}/proof/A_all_modes_cut.md", "w").write(out)
print(len(out.splitlines()), "lines")
