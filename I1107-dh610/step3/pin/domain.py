"""#1107: is a start at e beyond jP 11's last pinned state inside the residual's domain? For each e, the predictions of
degree 0 and 1 from the pinc states, with Delta predicted or set to the series: max|F| or the error.
usage: domain.py OUT SERIES.json E1,E2,..."""
import sys, argparse
sys.path.insert(0, "/home/nathan/Source/choptuik-1107-frat/hp/i1107")
import numpy as np, mpmath as mp
import ddarr as Q
from negn_dd import ProblemDD
from negn_march import all_states, make, dd_scalar
from negn_cont import poly_predict
from negn_pin import load_series, series
mp.mp.dps = 40
out, ser, es = sys.argv[1], sys.argv[2], [float(v) for v in sys.argv[3].split(",")]
prob, cfg = make(out, argparse.Namespace(mutate=None))
iD = prob.iD
A = load_series(ser, 13)
st = sorted(all_states(out, ["pinc"]), key=lambda s: -s[0])
pts = [(s[0], (s[2][0][:iD + 1].copy(), s[2][1][:iD + 1].copy())) for s in st]
print("states: " + ", ".join("%.5f" % p[0] for p in pts))
for e_req in es:
    e_t = ProblemDD.off_resonance(e_req, pts[-1][0])
    e_dd = dd_scalar(e_t)
    for deg in (0, 1):
        zt = poly_predict(pts, e_t, deg)
        for dl in ("pred", "series"):
            prob.kr = None
            try:
                with np.errstate(over="ignore", invalid="ignore"):
                    z = prob.switch_kr(Q.dd(zt), e_dd, ProblemDD.kr_for(e_t))
                    if dl == "series":
                        dp = Q.from_mp(series(A, e_t))
                        z[0][iD], z[1][iD] = float(dp[0]), float(dp[1])
                    F, dg = prob.residual(z, e_dd, diag=True)
                msg = "max|F| %.2e  tails %s" % (float(np.max(np.abs(F[0] + F[1]))),
                                                {k: "%.1e" % v for k, v in dg.items() if isinstance(v, float)})
            except Exception as ex:
                msg = "raised " + repr(ex)[:70]
            print("e %.5f n %.2f deg %d Delta %-6s: %s" % (e_t, 1 / e_t, deg, dl, msg), flush=True)
