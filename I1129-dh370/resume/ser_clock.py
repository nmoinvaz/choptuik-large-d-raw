"""#1129, option (a)'s reference on dh370: the horizon series of ampl.py run (profile_s.profile, mobius_mp at
wip/large-d-inner 326ed1a9) to order K at PREC bits, with an order clock and a stop rule inside the run (raw README of
I1129-dh370, written before the run).
    ser_clock.py run STATE.npz MOBT K PREC OUT [--hmob=2] [--at=1450] [--pt=1299] [--every=50] [--limit_h=12]
                 [--ref_hash=REF.json] [--lsq_lo=300]
    ser_clock.py hash NPZ K1,K2,... --json=OUT        (per-field sha256 of orders 0..K of a saved series)
run: MOBT holds the clocked copy of mobius_mp.py (one call per order, which reads the finished orders). The clock logs
the time since the process started every EVERY orders and at orders PT and AT. At order AT:
  - forecast: T(k) = a k + b k^2 on the horizon's own clock, from the two points PT and AT, and by least squares over the
    clock points k >= LSQ_LO; the forecast of the whole run is the start-up time + the larger T(K) + the string time
    (measured at AT, scaled by (K + 1)/(AT + 1)). If it passes LIMIT_H hours, the run stops and writes orders 0..AT.
  - compare: the per-field sha256 of orders 0..AT (mp.nstr at the run's dps, as ampl.py saves them) against REF.json
    (made by the hash mode on the reference file), one line in the log; control: one digit changed at order AT in U
    must change U's hash.
OUT_<field>.npz per field (U, V, X, c, G; each under 90 MB at K 1899), each with prec, dps, K, a, D, Delta.
    ser_clock.py resume STATE.npz MOBT_R K PREC OUT --from=PREFIX [--hmob=2] [--every=50] [--mutate=F:K:TH:POS]
resume: reads PREFIX_<field>.npz (orders 0..k0 as 782-digit strings, a stopped run's output), rebuilds the state after
order k0 (MOBT_R's mobius_mp.resume_state) and goes on to order K, with the order clock every EVERY orders; writes
OUT_<field>.npz with orders 0..K (orders 0..k0 the stored strings) and OUT.json. --mutate changes the POS-th significant
digit of field F, order K, theta index TH of the stored strings before the rebuild (the control of the resume test)."""
import hashlib
import json
import os
import resource
import sys
import time

import numpy as np
import mpmath as mp

FIELDS = ("U", "V", "X", "c", "G")
T_START = time.time()


def opt(name, default=None):
    v = [x.split("=", 1)[1] for x in sys.argv if x.startswith("--" + name + "=")]
    return v[0] if v else default


def utc():
    return time.strftime("%Y-%m-%d %H:%M:%S", time.gmtime())


def field_hash(rows):
    """sha256 of the strings of orders 0..K, one line per order, values comma-separated."""
    h = hashlib.sha256()
    for row in rows:
        h.update((",".join(str(x) for x in row) + "\n").encode())
    return h.hexdigest()


def rss_gb():
    r = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    return r / 2 ** 30 if sys.platform == "darwin" else r / 2 ** 20


class ClockStop(Exception):
    def __init__(self, k, strs):
        super().__init__(f"stop at order {k}")
        self.k, self.strs = k, strs


def hash_mode(argv):
    path, Ks = argv[0], [int(x) for x in argv[1].split(",")]
    z = np.load(path)
    out = {"src": os.path.basename(path), "dps": int(z["dps"]), "prec": int(z["prec"]), "K_file": int(z["K"]), "hash": {}}
    for K in Ks:
        assert K <= int(z["K"]), (K, int(z["K"]))
        out["hash"][str(K)] = {f: field_hash(z[f][:K + 1]) for f in FIELDS}
        print(f"{path}: orders 0..{K}: " + ", ".join(f"{f} {out['hash'][str(K)][f][:12]}" for f in FIELDS), flush=True)
    json.dump(out, open(opt("json"), "w"), indent=1)
    return 0


