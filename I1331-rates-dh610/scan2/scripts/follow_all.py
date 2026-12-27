"""follow solution 2's three growing modes up in D at M 32 on polished states, then M 48 at D 14.9287 for the upper two
python3 follow_all.py [--selftest [--mutate=gap]]
Stops when the two upper lambdas come within 0.05, or a mode's overlap with its previous vector falls under 0.9, or its constraint
reaches 1e-3 or it is not found; after a stop on the upper pair one ellipse about their mean looks for a complex pair."""
import json, math, os, re, subprocess, sys
import numpy as np

GAP, OVL, CON = 0.05, 0.9, 1e-3
if "--mutate=gap" in sys.argv:
    GAP = 0.0
os.chdir("/home/nathan/Source/out-1331rates")
PY = "/home/nathan/Source/venv-1326n/bin/python"
MOD = "/home/nathan/Source/choptuik-1331rates/solver/rt/rt_shoot_modes.py"
CSV = "/home/nathan/Source/choptuik-1331rates/solver/rt/data/rt_modes.csv"
RES = "follow_all_results.csv"


def now():
    return subprocess.run(["date", "-u", "+%T"], capture_output=True, text=True).stdout.strip()


def decide(res):
    """res: {mode: dict(lam, con, overlap) or None} at one D; returns None to go on, else the reason"""
    for k, r in res.items():
        if not r:
            return f"mode {k} not found"
        if r["overlap"] < OVL:
            return f"mode {k} overlap {r['overlap']} under {OVL}"
        if r["con"] >= CON:
            return f"mode {k} constraint {r['con']:.1e} at or above {CON}"
    if res["m3"]["lam"] - res["m2"]["lam"] < GAP:
        return f"upper two within {GAP}: {res['m3']['lam'] - res['m2']['lam']:.4f}"
    return None


def selftest():
    ok = {"m1": dict(lam=1.4, con=1e-9, overlap=0.99), "m2": dict(lam=2.1, con=1e-9, overlap=0.99), "m3": dict(lam=2.7, con=1e-9, overlap=0.99)}
    cases = [(ok, None)]
    for key, patch in (("upper two", dict(m3=dict(lam=2.13, con=1e-9, overlap=0.99))), ("overlap", dict(m1=dict(lam=1.4, con=1e-9, overlap=0.8))),
                       ("constraint", dict(m2=dict(lam=2.1, con=1e-2, overlap=0.99))), ("not found", dict(m2=None))):
        cases.append(({**ok, **patch}, key))
    bad = 0
    for res, want in cases:
        got = decide(res)
        good = (got is None) if want is None else (got is not None and want in got)
        print(f"{'ok  ' if good else 'FAIL'} {want or 'go on'}: {got}")
        bad += not good
    sys.exit(1 if bad else 0)


if "--selftest" in sys.argv:
    selftest()

env = dict(os.environ, OPENBLAS_NUM_THREADS="1", OMP_NUM_THREADS="1")


def sh(cmd, **kw):
    r = subprocess.run(cmd, shell=True, env=dict(env, **kw), capture_output=True, text=True)
    return r.stdout + r.stderr


def log(*a):
    print(now(), *a, flush=True)


def state(d, m):
    return f"states/q{d}_M{m}.rts"


def maxf(path):
    return float(re.search(r"max\|F\| ([0-9.e+-]+)", sh(f"target/quick/rtshoot resid {path} 2>&1 | grep -m1 'max|F|'"))[1])


def delta(d):
    return float(re.search(r"Delta ([0-9.]+)", sh(f"target/quick/rtshoot resid {state(d, 32)} 2>&1 | grep -m1 Delta"))[1])


def vec(path):
    k, n = (int(q) for q in np.fromfile(path, "<u8", 2))
    a = np.fromfile(path, "<f8", offset=16).reshape(k, 2 + 2 * n)
    return a[0, 2:2 + n] + 1j * a[0, 2 + n:]


def overlap(a, b):
    return float(abs(np.vdot(a, b)) / (np.linalg.norm(a) * np.linalg.norm(b)))


def judge(k):
    mm = re.search(r"([+-]\d\S*) ([+-]\S+)i\s+lambda (\S+) (\S+)i\s+\|Mv\|\s*(\S+)\s+constraint (\S+)\s+angle (\S+)\s+(\w+)", k)
    return mm and dict(rate=float(mm[1]), lam=float(mm[3]), mv=float(mm[5]), con=float(mm[6]), kind=mm[8])


def guess(hist, d):
    (d1, l1), (d2, l2) = hist[-2:]
    x1, x2 = 1 / (d1 - 2), 1 / (d2 - 2)
    return l2 + (l2 - l1) * (1 / (d - 2) - x2) / (x2 - x1)


def polish(d, m, th):
    out = state(d, m)
    if m == 32:
        start = f"states/n{d}_M32.rts"
    else:
        start = f"states/g{d}_M{m}.rts"
        sh(f"target/quick/rtshoot regrid {state(d, 32)} {start} --M={m}")
    sh(f"TH={th} timeout 7000 bash solve_t.sh {start} {out} > logs/pol{d}_M{m}.log 2>&1")
    sh(f"bash polrow.sh {start} {out} {d} {m}")
    return maxf(out)


