"""Desk check (#364): the drop control's effect on K2, from b5_numeric.t0_closed at t = 0 with and without F_{+-M}.

    cd $S && $P $OUT/drop_desk.py
"""
import sys
sys.path.insert(0, ".")
for M in (3, 5, 7):
    sys.argv = ["x", f"--M={M}"]
    for k in list(sys.modules):
        if k in ("b5_numeric",):
            del sys.modules[k]
    import b5_numeric as BN
    BN.M = M
    BN.BS.set_M(M)
    w = BN.omega()
    Bt, _ = BN.t0_closed(w)
    full = list(BN.CENTRES[M])
    cut = full[:-2] + ["0", "0"]
    BN.CENTRES[M] = cut
    Bd, _ = BN.t0_closed(w)
    BN.CENTRES[M] = full
    bmax = max(abs(v) for v in Bt.values())
    e = max(abs(abs(Bd[k]) - abs(Bt[k])) for k in Bt) / bmax
    F = complex(-0.5j * float(full[-2]) + 0.5 * float(full[-1]))
    print(f"M = {M}: |F_M| = {abs(F):.3e}; closed form without F_+-M against with it: worst |difference| {e:.2e} of the largest ({bmax:.3f})")