def run(argv):
    path, mobt, K, prec, out = argv[0], argv[1], int(argv[2]), int(argv[3]), argv[4]
    at, pt, every = int(opt("at", "1450")), int(opt("pt", "1299")), int(opt("every", "50"))
    limit = float(opt("limit_h", "12")) * 3600
    lsq_lo = int(opt("lsq_lo", "300"))
    assert lsq_lo <= pt < at <= K, (lsq_lo, pt, at, K)
    ref = json.load(open(opt("ref_hash"))) if opt("ref_hash") else None
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    sys.path.insert(0, mobt)
    import mobius_mp
    assert hasattr(mobius_mp, "CLOCK"), "MOBT must hold the clocked mobius_mp.py"
    from profile_s import profile
    from mpmath.libmp import dps_to_prec
    dps = max(d for d in range(1, prec) if dps_to_prec(d) <= prec)
    assert dps_to_prec(dps) == prec, "no dps gives %d bits exactly" % prec
    print(f"ser_clock run start {utc()}: {path} K {K} prec {prec} (dps {dps}); clock every {every} and at {pt}, {at}; "
          f"stop if the forecast passes {limit / 3600:g} h; mpmath {mp.__version__} backend {mp.libmp.BACKEND}; "
          f"python {sys.version.split()[0]}; numpy {np.__version__}", flush=True)
    st = {"t_h0": None, "pts": {}}

    def clock(k, U, V, X, c, G):
        now = time.time()
        if st["t_h0"] is None:  # the horizon's clock starts at the end of order 0, so T(0) = 0
            st["t_h0"] = now
        if not (k % every == 0 or k in (pt, at)):
            return
        th = now - st["t_h0"]
        st["pts"][k] = th
        print(f"  order {k}: {th:.0f} s on the horizon's clock, {now - T_START:.0f} s since start; "
              f"max RSS {rss_gb():.2f} GB; {utc()}", flush=True)
        if k != at:
            return
        # compare first, so that the stop case writes the strings it compared
        t1 = time.time()
        arrs = {"U": U, "V": V, "X": X, "c": c, "G": G}
        strs = {f: np.array([[mp.nstr(v, dps, strip_zeros=False) for v in arrs[f][j]] for j in range(at + 1)])
                for f in FIELDS}
        tstr = time.time() - t1
        hs = {f: field_hash(strs[f]) for f in FIELDS}
        if ref is not None and str(at) in ref["hash"]:
            rh = ref["hash"][str(at)]
            eq = {f: hs[f] == rh[f] for f in FIELDS}
            mut = strs["U"][at].copy()
            s0 = mut[0]
            j = max(q for q in range(len(s0)) if s0[q].isdigit() and ("e" not in s0 or q < s0.index("e")))
            mut[0] = s0[:j] + str((int(s0[j]) + 1) % 10) + s0[j + 1:]
            mrows = list(strs["U"][:at]) + [mut]
            fired = field_hash(mrows) != rh["U"]
            print(f"compare: orders 0..{at} against {ref['src']} (dps {ref['dps']}): "
                  + ", ".join(f"{f} {'equal' if eq[f] else 'DIFFERS'}" for f in FIELDS)
                  + f"; bit for bit: {'yes' if all(eq.values()) else 'NO'}; control (one digit changed at order {at} in U):"
                  f" {'fired (hash differs)' if fired else 'DID NOT FIRE'}", flush=True)
            st["compare"] = {"equal": eq, "control_fired": fired}
        else:
            print(f"compare: no reference hash for order {at}", flush=True)
        # forecast
        k1, k2 = pt, at
        t1_, t2_ = st["pts"][k1], st["pts"][k2]
        det = k1 * k2 ** 2 - k2 * k1 ** 2
        a2 = (t1_ * k2 ** 2 - t2_ * k1 ** 2) / det
        b2 = (k1 * t2_ - k2 * t1_) / det
        ks = np.array([k for k in sorted(st["pts"]) if k >= lsq_lo], dtype=float)
        ts = np.array([st["pts"][int(k)] for k in ks])
        (al, bl), *_ = np.linalg.lstsq(np.stack([ks, ks ** 2], 1), ts, rcond=None)
        start = st["t_h0"] - T_START
        sK = tstr * (K + 1) / (at + 1)
        f2 = start + a2 * K + b2 * K ** 2 + sK
        fl = start + al * K + bl * K ** 2 + sK
        fc = max(f2, fl)
        print(f"forecast for K {K}: two points ({k1}, {k2}): a {a2:.3f} s, b {b2:.5f} s, {f2:.0f} s; least squares over "
              f"{len(ks)} clock points k >= {lsq_lo}: a {al:.3f} s, b {bl:.5f} s, {fl:.0f} s; start-up {start:.0f} s, strings "
              f"{tstr:.0f} s at {at} ({sK:.0f} s at K); the larger, {fc / 3600:.2f} h from start, against "
              f"{limit / 3600:g} h: {'STOP, writing orders 0..' + str(at) if fc > limit else 'continue'}; {utc()}",
              flush=True)
        st["forecast"] = {"two_point": f2, "lsq": fl, "used": fc}
        if fc > limit:
            raise ClockStop(at, strs)

    mobius_mp.CLOCK = clock
    t0 = time.time()
    try:
        mt, a, ln, sec, Dl, coef = profile(path, mobt, K, dps, float(opt("hmob")) if opt("hmob") else None, "0",
                                           "exact", "exact")
        Kw, stopped = K, False
    except ClockStop as e:
        from profile_s import load_state
        mt, _, Dl = load_state(path)
        a = float(opt("hmob")) if opt("hmob") else float(mt.get("hmob", 0.0))
        coef, Kw, stopped, sec = e.strs, e.k, True, time.time() - t0
        Dl = float(mp.mpf(Dl))
    assert mp.mp.prec == prec, mp.mp.prec
    print(f"series to K {Kw}{' (stopped by the forecast)' if stopped else ''}: {sec:.0f} s; {time.time() - T_START:.0f} s "
          f"since start; max RSS {rss_gb():.2f} GB; {utc()}", flush=True)
    if not stopped and ref is not None and str(at) in ref["hash"]:
        eq = {f: field_hash(coef[f][:at + 1]) == ref["hash"][str(at)][f] for f in FIELDS}
        print(f"compare (the strings written): orders 0..{at}: bit for bit {'yes' if all(eq.values()) else 'NO'}",
              flush=True)
    for f in FIELDS:
        np.savez_compressed(f"{out}_{f}.npz", **{f: np.asarray(coef[f])}, prec=mp.mp.prec, dps=dps, K=Kw, a=a,
                            D=mt["D"], Delta=str(Dl))
        print(f"  wrote {out}_{f}.npz ({os.path.getsize(out + '_' + f + '.npz') / 2 ** 20:.1f} MiB)", flush=True)
    json.dump({"K": K, "K_written": Kw, "stopped": stopped, "prec": prec, "dps": dps, "clock": st["pts"],
               "start_up": (st["t_h0"] or t0) - T_START, "forecast": st.get("forecast"), "compare": st.get("compare"),
               "seconds": time.time() - T_START}, open(out + ".json", "w"), indent=1)
    print(f"ser_clock run end {utc()}; rc 0", flush=True)
    return 0


