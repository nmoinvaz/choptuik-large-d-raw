p='/home/sprite/w364w/solver/proof/j1_h2_second.py'
s=open(p).read()
s=s.replace('ell = ell_const(Mo, S, DP, b1["sec"]["_zbs"][:10])','ell = (G_IN, G_IN)')
# complex CP, CC blocks in _ball
old='''    g["_ball"] = dict(FP=bb(zG0, oP, NO, NO), FF=bb(zG0, oF, NO, NO), FC=bb(zG0, oC, NE, NO))'''
new='''    g["_ball"] = dict(FP=bb(zG0, oP, NO, NO), FF=bb(zG0, oF, NO, NO), FC=bb(zG0, oC, NE, NO), CP=bb(Crow, oP, NO, NE),
                      CC=bb(Crow, oC, NE, NE))'''
assert old in s; s=s.replace(old,new)
# bridge_reach: forced flag
old='''def bridge_reach(Mo, S, DP, LS, anchor, t_i, u, pad, lj, Ljx, wcell=0.002, cache=None, stop_on_fail=True):'''
new='''def bridge_reach(Mo, S, DP, LS, anchor, t_i, u, pad, lj, Ljx, wcell=0.002, cache=None, stop_on_fail=True, forced=True):'''
assert old in s; s=s.replace(old,new)
old='''        Xv = xv + 2 * cc["TF"]
        xvm = float(np.max(Xv))'''
new='''        Xv = xv + (2 * cc["TF"] if forced else 0.0)
        xvm = float(np.max(Xv))
        if not forced:
            cc = dict(cc, RPhi=cc["RPhi"] * 0, RC=cc["RC"] * 0)'''
assert old in s; s=s.replace(old,new)
# check additions
old='''    print("=> " + ("all checks pass" if not bad else "FAILED: " + ", ".join(bad)))
    return 1 if bad else 0


if __name__'''
new='''    if "bridge" in OPTS:
        from scipy.integrate import solve_ivp
        LS = label_setup(Mo, S, DP)
        b1 = b5_at(Mo, S, DP, Cfg.z0 / math.cos(Cfg.kappa) * (1 + 1e-6))
        ti = float(OPTS.get("bt", "0.0045" if M == 3 else "0.0085"))
        ze = float(OPTS.get("bz", "0.0050" if M == 3 else "0.0090"))
        anc = dict(P=np.ones(NO) * 3.0, F=np.ones(NO) * 50.0, C=np.ones(NE) * 2.0, v=np.zeros(NE))
        reach_, okb, worst_, tr = bridge_reach(Mo, S, DP, LS, anc, ti, ze, 1e-3, b1["lj"], 0, wcell=0.004, stop_on_fail=False, forced=False)
        # the linearized system along the real axis, complex Jacobians of the code at points
        zg = np.geomspace(ti, ze, 60)
        tab = []
        for zv in zg:
            zbp = acb(arb(zv, 0), arb(0, 0))
            stp = state_at(S, DP, zbp, 0.0)
            gp = jac_blocks(Mo, stp)
            bl = gp["_ball"]
            cv_ = lambda a: np.array([[complex(x.real.mid(), x.imag.mid()) for x in row] for row in a])
            tab.append((cv_(bl["FP"]), cv_(bl["FF"]), cv_(bl["FC"]), cv_(bl["CP"]), cv_(bl["CC"])))
        def A_at(zv):
            i = min(max(int(np.searchsorted(zg, zv)), 1), len(zg) - 1)
            f = (zv - zg[i - 1]) / (zg[i] - zg[i - 1])
            return [(1 - f) * a + f * b for a, b in zip(tab[i - 1], tab[i])]
        def rhs(zv, W):
            FP, FF, FC, CP, CC_ = A_at(zv)
            Pv, Fv, Cv_ = W[:NO], W[NO:2 * NO], W[2 * NO:]
            return np.concatenate([Fv / (2 * zv), Fv / (2 * zv * zv) + (FP.dot(Pv) + FF.dot(Fv) + FC.dot(Cv_)) / zv, CP.dot(Pv) + CC_.dot(Cv_)])
        rg = np.random.default_rng(3)
        worst_ratio, best_ratio = 0.0, 1e300
        for trial in range(8):
            ph = np.exp(2j * math.pi * rg.random(NO + NO + NE))
            W0 = np.concatenate([anc["P"], anc["F"] * ti, anc["C"]]) * ph
            sol = solve_ivp(rhs, (ti, ze), W0, method="DOP853", rtol=1e-11, atol=1e-30)
            We = sol.y[:, -1]
            sim = np.concatenate([np.abs(We[:NO]), np.abs(We[NO:2 * NO]) / ze, np.abs(We[2 * NO:])])
            bnd = np.array(tr[-1]["xP"] + tr[-1]["xF"] + tr[-1]["xC"])
            best_ratio = min(best_ratio, float((bnd / sim).min()))
            worst_ratio = max(worst_ratio, float((bnd / sim).max()))
        print(f"10. the label-frame bridge from {ti} to {ze} (no forcing) against a double-precision integration of the linearized system, 8 random phases: bound / simulated between {best_ratio:.3g} and {worst_ratio:.3g} (must be >= 1 and <= 1e4)")
        if not (best_ratio >= 1 and worst_ratio <= 1e4):
            bad.append("bridge")
        if M == 1:
            rec = json.load(open(os.path.join(HERE, "j1_h2_M1.json")))
            Cfg.lnn = rec["lnn"]
            a1 = rec["x_b5"]
            anc1 = dict(P=np.ones(NO) * a1["P"], F=np.ones(NO) * a1["F"], C=np.ones(NE) * a1["C"], v=np.ones(NE) * a1["v"])
            u1 = 0.00919681
            r1_, ok1, w1, tr1 = bridge_reach(Mo, S, DP, LS, anc1, rec["s0"], u1, rec["pad"], b1["lj"], 0, wcell=0.004, stop_on_fail=False)
            xn = rec["x_new"]
            mine = dict(P=max(tr1[-1]["xP"]), F=max(tr1[-1]["xF"]), C=max(tr1[-1]["xC"]))
            rr = {k: mine[k] / xn[k] for k in mine}
            print(f"11. M = 1 bridge from j1_h2_M1.json's B5 anchor to u* = {u1}: mine / record x_new = {', '.join(f'{k} {v:.3f}' for k, v in rr.items())} (bar 0.1 to 1.05); pad met: {ok1}")
            if not (all(0.1 <= v <= 1.05 for v in rr.values()) and ok1):
                bad.append("M = 1 record")
    print("=> " + ("all checks pass" if not bad else "FAILED: " + ", ".join(bad)))
    return 1 if bad else 0


if __name__'''
assert old in s; s=s.replace(old,new)
open(p,'w').write(s)
print('ok')
