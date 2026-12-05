"""E1 of #1193: series radii of form S's centre (z = x^2) and horizon (w = 1 - x^2) series from a stored state.

usage: e1.py STATE.npz OUT.json [--kc=240] [--ks=300] [--mutate=ccoef|hcoef|noslave|...] [--quiet]
Everything is float64, numpy only. The centre series is run with the z-scale lam (fseries_s.FactoredS.centre) so that
its coefficients stay of order one.
"""
import json
import sys
import time

import numpy as np

sys.path.insert(0, "/home/sprite/out1193/scripts")
sys.path.insert(0, "/home/sprite/w1193/solver/factored")
import e1lib as L  # noqa: E402
from fseries import harmonics_odd  # noqa: E402
from fseries_s import FactoredS  # noqa: E402

args = [a for a in sys.argv[1:] if not a.startswith("--")]
opts = dict(a[2:].split("=", 1) if "=" in a else (a[2:], "1") for a in sys.argv[1:] if a.startswith("--"))
path, outp = args[0], args[1]
KC = int(opts.get("kc", 240))
KS = int(opts.get("ks", 300))
mut = opts.get("mutate", "")
est_mut = opts.get("est_mutate", "")
S = L.load(path)
D, M, n = S["D"], S["M"], S["D"] - 2.0
om = 2 * np.pi / S["Delta"]
p1, c0, mh = S["p1"], S["c0"], S["mh"]
th = np.pi * np.arange(M) / M
res = dict(path=path.split("/")[-1], D=D, M=M, Delta=float(S["Delta"]), omega=float(om), nodes=[nd["x"] for nd in S["nodes"]],
           c0_min=float(c0.min()), c0_max=float(c0.max()), c0_argmin=int(c0.argmin()), mutate=mut)
say = (lambda *a: None) if "quiet" in opts else print
t0 = time.time()

