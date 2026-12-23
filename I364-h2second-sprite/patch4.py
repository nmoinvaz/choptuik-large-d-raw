p='/home/sprite/w364w/solver/proof/j1_h2_second.py'
s=open(p).read()
old='''    eS = 2 * (maxC * max(ephi.values()) + rz * 7 * max(eq.values()) + rz * 40 * (maxC * maxP * maxP + 1) * max(ep.values()))'''
new='''    maxPhi = max(abs(Phi[mu]).upper() for mu in ODD) + max(ephi.values())
    eS = 2 * (maxC * max(ephi.values()) + maxPhi * max(ec.values()) + rz * 7 * max(eq.values())
              + rz * 40 * ((maxC * maxP * maxP + 1) * max(ep.values()) + maxP ** 3 * max(ec.values())))'''
assert old in s; s=s.replace(old,new)
old='''    res["_cells"], res["_consts"] = cells, consts'''
new='''    res["_cells"], res["_consts"] = cells, consts
    res["sup"] = {k: float(max(np.max(c_[k]) for c_ in consts)) for k in ("FP", "FF", "FC", "CP", "CC", "Cv", "RPhi", "RC", "TF")}'''
assert old in s; s=s.replace(old,new)
old='''    out = dict(lnn=Cfg.lnn, pad=pad, u=u, ratio_real=ratior,'''
new='''    secsum = {k: float(np.max(b0["sec"][k])) for k in ("FP", "FF", "FC", "CP", "CC", "Cv", "RPhi", "RC", "TF")}
    out = dict(lnn=Cfg.lnn, pad=pad, u=u, ratio_real=ratior, sector_Z0=secsum, b5_start=dict(Z=b0["Z"], rho=b0["rho"], x=list(b0["x"])),
               mu=[m.str(10) for m in LS["mu"]], delta=LS["delta"].str(8),'''
assert old in s; s=s.replace(old,new)
s=s.replace('''out = dict(lnn=Cfg.lnn, pad=pad, u=u, ratio_real=ratior, sector_Z0=secsum''','''out = dict(lnn=Cfg.lnn, pad=pad, u=u, ratio_real=ratior, sector_Z0=secsum''')
# the dict continues: ensure no duplicate 'paths=paths' issue
open(p,'w').write(s)
print('ok')
