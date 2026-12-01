"""Row 23 scratch: on-shell reduction of L0[(0, Phi_s)] and the heat-variable forms (L2_C2_REVIEW finding 2),
in t-jets, by a reduction written here (not l2_mode's reduce_bg), against data/l2_c2_forcing.json."""
import json, sys, sympy as sp
s, t = sp.symbols("s t")
Ph, c = sp.Function("Phi")(s, t), sp.Function("c")(s, t)
P = sp.symbols("P1:9"); C = sp.symbols("C0:8")
cs = sp.diff(Ph, t) ** 2 / c                             # c_s = Phi_t^2 / c (kappa = 1)
Phs = sp.diff(sp.diff(Ph, t) / c, t) / c                 # Phi_s = c^-1 (c^-1 Phi_t)_t
def red(e):
    for _ in range(6):
        rep = {}
        for a in e.atoms(sp.Derivative):
            vc = dict(a.variable_count); ns = vc.get(s, 0); nt = vc.get(t, 0)
            if ns:
                base = cs if a.expr == c else Phs
                d = sp.diff(base, t, nt) if nt else base
                rep[a] = sp.diff(d, s, ns - 1) if ns > 1 else d
        if not rep: break
        e = e.xreplace(rep)
    return e
def sym(e):
    rep = {}
    for a in e.atoms(sp.Derivative):
        vc = dict(a.variable_count); assert not vc.get(s, 0); k = vc[t]
        rep[a] = P[k - 1] if a.expr == Ph else C[k]
    return sp.cancel(e.xreplace(rep).xreplace({c: C[0]}))
psi = sp.diff(Ph, s)
Pt = lambda f, k=1: sp.diff(f, t, k)
W0 = sp.diff(psi, s) - Pt(psi, 2) / c ** 2 + Pt(psi) * Pt(c) / c ** 3          # W0 at gamma = v = 0
E0 = 2 * Pt(psi) * Pt(Ph) / c ** 2                                            # E0 at gamma = v = 0, kappa = 1
G = {"W": sym(red(W0)), "E^t_t": sym(red(E0))}
d = json.load(open(sys.argv[1]))
q = {nm: {k: sp.sympify(v, locals={**{str(x): x for x in P + C}}) for k, v in d[nm].items()} for nm in ("l2", "l0", "G")}
for k in G:
    print(k, "G:", sp.factor(G[k]), "| vs json G:", sp.cancel(G[k] - q["G"][k]), "| l2+l0-G:", sp.cancel(q["l2"][k] + q["l0"][k] - G[k]))
Y = 2 * Pt(Ph) / c; S = 2 * psi
Ys, Ss = sp.diff(Y, s), sp.diff(S, s)
short = {("l2", "W"): Ss - Y ** 2 * S / 4, ("l0", "W"): -Ss - Y ** 2 * S / 4,
         ("l2", "E^t_t"): S ** 2 / 2 - Y * Ys / 2 + Y ** 4 / 8, ("l0", "E^t_t"): -S ** 2 / 2 + Y * Ys}
for (nm, k), e in short.items():
    print(nm, k, "short - json:", sp.cancel(sym(red(e)) - q[nm][k]))
print("G W short (-Y^2 S/2) - G:", sp.cancel(sym(red(-Y ** 2 * S / 2)) - G["W"]), "; G E short:", sp.cancel(sym(red(Y * Ys / 2 + Y ** 4 / 8)) - G["E^t_t"]))
# intermediate forms for Lean
for nm, e in (("Phi_s", psi), ("Phi_st", Pt(psi)), ("Phi_stt", Pt(psi, 2)), ("Phi_ss", sp.diff(psi, s)), ("c_st", Pt(sp.diff(c, s))),
              ("c_ss", sp.diff(c, s, 2)), ("Y_s", Ys)):
    print(nm, "=", sp.factor(sym(red(e))))
# translation mode: L0[(c_s, Phi_s)] = 0
gam = sp.diff(c, s)
W0t = 2*gam*Pt(Ph,2)/c**3 - 3*gam*Pt(Ph)*Pt(c)/c**4 + sp.diff(psi, s) - Pt(psi,2)/c**2 + Pt(gam)*Pt(Ph)/c**3 + Pt(psi)*Pt(c)/c**3
E0t = -gam*Pt(Ph)**2/c**3 + 2*Pt(psi)*Pt(Ph)/c**2 - sp.diff(gam, s)/c
print("L0[(c_s, Phi_s)]:", sp.cancel(sym(red(W0t))), sp.cancel(sym(red(E0t))))