# the tau strip of p1: slope of -ln|F_j| against the odd harmonic j (notes/LOW_D.md section 20), window j = 21..min(61, M/2)
hp1 = harmonics_odd(p1)
jlo, jhi = 21, min(61, M // 2 - 1)
jj = np.arange(jlo, jhi + 1, 2)
beta = -np.polyfit(jj, np.log(hp1[(jj - 1) // 2]), 1)[0]
res["beta_p1"] = float(beta)
res["rho_x_strip_pred"] = float(beta * c0.min() / om)  # x of the nearest strip singularity, i beta c / omega at the smallest c0
say("D %.4f M %d: Delta %.12f omega %.4f c0 [%.4g, %.4g] beta(p1) %.4f -> strip prediction x_c = beta c0min/omega = %.4g"
    % (D, M, S["Delta"], om, c0.min(), c0.max(), beta, res["rho_x_strip_pred"]))

# ---------------------------------------------------------------- centre
fc = FactoredS(D, M, kc=20, zK=1e-6, mutate=mut)
with np.errstate(all="ignore"):
    ce = fc.centre(p1, c0, om)
Nu = L.supnorm(ce["series"][0])
lam = float(Nu[19] / Nu[20]) if np.isfinite(Nu[20]) and Nu[20] > 0 else 1e-3  # pilot radius in z
fc = FactoredS(D, M, kc=KC, zK=lam, mutate=mut)
ce = fc.centre(p1, c0, om, lam=lam)
Us = ce["series"]
fields = dict(zip("UVcX", Us))
cent = {}
for nm, Y in fields.items():
    N = L.supnorm(Y)
    ws = L.windows(N, mutate=est_mut)
    cent[nm] = dict(ds=[w["ds"] * lam for w in ws], ls3=[w["ls3"] * lam for w in ws], last=ws[1]["last"] * lam, g_ds=ws[1]["g_ds"],
                    g_ls3=ws[1]["g_ls3"], N_sample={int(k): float(N[k]) for k in (10, 40, 80, 120, 160, 200, KC) if k <= KC})
rho_z = min(min(v["ds"][1], v["ls3"][1]) for v in cent.values())
rho_z_ds = min(v["ds"][1] for v in cent.values())
rho_z_ls3 = min(v["ls3"][1] for v in cent.values())
spread = [w for v in cent.values() for w in v["ds"] + v["ls3"]]
res["centre"] = dict(lam=lam, kc=KC, fields=cent, rho_z_ds=rho_z_ds, rho_z_ls3=rho_z_ls3, rho_z_spread=[min(spread), max(spread)],
                     rho_x_ds=float(np.sqrt(rho_z_ds)), rho_x_ls3=float(np.sqrt(rho_z_ls3)),
                     tail_at_lam=float(ce["tail"]))
# where the sup norm sits at the last orders, and the c0 there
Yl = np.abs(Us[0][KC - 20:]).max(axis=0)
jstar = int(Yl.argmax())
res["centre"]["theta_index_of_largest_terms"] = jstar
res["centre"]["c0_there"] = float(c0[jstar])
res["centre"]["strip_pred_at_that_theta"] = float(beta * c0[jstar] / om)
say("centre: lam %.3e  rho_z DS %.4e LS3 %.4e (windows: %.3e..%.3e)  -> x_c DS %.5f LS3 %.5f ; largest terms at theta index %d (c0 %.4g)"
    % (lam, rho_z_ds, rho_z_ls3, min(spread), max(spread), np.sqrt(rho_z_ds), np.sqrt(rho_z_ls3), jstar, c0[jstar]))
# measured: terms at 0.7 and 1.4 of the radius
for fac in (0.7, 1.4):
    mx, last = L.term_profile(Us[0], fac * rho_z_ds / lam)
    res["centre"]["terms_at_%.1f_rho" % fac] = dict(max_term=mx, last_term=last)
say("  measured: U terms at 0.7 rho: max %.2e last %.2e ; at 1.4 rho: max %.2e last %.2e" % (
    res["centre"]["terms_at_0.7_rho"]["max_term"], res["centre"]["terms_at_0.7_rho"]["last_term"],
    res["centre"]["terms_at_1.4_rho"]["max_term"], res["centre"]["terms_at_1.4_rho"]["last_term"]))

# planted control: the sums at hp's nodes against the node fields
rows = []
for nd in S["nodes"]:
    x = nd["x"]
    t = x * x / lam
    if x > 3.0 * res["centre"]["rho_x_ds"]:
        continue
    nf = L.node_fields(nd)
    sums = {nm: L.eval_series(Y, t) for nm, Y in fields.items()}
    mxt, lastt = L.term_profile(Us[0], t)
    rows.append(dict(x=x, x_over_rho=x / res["centre"]["rho_x_ds"], err={nm: L.rel_err(sums[nm], nf[nm]) for nm in "UVcX"}, max_term=mxt,
                     last_term=lastt))
res["centre"]["nodes"] = rows
for r in rows:
    say("   centre at node x %.6f (x/rho %.2f): rel err U %.2e V %.2e c %.2e X %.2e ; last term %.1e" % (
        r["x"], r["x_over_rho"], r["err"]["U"], r["err"]["V"], r["err"]["c"], r["err"]["X"], r["last_term"]))
say("   [%.1f s]" % (time.time() - t0))


# ---------------------------------------------------------------- horizon
def horizon_run(Q0, label, ks):
    fh = FactoredS(D, M, ks=25, zK=0.5, mutate=mut)
    with np.errstate(all="ignore"):
        ho = fh.horizon(Q0, om)
    Nu = L.supnorm(ho["series"][0])
    r = float(Nu[24] / Nu[25]) * 0.5 if np.all(np.isfinite(Nu[20:26])) and Nu[25] > 0 else 0.1
    wK = float(min(0.5, max(r, 1e-6)))
    fh = FactoredS(D, M, ks=ks, zK=1.0 - wK, mutate=mut)
    ho = fh.horizon(Q0, om)
    Ys = dict(zip("UVcX", ho["series"]))
    out = {}
    for nm, Y in Ys.items():
        N = L.supnorm(Y)
        ws = L.windows(N, mutate=est_mut)
        out[nm] = dict(ds=[w["ds"] * wK for w in ws], ls3=[w["ls3"] * wK for w in ws], last=ws[1]["last"] * wK, g_ds=ws[1]["g_ds"],
                       g_ls3=ws[1]["g_ls3"], N_sample={int(k): float(N[k]) for k in (10, 40, 80, 120, 160, 200, 250, ks) if k <= ks})
    rho_w_ds = min(v["ds"][1] for v in out.values())
    rho_w_ls3 = min(v["ls3"][1] for v in out.values())
    spread = [w for v in out.values() for w in v["ds"] + v["ls3"]]
    d = dict(label=label, wK=wK, ks=ks, fields=out, rho_w_ds=rho_w_ds, rho_w_ls3=rho_w_ls3, rho_w_spread=[min(spread), max(spread)],
             a_h=ho["a_h"].tolist() if False else None, tail=float(ho["tail"]))
    Yl = np.abs(ho["series"][0][ks - 20:]).max(axis=0)
    d["theta_index_of_largest_terms"] = int(Yl.argmax())
    for fac in (0.7, 1.4):
        mx, last = L.term_profile(ho["series"][0], fac * rho_w_ds / wK)
        d["terms_at_%.1f_rho" % fac] = dict(max_term=mx, last_term=last)
    return d, ho, Ys, wK


def lowpass_odd(f, jmax):
    Mx = len(f)
    F = np.fft.rfft(np.concatenate([f, -f]))
    F[jmax + 1:] = 0.0
    return np.fft.irfft(F, n=2 * Mx)[:Mx]


hm = harmonics_odd(mh)
# the floor of m_h's spectrum: the median amplitude over the top quarter of the harmonics
floor = float(np.median(hm[3 * len(hm) // 4:]))
above = np.where(hm > 30 * floor)[0]
jclean = int(2 * (above.max() if len(above) else 0) + 1)
res["mh"] = dict(floor=floor, j_clean=jclean, amp=[float(hm[i]) for i in range(min(8, len(hm)))])
say("m_h: odd-harmonic amplitudes j=1..15: %s ; floor (median of top quarter) %.1e ; clean data = harmonics up to j = %d"
    % (" ".join("%.1e" % v for v in hm[:8]), floor, jclean))
res["horizon"] = {}
hos = {}
for label, Q0 in (("raw", 2 * mh), ("clean", 2 * lowpass_odd(mh, jclean))):
    d, ho, Ys, wK = horizon_run(Q0, label, KS)
    res["horizon"][label] = d
    hos[label] = (ho, Ys, wK)
    say("horizon[%s]: wK %.3e  rho_w DS %.4e LS3 %.4e (windows %.3e..%.3e) -> lower edge x = sqrt(1 - rho_w) = %s ; a_h (form S) range %.4f..%.4f"
        % (label, wK, d["rho_w_ds"], d["rho_w_ls3"], d["rho_w_spread"][0], d["rho_w_spread"][1],
           ("%.4f" % np.sqrt(1 - d["rho_w_ds"])) if d["rho_w_ds"] < 1 else "none (rho_w >= 1)", ho["a_h"].min(), ho["a_h"].max()))
    say("   measured: U terms at 0.7 rho: max %.2e last %.2e ; at 1.4 rho: max %.2e last %.2e" % (
        d["terms_at_0.7_rho"]["max_term"], d["terms_at_0.7_rho"]["last_term"], d["terms_at_1.4_rho"]["max_term"], d["terms_at_1.4_rho"]["last_term"]))
    if label == "raw":
        rows = []
        for nd in S["nodes"]:
            x = nd["x"]
            w = 1 - x * x
            if w > 0.97 * max(d["rho_w_ds"], 0) * 1.6 and w > 1.2 * d["rho_w_ds"] and nd is not S["nodes"][-1]:
                pass
            nf = L.node_fields(nd)
            s = w / wK
            sums = {nm: L.eval_series(Y, s) for nm, Y in Ys.items()}
            mxt, lastt = L.term_profile(ho["series"][0], s)
            rows.append(dict(x=x, w=w, w_over_rho=w / d["rho_w_ds"], err={nm: L.rel_err(sums[nm], nf[nm]) for nm in "UVcX"}, last_term=lastt, max_term=mxt))
        res["horizon"]["raw"]["nodes"] = rows
        for r in rows:
            if r["w_over_rho"] < 1.3:
                say("   horizon at node x %.6f (w/rho %.2f): rel err U %.2e V %.2e c %.2e X %.2e ; last term %.1e" % (
                    r["x"], r["w_over_rho"], r["err"]["U"], r["err"]["V"], r["err"]["c"], r["err"]["X"], r["last_term"]))
        # form S's horizon a_h against hp's
        res["horizon"]["raw"]["ah_rel_diff_vs_state"] = float(np.max(np.abs(ho["a_h"] - S["ah"])) / np.max(np.abs(S["ah"] - 1)))
        say("   a_h from the slaving at the SSH vs hp's a_h, relative to a_h - 1: %.2e" % res["horizon"]["raw"]["ah_rel_diff_vs_state"])

# ---------------------------------------------------------------- overlap
rz = res["centre"]["rho_z_ds"]
verd = {}
for label in ("raw", "clean"):
    d = res["horizon"][label]
    rw = d["rho_w_ds"]
    low = float(np.sqrt(max(0.0, 1 - rw))) if rw < 1 else 0.0
    verd[label] = dict(x_c=float(np.sqrt(rz)), x_h_low=low, margin_x=float(np.sqrt(rz)) - low, margin_z=rz - (1 - rw), overlap=bool(rz + rw > 1))
res["overlap"] = verd
say("overlap: centre converges for x < %.5f; horizon[raw] for x > %.5f (margin %.4f), horizon[clean] for x > %.5f (margin %.4f)" % (
    verd["raw"]["x_c"], verd["raw"]["x_h_low"], verd["raw"]["margin_x"], verd["clean"]["x_h_low"], verd["clean"]["margin_x"]))
res["seconds"] = time.time() - t0
json.dump(res, open(outp, "w"), indent=1)
say("[%.1f s total] wrote %s" % (res["seconds"], outp))
