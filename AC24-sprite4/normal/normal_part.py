

# ---------------------------------------------------------------- normal form (Malomed-Pearce-Champneys, Eq. 12): collect, scan, refine
def collect(model, eps, kmax, prec, sfrac=0.25, hdiv=3.0, K=None, hmax=0.9, tmax=120.0):
    """one march from the stable manifold back along the orbit; for each of the first kmax critical points of the first
    component (v' = 0) returns (G_k, t_k, v, w) with G_k = w' there. Returns the list (shorter if tmax is reached)"""
    ctx.prec = prec
    eps = A(eps)
    if K is None:
        K = int((prec + 16) / math.log2(1 / sfrac)) + 12
    ser = model.series(eps, K)
    rho = radius_series(ser)
    s1 = arb(rho * sfrac)
    y0 = [x.mid() for x in model.start(model.at(ser, s1))]
    Ntay = int(prec * 0.62) + 50
    t = arb(0)
    out = []
    while float(t) < tmax and len(out) < kmax:
        cs = model.taylor(y0, eps, Ntay)
        wv = float(y0[2])
        om = math.sqrt(max(2.0 * (-1.0 - wv), 0.0)) + 1.0
        hm = min(hmax, 0.2 / om * 3.1415)
        h = step_size(cs, prec, hm, hdiv)
        p = model.crit(cs)
        if (p[0] > 0) != (horner(p, arb(h)) > 0):
            tau = find_tau(p, h, prec)
            st = model.state(cs, tau)
            out.append((model.second(cs, tau), float(t + tau), st[0], st[2]))
        y0 = [x.mid() for x in model.state(cs, arb(h))]
        t = (t + h).mid()
    return out


def eps_law(nu, c=3.27):
    return c * nu ** (-1.2)


def scan_normal(kmax, nu_lo=0.4, dnu=0.1, prec=192, nu_hi=None):
    """brackets (eps_lo, eps_hi) per k of the sign changes of G_k along eps = 3.27 nu^(-6/5)"""
    m = Normal()
    nu_hi = nu_hi or kmax + 2.0
    rows = []
    nu = nu_lo
    while nu < nu_hi:
        eps = eps_law(nu)
        g = collect(m, repr(eps), kmax, prec)
        rows.append((eps, [x[0].mid() > 0 for x in g]))
        nu += dnu
    brs = {}
    for (e1, s1), (e2, s2) in zip(rows, rows[1:]):
        for k in range(min(len(s1), len(s2))):
            if s1[k] != s2[k]:
                brs.setdefault(k + 1, []).append((e2, e1))      # eps decreasing along the scan: (lo, hi)
    return brs


def refine_normal(args):
    k, bracket, control = args
    try:
        os.nice(10)
    except Exception:
        pass
    out = {"k": k}
    for tag, extra in (("A", 0), ("B", 96)):
        prec = 192 + extra
        model = Normal(nl="1.0001" if (tag == "B" and control == "nl") else 1)
        K = 12 if (tag == "B" and control == "K") else None
        sfrac, hdiv = (0.25, 3.0) if tag == "A" else (0.15, 4.5)
        f = lambda e: collect(model, e, k, prec, sfrac=sfrac, hdiv=hdiv, K=K)[k - 1][0].mid()
        t0 = time.time()
        ctx.prec = prec
        a, b = arb(bracket[0]), arb(bracket[1])
        fa, fb = f(a), f(b)
        assert (fa > 0) != (fb > 0)
        for _ in range(8):
            ctx.prec = prec
            c = ((a + b) / 2).mid()
            fc = f(c)
            if (fc > 0) == (fa > 0):
                a, fa = c, fc
            else:
                b, fb = c, fc
        e0, f0, e1, f1 = a, fa, b, fb
        for _ in range(40):
            ctx.prec = prec
            if f1 == f0:
                break
            e2 = (e1 - f1 * (e1 - e0) / (f1 - f0)).mid()
            e0, f0 = e1, f1
            e1, f1 = e2, f(e2)
            if abs(e1 - e0) < arb(2) ** (-(prec - 60)) * abs(e1):
                break
        g = collect(model, e1, k, prec, sfrac=sfrac, hdiv=hdiv, K=K)
        out[tag] = {"eps": e1.str(60, radius=False), "G": f1.str(5, radius=False), "prec": prec, "seconds": round(time.time() - t0, 1),
                    "t_centre": g[k - 1][1], "v_centre": float(g[k - 1][2]), "w_centre": float(g[k - 1][3])}
        out[tag + "_arb"] = e1
    ctx.prec = 600
    d = out["A_arb"] - out["B_arb"]
    out["digits_agree"] = 999.0 if d == 0 else float(-(abs(d) / abs(out["A_arb"])).log() / math.log(10))
    del out["A_arb"], out["B_arb"]
    return out


def normal_driver(kmax, procs, control, outpath, ks=None, dnu=0.1):
    import concurrent.futures as cf
    import multiprocessing as mp
    import json
    t0 = time.time()
    brs = scan_normal(kmax, dnu=dnu)
    print(f"scan: {sum(len(v) for v in brs.values())} sign changes, per k: " + ", ".join(f"{k}:{len(v)}" for k, v in sorted(brs.items())) +
          f" in {time.time() - t0:.1f} s", flush=True)
    todo = [(k, v[0], control) for k, v in sorted(brs.items()) if ks is None or k in ks]
    res = []
    with cf.ProcessPoolExecutor(max_workers=procs, mp_context=mp.get_context("spawn")) as ex:
        for r in ex.map(refine_normal, todo):
            res.append(r)
            print(f"k={r['k']:3d} eps={r['B']['eps'][:48]} digits agree {r['digits_agree']:.1f} ({r['A']['seconds']}s, {r['B']['seconds']}s)", flush=True)
    json.dump({"control": control, "brackets": {str(k): v for k, v in brs.items()}, "roots": res}, open(outpath, "w"), indent=1)
    worst = min(r["digits_agree"] for r in res)
    print(f"minimum agreement {worst:.1f} digits over {len(res)} roots; total {time.time() - t0:.0f} s")
    return worst
