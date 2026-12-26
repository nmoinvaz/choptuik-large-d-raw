"""preview.py CENTRE CUT K J RDISC...: everything of an interval but its columns, with a-dagger taken as --adag: the
disc's r, q, M and tau, the interpolation part of Z, the parts of Y0 (main bounded by a ||Pf||) and Z2."""
import argparse, math, sys
from fractions import Fraction
import numpy as np
sys.path.insert(0, "C:/Users/nathan/Source/choptuik-361d200/solver/inner_conv")
import nk_box_second_wide as w
import nk_box_second as nk

centre, cut, k, J, rds = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), sys.argv[5:]
nk.ctx.prec = 200
nk.KDEG = 8
import os
nk.RATIO = Fraction(os.environ.get("RATIO", "6/5"))
cfg = argparse.Namespace(centre=centre, cut=cut, J=J, M=51, nu1=91, L=151, Jw=160, mutate=None, rdisc=rds[0], group=10)
s = w.Wide(k, cfg)
s.defects()
ADAG = 2.1e7
s.wlo = (s.cen["w"][0] - sum(abs(x) for x in s.cen["w"][1:])) / 2.0 ** nk.S
import math as _m
def chain_q(N, rho, level, c):
    up = None if level is None else level + 1
    y, cb = N.get("Y", 1.0, up), N.get("c", 1.0, up)
    E, Z, P = (N.get(k, 1.0, level) for k in ("E", "Z", "P"))
    dP = c["eps"] * rho * Z * c["beta"] * y * rho / 2 * cb * _m.exp(rho * E / 2)
    return c["d"] * ((1 + c["eps1"] * rho * E) * dP + c["eps1"] * rho * (P + 2 * E)), y, cb, E, Z, P
for ratio in ("1", "11/10", "23/20", "6/5"):
    r_ = Fraction(ratio); Np = nk.Norms(s.N.rows, float(r_)); rp = float(nk.RHO * r_); s.wlo = s.cen["w"][0] / 2.0 ** nk.S
    cp = s.consts(None, rp)
    for level in (J + 1, None):
        q = chain_q(Np, rp, level, cp)
        try:
            nk.enclose(Np, rp, 1.0, level, cp); ok = "closes"
        except SystemExit:
            ok = "does NOT close"
        nk.say("  rho'/rho %s level %s: q %.3f y %.3g c %.3g E %.3g Z %.3g P %.3g: %s" % ((ratio, level) + q + (ok,)))
for rd in rds:
    part = rd.split(":")
    cfg.rdisc, nk.PD, nk.RATIO = part[0], int(part[1]), Fraction(part[2])
    nk.RHOP = nk.RHO * nk.RATIO; s.Np = nk.Norms(s.N.rows, float(nk.RATIO))
    try:
        s.bounds()
    except SystemExit as ex:
        nk.say(f"rdisc {rd}: {ex}"); continue
    nk.say("  C' %.4g Cw' %.4g  far rows at q = J + 1, Jw 144 / 160: %.2e / %.2e" % (s.Cp, s.Cpw, s.Cp / float(nk.RATIO) ** (144 - J), s.Cp / float(nk.RATIO) ** (160 - J)))
    nk.say(f"rdisc {rd}: interpolation part of Z = {ADAG * 3.56 * s.disc['tau']:.3e}")
    s.adag = ADAG
    J_, blk = J, nk.Block(J, 51)
    dY = s.dY; T, R, Wd = dY[0].shape
    mu = nk.harm(Wd - 1); sc = float(s.dYscale)
    d = dY[0].astype(float) / sc + 1j * (dY[1].astype(float) / sc)
    f = d / (2 * np.arange(R)[None, :, None] + 1 + 1j * mu[None, None, :] * s.w0)
    sel = np.where(np.abs(mu) <= 51)[0]
    inside = np.zeros((R, Wd), bool); inside[:J + 1, sel] = True
    pf = float(np.abs(f[:, inside]).sum())
    q = sum(abs(x) for x in s.cen["w"][1:]) / s.cen["w"][0]
    al0 = 1 / math.hypot(1, s.wlo) + float(s.b)
    eta = lambda ep, level: (s.N.get("c", 1.0, level if level is None else level + 1) + ep["c"]) * ep["Z"] + ep["c"] * s.N.get("Z", 1.0, level)
    nk.say("  ||Pf|| %.2e  main <= %.2e  omega %.2e  low %.2e  tail %.2e  all %.2e" % (
        pf, ADAG * pf, ADAG * q / (1 - q) * float(np.abs(f[:, :J + 1][:, :, sel]).sum()), ADAG * al0 * eta(s.eps_low, J),
        float(np.abs(f[:, ~inside]).sum()), al0 * eta(s.eps_all, None)))
    s.second()