def step(mode, d, hist, prev, th):
    lam = guess(hist, float(d))
    rate = lam * delta(d) / (4 * math.pi)
    t = f"f{mode}_{d}"
    k = sh(f"TH={th} bash ell1.sh {state(d, 32)} {t} {rate:.8f} 0.012 0.012 16 2 {CSV}")
    r = judge(k)
    if not r:
        k = sh(f"TH={th} bash ell1.sh {state(d, 32)} {t} {rate:.8f} 0.03 0.03 24 3 {CSV}")
        r = judge(k)
    if r:
        r["guess"] = round(lam, 6)
        r["overlap"] = overlap(prev, vec(f"bey/r_{t}.bin"))
    return r


def record(mode, d, m, r):
    if not os.path.exists(RES):
        open(RES, "w").write("mode,D,M,rate,lambda,Mv,constraint,overlap,guess,kind\n")
    if r:
        open(RES, "a").write(f"{mode},{d},{m},{r['rate']},{r['lam']},{r['mv']},{r['con']},{r.get('overlap','')},{r.get('guess','')},{r['kind']}\n")


def main():
    from concurrent.futures import ThreadPoolExecutor
    modes = {
        "m1": dict(hist=[(12.0, 1.3643211435), (12.6413, 1.3870709881), (13.1786, 1.4057994694), (13.9241, 1.4312880014)], vec="bey/r_fn1_13.9241.bin"),
        "m2": dict(hist=[(12.0, 2.0489209411), (12.6413, 2.0654298796), (13.1786, 2.0790804031), (13.9241, 2.0980936860)], vec="bey/r_fn2_13.9241.bin"),
        "m3": dict(hist=[(12.0, 2.8108949948), (12.6413, 2.7905757069), (13.1786, 2.7722761801)], vec="bey/r_fm3_13.1786.bin"),
    }
    tag = {"m1": "n1", "m2": "n2", "m3": "m3"}
    for k in modes:
        modes[k]["prev"] = vec(modes[k]["vec"])
    log("polishing the M 32 states")
    with ThreadPoolExecutor(3) as ex:
        ds = ["14.9287", "16.2684", "18.058"]
        for d, f in zip(ds, [ex.submit(polish, d, 32, 2) for d in ds]):
            log(f"state D {d} M 32 max|F| {f.result():.2e}")
            if f.result() > 1e-20:
                log("STOP: a state above 1e-20")
                return
    last, stop = {}, None
    for d in ["13.9241"] + ds:
        todo = [k for k in modes if float(d) > modes[k]["hist"][-1][0]]
        with ThreadPoolExecutor(3) as ex:
            got = dict(zip(todo, ex.map(lambda k: step(tag[k], d, modes[k]["hist"], modes[k]["prev"], 2), todo)))
        for k, r in got.items():
            record(k, d, 32, r)
            if r:
                modes[k]["hist"].append((float(d), r["lam"]))
                modes[k]["prev"] = vec(f"bey/r_f{tag[k]}_{d}.bin")
                modes[k]["vec"] = f"bey/r_f{tag[k]}_{d}.bin"
        log("D", d, json.dumps({k: {a: (round(b, 6) if isinstance(b, float) else b) for a, b in r.items()} if r else None for k, r in got.items()}))
        res = {k: (got.get(k) or ({"lam": modes[k]["hist"][-1][1], "con": 0, "overlap": 1} if k not in got else None)) for k in modes}
        last = d
        stop = decide(res)
        if stop:
            log("STOP at D", d, stop)
            break
    if stop and "upper" in stop:
        rate = np.mean([modes[k]["hist"][-1][1] for k in ("m2", "m3")]) * delta(last) / (4 * math.pi)
        log(f"ellipse about the mean rate {rate:.5f} at D {last}")
        log(sh(f"TH=6 IM=0 bash ell1.sh {state(last, 32)} pair_{last} {rate:.8f} 0.1 0.1 24 4 {CSV}")[-1500:])
    if all(float(d) in [h[0] for h in modes[k]["hist"]] for k in ("m2", "m3") for d in ["14.9287"]):
        log("M 48 at D 14.9287")
        mx = polish("14.9287", 48, 6)
        log(f"state D 14.9287 M 48 max|F| {mx:.2e}")
        if mx < 1e-20:
            with ThreadPoolExecutor(2) as ex:
                outs = list(ex.map(lambda k: sh(f"bash m48g.sh {state('14.9287', 32)} {state('14.9287', 48)} bey/r_f{tag[k]}_14.9287.bin f{tag[k]}_14.9287_48 3"), ("m2", "m3")))
            for k, o in zip(("m2", "m3"), outs):
                r = judge(o)
                log("M 48", k, r)
                record(k, "14.9287", 48, r)
    log("FOLLOWALLDONE")


main()
