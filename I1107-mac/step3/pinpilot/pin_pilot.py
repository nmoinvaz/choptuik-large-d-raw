"""#1107 pilot of negn_pin.pinned_solve on two states with known behaviour.
A (determined): an e > 0 solve (D 125, x_m 0.6875), pinned at its own Delta and at Delta + 1e-8.
   Expect: F at its floor (<= 1e-21) and dD_free ~ 0 for +0; F >= 1e-13 and dD_free = -1e-8 (+-1e-10) for +1e-8; rD
   well above the floor (>= 1e-6) in both.
B (family): the jP 11 march state at n = -72.3, pinned at Delta(z) + 1e-4.
   Expect: F <= 1e-25 (a family member has that Delta) and rD <= 1e-13 (Delta's column in the others' range).
usage: pin_pilot.py A_OUT A_STATE B_OUT B_STATE"""
import sys, argparse
sys.path.insert(0, "/Users/nathan/Source/choptuik-1107/hp/i1107")
import mpmath as mp
from negn_dd import Jac
from negn_march import load_state, make
from negn_pin import pinned_solve

mp.mp.dps = 40
opts = argparse.Namespace(refresh=1, tau=1e-9, tau_free=1e-13, null_tol=1e-14, its=30, tol=1e-25)
for out, path, shifts in ((sys.argv[1], sys.argv[2], (0.0, 1e-8)), (sys.argv[3], sys.argv[4], (1e-4,))):
    prob, cfg = make(out, argparse.Namespace(mutate=None))
    z, e, kr = load_state(path)
    prob.kr = kr
    d0 = prob.delta(z)
    jac = Jac(prob, 2, rel=1e-8)
    for sh in shifts:
        zz, nF, info, fac = pinned_solve(prob, jac, z, e, d0 + sh, opts, lambda s: None)
        print("%s e %.6f shift %.0e: F %.1e  rD %.1e  n_null %d  dD_free %+.3e  s_low %s" % (
            path.rsplit("/", 1)[-1], float(e[0]), sh, nF, info["rD"], info["n_null"], info["dD_free"],
            " ".join("%.1e" % v for v in info["s_low"])), flush=True)
    jac.close()
