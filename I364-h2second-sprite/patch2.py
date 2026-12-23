import re
p='/home/sprite/w364w/solver/proof/j1_h2_second.py'
s=open(p).read()

# (a) G check per cell
old='''def cell_consts(Mo, S, DP, zb, rw=None, ell=None):
    rw = Cfg.rw if rw is None else rw
    st = state_at(S, DP, zb, rw)'''
new='''G_IN = 100.0          # the Schwarz and Cauchy constants G, G_Xi of the eps-parts are assumed <= G_IN and checked on every cell


def g_check(Mo, S, DP, zb, nang=8):
    """G = sup |z Phi'| and GX = sup |z Xi| over the polydisc of radius rho and the circle |tau| = tau1 (arcs covered by discs) on the
    cell zb: raises if either exceeds G_IN"""
    st = state_at(S, DP, zb, Cfg.rho)
    r = Cfg.tau1
    d = r * math.pi / nang * 1.01
    G = GX = 0.0
    for a in range(nang):
        c = acb(r * math.cos(2 * math.pi * (a + 0.5) / nang), r * math.sin(2 * math.pi * (a + 0.5) / nang)) + disc(d)
        g, zx = g_exact(Mo, st, c)
        G = max(G, max(ub(g.v[i, 0]) for i in range(NO)))
        GX = max(GX, max(ub(zx.v[i, 0]) for i in range(NE)))
    if G > G_IN or GX > G_IN:
        raise ValueError(f"G = {G}, G_Xi = {GX} exceed G_IN = {G_IN} on a cell")
    return G, GX


def cell_consts(Mo, S, DP, zb, rw=None, ell=None):
    rw = Cfg.rw if rw is None else rw
    g_check(Mo, S, DP, zb)
    st = state_at(S, DP, zb, rw)'''
assert old in s; s=s.replace(old,new)

# b5_at: ell fixed
old='''    ell = ell_const(Mo, S, DP, sec["_zbs"][:20])
    lj = 4 * ell[0] * tau0() / (Cfg.rho * Cfg.tau1)'''
new='''    ell = (G_IN, G_IN)
    lj = 4 * ell[0] * tau0() / (Cfg.rho * Cfg.tau1)'''
assert old in s; s=s.replace(old,new)

# (b) bridge: trace, mutations, g_check
old='''            st = state_at(S, DP, zbox, pad)
            g = jac_blocks(Mo, st)'''
new='''            g_check(Mo, S, DP, zbox)
            st = state_at(S, DP, zbox, pad)
            g = jac_blocks(Mo, st)'''
assert old in s; s=s.replace(old,new)
old='''    worst = []
    reach = t_i
    ok_all = True
    for ci in range(len(zs) - 1):'''
new='''    worst = []
    trace = []
    reach = t_i
    ok_all = True
    for ci in range(len(zs) - 1):
        if MUT == "cells" and ci % 2 == 1:                       # MUTATION: every second tile of the real axis dropped
            continue'''
assert old in s; s=s.replace(old,new)
old='''                A[i][NO + k] = pw[i] * (arb(bl["Pm"][i, k]) + arb(lj) * arb(float(Via[i].sum())) / za_a)'''
new='''                A[i][NO + k] = pw[i] * (arb(0 if MUT == "dropP" else bl["Pm"][i, k]) + arb(lj) * arb(float(Via[i].sum())) / za_a)'''
assert old in s; s=s.replace(old,new)
old='''        damp = arb(1) / (2 * zb_a * zb_a)'''
new='''        damp = arb(1) / (2 * zb_a * zb_a) * (-1 if MUT == "sign" else 1)'''
assert old in s; s=s.replace(old,new)
old='''        worst.append((zb_, big * eps))'''
new='''        worst.append((zb_, big * eps))
        trace.append(dict(z=zb_, xP=[float(v.upper()) for v in xPp], xF=[float(v.upper()) for v in xFp], xC=[float(v.upper()) for v in xCp]))'''
assert old in s; s=s.replace(old,new)
old='''    return reach, ok_all, worst
'''
new='''    return reach, ok_all, worst, trace
'''
assert old in s; s=s.replace(old,new)
s=s.replace("rc, ok, worst = bridge_reach(Mo, S, DP, LS, anc, ti, u, pad, ljv, 0)","rc, ok, worst, _tr = bridge_reach(Mo, S, DP, LS, anc, ti, u, pad, ljv, 0)")
# D on the real axis in chain
old='''    out = dict(lnn=Cfg.lnn, pad=pad, u=u,'''
new='''    okr, ratior = in_domain(u, u, 0.0, 0.0)
    print(f"the real segment (0, {u}] lies in D (r_p = {RPS}): {okr}, U0 u* = {ratior:.5f}")
    if not okr:
        return 1
    out = dict(lnn=Cfg.lnn, pad=pad, u=u, ratio_real=ratior,'''
assert old in s; s=s.replace(old,new)
open(p,'w').write(s)
print("ok")
