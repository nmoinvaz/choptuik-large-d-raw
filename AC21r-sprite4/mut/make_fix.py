"""enclose_fix.py = enclose_mut.py (my hooks, inert without MYMUT) + a production-size honesty check at the centre."""
src = open('REVIEW_OUT/mut/enclose_mut.py').read()
old = '''    B = remainder_B(m1X, m0X, u_m_ar, Zr)
    say(f"remainder bounds B = ({B[0].str(3)}, {B[1].str(3)})")
'''
new = old + '''    # --- reviewer's addition: honesty check at production size, at the centre (z_c). Builds the series at twice the length and
    # --- requires (a) the measured weighted tail of each curve <= its delta, (b) |G_2NT - G_NT| at z_c <= B componentwise.
    PL2 = Par(a)
    PL2.NT_s, PL2.NT_0 = 2 * P.NT_s, 2 * P.NT_0
    m1L, m0L, _ = build_pair(model, D(rc, 1), PL2, Rs_box, False)
    gL = G0(m1L, m0L, u_m_ar, sc)
    m1N, m0N, _ = build_pair(model, D(rc, 1), P, Rs_box, False)
    gN = G0(m1N, m0N, u_m_ar, sc)
    eps_c = [gL[0].v - gN[0].v, gL[1].v - gN[1].v]
    okB = [bool(B[i] >= up(eps_c[i])) for i in range(2)]
    okT = []
    for nm_, ml_, bb_, R_, th_, NT_ in (("P_s", m1L, b1, m1X.R, P.th_s, P.NT_s), ("P_0", m0L, b0, m0X.R, P.th_0, P.NT_0)):
        t_ = arb(0)
        Rp_ = R_ ** NT_
        for j in range(NT_ + 1, 2 * NT_ + 1):
            Rp_ = Rp_ * R_
            t_ = t_ + (up(ml_.Y[0][j].v) + th_ * up(ml_.Y[1][j].v)) * Rp_
        okT.append(bool(t_.upper() <= bb_["delta"].upper()))
        say(f"honesty {nm_}: measured tail {t_.upper().str(3, radius=False)} <= delta {bb_['delta'].upper().str(3, radius=False)}: {okT[-1]}")
    say(f"honesty G: |G_2NT - G_NT|(z_c) = ({up(eps_c[0]).str(3)}, {up(eps_c[1]).str(3)}) <= B: {okB}")
    if not (all(okB) and all(okT)):
        say("FAIL: a bound is below the measured truncation error")
        return finish(a, False)
'''
assert src.count(old) == 1
src = src.replace(old, new)
open('REVIEW_OUT/mut/enclose_fix.py', 'w').write(src)
print("ok")