def mutate_digit(sv, pos):
    """sv with its POS-th significant digit raised by 1 mod 10"""
    digs = [q for q in range(len(sv)) if sv[q].isdigit() and ("e" not in sv or q < sv.index("e"))]
    nz = [q for q in digs if sv[q] != "0"]
    q = [d for d in digs if d >= nz[0]][pos - 1]
    return sv[:q] + str((int(sv[q]) + 1) % 10) + sv[q + 1:]


def resume(argv):
    path, mobt, K, prec, out = argv[0], argv[1], int(argv[2]), int(argv[3]), argv[4]
    every, prefix = int(opt("every", "50")), opt("from")
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    sys.path.insert(0, mobt)
    import mobius_mp
    assert hasattr(mobius_mp, "CLOCK") and hasattr(mobius_mp, "RESUME"), "MOBT_R must hold the resumable mobius_mp.py"
    from profile_s import profile
    from mpmath.libmp import dps_to_prec
    dps = max(d for d in range(1, prec) if dps_to_prec(d) <= prec)
    assert dps_to_prec(dps) == prec, "no dps gives %d bits exactly" % prec
    pre, meta = {}, None
    for f in FIELDS:
        z = np.load(f"{prefix}_{f}.npz")
        pre[f] = z[f]
        m = {k: str(z[k]) for k in ("prec", "dps", "K", "a", "D", "Delta")}
        assert meta is None or m == meta, (f, m, meta)
        meta = m
    k0 = int(meta["K"])
    assert int(meta["prec"]) == prec and int(meta["dps"]) == dps and k0 < K, (meta, prec, dps, K)
    assert all(pre[f].shape[0] == k0 + 1 for f in FIELDS), {f: pre[f].shape for f in FIELDS}
    used = {f: pre[f].copy() for f in FIELDS}
    mut = opt("mutate")
    if mut:
        mf, mk, mth, mpos = mut.split(":")
        mk, mth, mpos = int(mk), int(mth), int(mpos)
        used[mf][mk, mth] = mutate_digit(str(pre[mf][mk, mth]), mpos)
        print(f"mutate: {mf} order {mk} theta {mth}, significant digit {mpos}: {str(pre[mf][mk, mth])[:mpos + 8]}... -> "
              f"{str(used[mf][mk, mth])[:mpos + 8]}...", flush=True)
    print(f"ser_clock resume start {utc()}: {path} from {prefix} (orders 0..{k0}, D {meta['D']}, a {meta['a']}, Delta "
          f"{meta['Delta'][:30]}...) to K {K} at prec {prec} (dps {dps}); clock every {every}; mpmath {mp.__version__} "
          f"backend {mp.libmp.BACKEND}; python {sys.version.split()[0]}; numpy {np.__version__}", flush=True)
    st = {"t_h0": None, "pts": {}}

    def clock(k, U, V, X, c, G):
        now = time.time()
        if st["t_h0"] is None:
            st["t_h0"] = now
            st["first"] = now - T_START
            print(f"  rebuild of orders 0..{k0} and order {k}: {now - T_START:.0f} s since start; {utc()}", flush=True)
        if k % every == 0 or k == K:
            st["pts"][k] = now - T_START
            print(f"  order {k}: {now - T_START:.0f} s since start; max RSS {rss_gb():.2f} GB; {utc()}", flush=True)

    mobius_mp.CLOCK = clock
    mobius_mp.RESUME = (k0, used)
    mt, a, ln, sec, Dl, coef = profile(path, mobt, K, dps, float(opt("hmob")) if opt("hmob") else None, "0",
                                       "exact", "exact")
    assert mp.mp.prec == prec, mp.mp.prec
    assert str(Dl) == str(float(mp.mpf(meta["Delta"]))) or abs(Dl - float(mp.mpf(meta["Delta"]))) < 1e-15, (Dl, meta)
    assert float(a) == float(meta["a"]) and float(mt["D"]) == float(meta["D"]), (a, mt["D"], meta)
    nd = {f: int(np.sum(np.asarray(coef[f][:k0 + 1]) != used[f])) for f in FIELDS}
    print(f"series to K {K}: {time.time() - T_START:.0f} s since start; max RSS {rss_gb():.2f} GB; orders 0..{k0} read "
          f"back as written (string round trip): " + ", ".join(f"{f} {nd[f]} differ" for f in FIELDS) + f"; {utc()}",
          flush=True)
    for f in FIELDS:
        arr = np.asarray(coef[f])
        if nd[f]:
            arr = np.concatenate([used[f], arr[k0 + 1:]])
        np.savez_compressed(f"{out}_{f}.npz", **{f: arr}, prec=mp.mp.prec, dps=dps, K=K, a=a, D=mt["D"],
                            Delta=meta["Delta"])
        print(f"  wrote {out}_{f}.npz ({os.path.getsize(out + '_' + f + '.npz') / 2 ** 20:.1f} MiB)", flush=True)
    json.dump({"K": K, "k0": k0, "from": prefix, "mutate": mut, "prec": prec, "dps": dps, "clock": st["pts"],
               "rebuild_and_first_order": st.get("first"), "roundtrip_differ": nd, "seconds": time.time() - T_START},
              open(out + ".json", "w"), indent=1)
    print(f"ser_clock resume end {utc()}; rc 0", flush=True)
    return 0


if __name__ == "__main__":
    mode = sys.argv[1]
    pos = [x for x in sys.argv[2:] if not x.startswith("--")]
    sys.exit(hash_mode(pos) if mode == "hash" else resume(pos) if mode == "resume" else run(pos))
