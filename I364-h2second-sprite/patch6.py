p='/home/sprite/w364w/solver/proof/j1_h2_second.py'
s=open(p).read()
old='''        za_a, zb_a = arb(za), arb(zb_)
        ln = zb_a - za_a'''
new='''        for k_ in ("FP", "FF", "FC", "CP", "CC", "Cv"):
            BRIDGE_SUP[k_] = max(BRIDGE_SUP.get(k_, 0.0), float(np.max(cc["g"][k_])))
        for k_ in ("RPhi", "RC", "TF"):
            BRIDGE_SUP[k_] = max(BRIDGE_SUP.get(k_, 0.0), float(np.max(cc[k_])))
        for k_ in ("Aff", "Pm", "Cm"):
            BRIDGE_SUP["label_" + k_] = max(BRIDGE_SUP.get("label_" + k_, 0.0), float(np.max(bl[k_])))
        za_a, zb_a = arb(za), arb(zb_)
        ln = zb_a - za_a'''
assert old in s; s=s.replace(old,new)
old='''def bridge_reach('''
new='''BRIDGE_SUP = {}


def bridge_reach('''
assert old in s; s=s.replace(old,new,1)
# chain: reset and store sups of the chain's bridges
old='''        rc, ok, worst, _tr = bridge_reach(Mo, S, DP, LS, anc, ti, u, pad, ljv, 0)
        reach[key] = dict(t=ti, reach=rc, ok_to_u=bool(ok and rc >= u * (1 - 1e-12)))'''
new='''        BRIDGE_SUP.clear()
        rc, ok, worst, _tr = bridge_reach(Mo, S, DP, LS, anc, ti, u, pad, ljv, 0)
        reach[key] = dict(t=ti, reach=rc, ok_to_u=bool(ok and rc >= u * (1 - 1e-12)), sup=dict(BRIDGE_SUP),
                          x_at_reach=dict(P=max(_tr[-1]["xP"]), F=max(_tr[-1]["xF"]), C=max(_tr[-1]["xC"])) if _tr else None)'''
assert old in s; s=s.replace(old,new)
open(p,'w').write(s)
