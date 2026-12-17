#!/usr/bin/env python3
"""m384_summary.py: the cases, bars and verdicts of the M 384 test of the h22 walk's chart dependence (#1153).

    m384_summary.py plan H [--bottom=W56]                  the case table (CASE SRC M TAG DELTA0 SHA), inputs checked
    m384_summary.py b1 JSON CASE                           B1 alone on a pilot record (the driver's stop test after a solve)
    m384_summary.py case OUT H CASE [--bottom=W56]         one case's bars, one line; exit 0 pass, 1 a bar failed, 2 missing
    m384_summary.py verdict OUT H [--plant_r=R]            the offset verdict at W19 (K384, N384; Z384, K256, N256 if present)
    m384_summary.py controls OUT H                         the controls on the real records: each must change its outcome
    m384_summary.py selftest H                             synthetic folders, cases that must pass and cases that must fail

H is the walk's folder (I1153-mm5/frontier/h22), OUT the task folder (I1153-dh610/m384). A case's files are OUT/CASE/: start/
(resample_tilted.py's start and gate record, the controls' _fail.json), the pilot.py record <tag>_D<d>_M<M>.json, its jsonl and
state .npz, planchk/{stored,own}.log (rii.py --check_only); after a replan, OUT/CASE/replan/ holds the same for tag <tag>r.

Bars, set by the Delta precision each question needs (exit 1 when one fails):
  B0  start: the gate record passes (R1-R4), the npz is the one it names (sha256); the numpy and parity controls left a
      _fail.json each with R3 failed
  B1  the solve: a pilot.py record (a solve killed at the time cap leaves none and fails) whose stop is lawful under AGENTS.md:
      tol, its floor below accept ("floor"), the floor rule ("floor_cut": a call that cut max|F| by under 10x with max|dz| <=
      1e-12), or, where cuts under 10x come with max|dz| above 1e-12 (Newton's regime, as on the 22-node M 384 junk runs,
      whose last max|dz| were 4.7e-5 to 1.2e-2), the step cap ("it_max") or pilot.py's stall rule ("stall");
      M384_B1_STRICT=1 accepts tol, floor and floor_cut only. Then max|F| <= 1e-10, and the last taken step's |dDelta| <=
      1e-9 for B384, 5e-11 for every other case. The last step is the jsonl's last row: a Newton row's dDelta divided by its
      line-search factor lam (the full step's change); a chord row records only the last chord's max|dz| (pilot.py
      chord_after), which bounds that chord's |dDelta| and is used in its place. stop_lam, gate and errors fail.
  B2  plan: own-plan |F| <= 10x the record's final |F| (the plan's error does not dominate), and stored-plan |F| within 10x
      of the record's (rii.py --check_only)
  B3  chart: the solved state's h and h' bit for bit the start's, its plan the start's (after a replan: every segment but the
      valley's), the same nodes and M
  Z   null (Z384, the kept chart from the same resample with Delta0 the new chart's M 320 Delta): |Delta(Z384) - Delta(K384)|
      <= 2e-10; the value measures d384's precision
Verdict at W19 (K384 and N384 passing), d(M) = Delta(new chart, M) - Delta(kept chart, M), d320 from the M 320 records:
  TRUNCATION  |d384| <= 0.5 |d320| and each chart's |Delta(384) - Delta(320)| >= |d320|
  CHART       |d384 - d320| <= 0.1 |d320| (a dependence on the chart that M does not remove)
  BETWEEN     otherwise: M 256 on both charts (K256, N256), then with r1 = d320/d256, r2 = d384/d320:
              TRUNCATION if 0 < r1 <= 0.9 and 0 < r2 <= 0.9; CHART if |d256 - d320| and |d384 - d320| are both <= 0.1 |d320|;
              else UNRESOLVED. Aitken's extrapolate of d(M) is printed, information only.
Controls (controls): on every passing case, |dDelta| x 100 must fail B1, own-plan |F| x 100 must fail B2, one ulp of h must
fail B3. Where x 100 cannot fail (the measured value is more than 100x inside its bar) the control puts the value at 100x
the bar instead and says so. With Z384: a planted Delta(Z384) = Delta(K384) + 3e-10 must fail the null. With K384 and N384:
Delta(N384) planted at Delta(K384) + r d320 must give CHART for r = 1, BETWEEN for r = 0.75, and for r = 0 TRUNCATION when
both M changes are at least |d320|, else BETWEEN.
Reported, not bars: each case's Delta(M) - Delta(320) (the walk's M error at W19 and at W56), start |F|, calls; the
centre-slope spectrum (solver/lowD_spectrum.py --fit=21:63, as solver/lowD_endgame.py reads it) of the M 320 source and of
the solved state, from CASE/spectrum.jsonl: |F_1| and beta/sqrt(D - 3) for both and their changes ("spectrum not read" when
the file is missing or unreadable; it never fails a case).
"""
import glob
import hashlib
import json
import os
import re
import sys
import tempfile
from decimal import Decimal, getcontext

import numpy as np

getcontext().prec = 60
F_SANITY, OWN_FACTOR, STORED_FACTOR, NULL_BAR = 1e-10, 10.0, 10.0, Decimal("2e-10")
DD_BAR = {"B384": 1e-9}  # |dDelta| of the last taken step; every other case 5e-11
DD_DEFAULT = 5e-11
STOP_OK = ("tol", "floor", "floor_cut") if os.environ.get("M384_B1_STRICT") == "1" else ("tol", "floor", "floor_cut", "it_max", "stall")
ORDER = ("B384", "K384", "N384", "Z384", "K256", "N256")
PINNED = {  # sha256 of the M 320 states the cases start from (raw origin/main 7cd233e4, 2026-12-17)
    "W19/nh3103125h22w_D3.010312_M320.npz": "9f7a0b4ffc2740d9ef591300efb57a4dc778542a5a80607fed37b4ae9f191b76",
    "W19_newchart/nh3103125h22w_D3.010312_M320.npz": "07ae0e852aa8834b74b3be4cd6d8b0ad1b78e678f8ca9d2482db39b8ab830d2b",
    "W56/nh30915625h22w_D3.009156_M320.npz": "9f89997b149651f8df8cefa83634053b88de18655c3d93f5ccd6c1f10e73d54f",
}
# CASE: (source folder, M, tag, Delta0 from) ; Z384 starts on the kept chart with the new chart's M 320 Delta
# M384_MHI and M384_MLO replace 384 and 256 for the stub test's small planted states (file names then carry those M)
MHI, MLO = int(os.environ.get("M384_MHI", 384)), int(os.environ.get("M384_MLO", 256))
CASES = {"B384": ("BOTTOM", MHI, "k384b", None), "K384": ("W19", MHI, "k384w19", None),
         "N384": ("W19_newchart", MHI, "n384w19", None), "Z384": ("W19", MHI, "z384w19", "W19_newchart"),
         "K256": ("W19", MLO, "k256w19", None), "N256": ("W19_newchart", MLO, "n256w19", None)}
PIN = os.environ.get("M384_PIN", "1") != "0"  # 0: the stub test's planted states, which have other hashes


def sha(path):
    with open(path, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


def src_npz(H, folder):
    got = [p for p in glob.glob(os.path.join(H, folder, "nh*_M320.npz")) if "ckpt" not in p and not p.endswith("_fail.npz")]
    return got[0] if len(got) == 1 else None


def load(path):
    d = np.load(path)
    return np.asarray(d["zh"]), np.asarray(d["zl"]), json.loads(str(d["meta"]))


def delta(rec):
    return Decimal(rec["Delta_str"])


def fmt(x, f=".2e"):
    return "-" if x is None else format(x, f)


def table(H, bottom):
    rows = []
    for case, (folder, M, tag, d0) in CASES.items():
        folder = bottom if folder == "BOTTOM" else folder
        tag = tag + bottom.lower() if case == "B384" else tag
        p = src_npz(H, folder)
        d0s = None
        if d0:
            q = src_npz(H, d0)
            d0s = json.load(open(q[:-4] + ".json"))["Delta_str"] if q else None
        rel = os.path.relpath(p, H) if p else None
        rows.append(dict(case=case, src=p, rel=rel, M=M, tag=tag, delta0=d0s, json=p[:-4] + ".json" if p else None,
                         pinned=PINNED.get(rel) if PIN else None, sha=sha(p) if p else None))
    return rows


def row_of(H, case, bottom):
    return next(r for r in table(H, bottom) if r["case"] == case)


def pc_value(path, kind):
    try:
        m = re.search(rf"plan {kind}; \|F\| ([0-9.]+e[+-][0-9]+)", open(path).read())
    except OSError:
        return None
    return float(m.group(1)) if m else None


def find_record(d, tag, M):
    js = glob.glob(os.path.join(d, f"{tag}_D*_M{M}.json"))
    return js[0] if len(js) == 1 else None


def last_step(jsonl):
    """(|dDelta| or its bound, what it is) of the last row of a pilot.py jsonl, or (None, why)"""
    try:
        rows = [json.loads(x) for x in open(jsonl) if x.strip()]
    except OSError:
        return None, "no jsonl"
    if not rows:
        return None, "empty jsonl"
    r = rows[-1]
    if r.get("dDelta") is not None:
        lam = float(r.get("lam") or 1.0)
        return abs(float(r["dDelta"])) / lam, f"|dDelta|{'' if lam == 1 else f'/lam ({lam:g})'} of Newton call {r.get('it')}"
    if r.get("chords") and r.get("dz") is not None:
        return float(r["dz"]), f"max|dz| of the last of {r['chords']} chords, row {r.get('it')} (bounds |dDelta|)"
    return None, f"row {r.get('it')} records no step"


def spectrum(d, M):
    """the case's spectrum text: |F_1| and beta/sqrt(D - 3) of the M 320 source and of the solved state (CASE/spectrum.jsonl)"""
    try:
        rows = [json.loads(x) for x in open(os.path.join(d, "spectrum.jsonl")) if x.strip()]
        a = next(r for r in rows if int(r["res"]) == 320)
        b = next(r for r in rows[::-1] if int(r["res"]) == M)
        q = [r["beta"] / (r["D"] - 3) ** 0.5 for r in (a, b)]
        return (f"spectrum k {a['fit'][0]}-{a['fit'][1]}: |F1| {a['F1']:.6f} -> {b['F1']:.6f} ({b['F1'] - a['F1']:+.3e}), "
                f"beta/sqrt(D-3) {q[0]:.6f} -> {q[1]:.6f} ({q[1] - q[0]:+.3e}) (M 320 -> {M})")
    except Exception as e:  # report-only
        return f"spectrum not read ({type(e).__name__})"


def dd_bar(case):
    return DD_BAR.get(case, DD_DEFAULT)


def b1(rec, jsonl, case, M, mutate=""):
    """(ok, text, |dDelta|, what)"""
    F = float(rec.get("F", float("nan")))
    dd, what = last_step(jsonl)
    bar, note = dd_bar(case), ""
    if mutate == "dD" and dd is not None:
        dd, note = (dd * 100, " (control x100)") if dd * 100 > bar else (100 * bar, " (control: x100 cannot fail, set to 100x the bar)")
    ok = rec.get("reason") in STOP_OK and F <= F_SANITY and dd is not None and dd <= bar and int(rec.get("M", 0)) == M
    return ok, (f"reason {rec.get('reason')}, |F| {F:.3e} (bar {F_SANITY:g}), last step {fmt(dd, '.2e')}{note} (bar {bar:g}; "
                f"{what})"), dd, what


def judge_case(OUT, H, case, bottom="W56", mutate=""):
    """the bars of one case: dict with ok, missing, bars {B0..B3: (ok, text)}, line"""
    r = row_of(H, case, bottom)
    d = os.path.join(OUT, case)
    M, tag = r["M"], r["tag"]
    res = dict(case=case, M=M, missing=None, bars={})
    sj = os.path.join(d, "start", f"{tag}s_M{M}.json")
    jr = find_record(d, tag, M)
    if not os.path.exists(sj) or jr is None:
        res.update(ok=False, missing="start record" if not os.path.exists(sj) else "pilot record",
                   line=f"CASE {case} MISSING {'start' if not os.path.exists(sj) else 'pilot'} record in {d}")
        return res
    rp = os.path.join(d, "replan")
    jrr = find_record(rp, tag + "r", M) if os.path.isdir(rp) else None
    replanned = jrr is not None
    final = jrr if replanned else jr
    qdir = os.path.join(rp if replanned else d, "planchk")
    rec = json.load(open(final))
    first = json.load(open(jr))
    # B0
    g = json.load(open(sj))
    snpz = sj[:-5] + ".npz"
    ok0 = bool(g.get("ok")) and os.path.exists(snpz) and g.get("out_sha256") == sha(snpz) and g.get("source_sha256") == r["sha"]
    ctl = []
    for c in ("numpy", "parity"):
        p = os.path.join(d, "start", f"ctl_{c}_fail.json")
        ctl.append(os.path.exists(p) and not json.load(open(p))["gates"]["R3"]["ok"])
    ok0 = ok0 and all(ctl)
    res["bars"]["B0"] = (ok0, f"start gates {'pass' if g.get('ok') else 'FAIL'}, controls numpy {'fired' if ctl[0] else 'NOT fired'} "
                              f"parity {'fired' if ctl[1] else 'NOT fired'}")
    # B1
    ok1, t1, dd, what = b1(rec, final[:-5] + ".jsonl", case, M, mutate)
    F = float(rec.get("F", float("nan")))
    res["bars"]["B1"] = (ok1, t1)
    # B2
    own = pc_value(os.path.join(qdir, "own.log"), "own")
    st = pc_value(os.path.join(qdir, "stored.log"), "stored")
    note = ""
    if own is not None and mutate == "own":
        own, note = (own * 100, " (control x100)") if own * 100 > OWN_FACTOR * F else (100 * OWN_FACTOR * F, " (control: x100 cannot fail, set to 100x the bar)")
    ratio = st / F if (st is not None and F > 0) else None
    ok2 = own is not None and own <= OWN_FACTOR * F and ratio is not None and 1 / STORED_FACTOR <= ratio <= STORED_FACTOR
    res["bars"]["B2"] = (ok2, f"own-plan |F| {fmt(own, '.3e')}{note} (bar {OWN_FACTOR:g} x {F:.3e}), stored/record "
                              f"{fmt(ratio, '.3f')}")
    # B3
    npz = final[:-5] + ".npz"
    if not os.path.exists(npz):
        res["bars"]["B3"] = (False, "no converged state file")
    else:
        _, _, ms = load(snpz)
        _, _, mf = load(npz)
        hs = np.array(ms["h"], float)
        if mutate == "h":
            hs[0] = np.nextafter(hs[0], np.inf)
        same_h = np.array_equal(hs, np.array(mf["h"], float)) and np.array_equal(np.array(ms["hp"], float), np.array(mf["hp"], float))
        b = [list(map(float, ms["nodes"][i:i + 2])) for i in range(len(ms["nodes"]) - 1)].index([float(v) for v in ms["valley"]])
        segs_ok = len(ms["segs"]) == len(mf["segs"]) and all(
            list(a) == list(c) for i, (a, c) in enumerate(zip(ms["segs"], mf["segs"])) if not (replanned and i == b))
        ok3 = bool(same_h and segs_ok and ms["nodes"] == mf["nodes"] and int(mf["M"]) == M)
        res["bars"]["B3"] = (ok3, f"h, h' {'same' if same_h else 'DIFFER'}, plan {'same' if segs_ok else 'DIFFERS'}"
                                  f"{' (valley replanned)' if replanned else ''}")
    src = json.load(open(r["json"]))
    dM = delta(rec) - delta(src)
    res.update(ok=all(v[0] for v in res["bars"].values()), Delta=delta(rec), dM=dM, F=F, dd=dd, replanned=replanned,
               calls=rec.get("newton_calls", 0) + (first.get("newton_calls", 0) if replanned else 0), rec=final,
               F_start=first.get("F_start"), wall=rec.get("wall_s", 0) + (first.get("wall_s", 0) if replanned else 0))
    bars = " ".join(f"{k} {'pass' if v[0] else 'FAIL'}" for k, v in res["bars"].items())
    res["line"] = (f"CASE {case} {'pass' if res['ok'] else 'FAIL'} M {M} {bars}; Delta {rec['Delta_str'][:24]} "
                   f"Delta(M)-Delta(320) {float(dM):+.4e}; |F| start {fmt(res['F_start'])} end {F:.2e}; calls {res['calls']}"
                   f"{' replanned' if replanned else ''}; wall {res['wall']:.0f} s; {spectrum(d, M)}; "
                   + "; ".join(v[1] for v in res["bars"].values()))
    return res


def rule384(d320, d384, dmk, dmn):
    if abs(d384) <= Decimal("0.5") * abs(d320) and abs(dmk) >= abs(d320) and abs(dmn) >= abs(d320):
        return "TRUNCATION"
    if abs(d384 - d320) <= Decimal("0.1") * abs(d320):
        return "CHART"
    return "BETWEEN"


def rule256(d256, d320, d384):
    r1, r2 = d320 / d256 if d256 else None, d384 / d320
    if r1 is not None and 0 < r1 <= Decimal("0.9") and 0 < r2 <= Decimal("0.9"):
        return "TRUNCATION", r1, r2
    if abs(d256 - d320) <= Decimal("0.1") * abs(d320) and abs(d384 - d320) <= Decimal("0.1") * abs(d320):
        return "CHART", r1, r2
    return "UNRESOLVED", r1, r2


def null_check(OUT, H, bottom, k384, plant=None):
    """(ok or None when Z384 is absent, line)"""
    if not os.path.isdir(os.path.join(OUT, "Z384")):
        return None, "NULL not run"
    z = judge_case(OUT, H, "Z384", bottom)
    if z["missing"]:
        return False, "NULL missing: " + z["line"]
    dz = (Decimal(plant) if plant else z["Delta"] - k384)
    ok = z["ok"] and abs(dz) <= NULL_BAR
    return ok, (f"NULL {'pass' if ok else 'FAIL'}{' (control: planted)' if plant else ''}: Delta(Z384) - Delta(K384) "
                f"{float(dz):+.3e} (bar {NULL_BAR}), the measured precision of d384; {z['line']}")


def verdict(OUT, H, plant_r=None, bottom="W56"):
    """(exit code, verdict word, lines)"""
    out = []
    rs = {c: judge_case(OUT, H, c, bottom) for c in ("K384", "N384")}
    if any(r["missing"] for r in rs.values()):
        return 2, "MISSING", [r["line"] for r in rs.values()]
    if not all(r["ok"] for r in rs.values()):
        return 1, "BARS", [r["line"] for r in rs.values()]
    k320 = delta(json.load(open(row_of(H, "K384", bottom)["json"])))
    n320 = delta(json.load(open(row_of(H, "N384", bottom)["json"])))
    d320 = n320 - k320
    k384, n384 = rs["K384"]["Delta"], rs["N384"]["Delta"]
    if plant_r is not None:
        n384 = k384 + Decimal(str(plant_r)) * d320
        out.append(f"PLANTED Delta(N384) := Delta(K384) + {plant_r} d320")
    d384 = n384 - k384
    dmk, dmn = k384 - k320, n384 - n320
    word = rule384(d320, d384, dmk, dmn)
    out.append(f"d320 {float(d320):+.6e} (new - kept chart, M 320), d384 {float(d384):+.6e}, d384/d320 {float(d384 / d320):+.4f}, "
               f"|d384 - d320|/|d320| {float(abs(d384 - d320) / abs(d320)):.4f}; M change kept {float(dmk):+.4e}, new {float(dmn):+.4e}")
    code = 0
    okz, zl = null_check(OUT, H, bottom, k384)
    if okz is not None:
        out.append(zl)
        code = code if okz else 1
    if word == "BETWEEN" and all(os.path.isdir(os.path.join(OUT, c)) for c in ("K256", "N256")):
        r2 = {c: judge_case(OUT, H, c, bottom) for c in ("K256", "N256")}
        if all(r["ok"] for r in r2.values()):
            d256 = r2["N256"]["Delta"] - r2["K256"]["Delta"]
            w2, a, b = rule256(d256, d320, d384)
            den = (d384 - d320) - (d320 - d256)
            ait = d384 - (d384 - d320) ** 2 / den if den else None
            out.append(f"M256 {w2}: d256 {float(d256):+.6e}, r1 = d320/d256 {fmt(None if a is None else float(a), '+.4f')}, "
                       f"r2 = d384/d320 {float(b):+.4f}, Aitken d(inf) {fmt(None if ait is None else float(ait), '+.4e')} (information)")
            word = f"BETWEEN, M256 {w2}"
        else:
            out += [r["line"] for r in r2.values()]
            code = 1
    out.append(f"VERDICT {word}")
    return code, word, out


def controls(OUT, H, bottom="W56"):
    """on the real records, in memory, every present case that passes: B1, B2, B3 must fail under dDelta x 100, own x 100,
    one ulp of h; with Z384 the planted null 3e-10 must fail; with K384 and N384 the planted ratios give their verdicts"""
    lines, good, n = [], True, 0
    present = [c for c in ORDER if os.path.isdir(os.path.join(OUT, c))]
    for case in present:
        base = judge_case(OUT, H, case, bottom)
        if not base["ok"]:
            lines.append(f"control {case}: the case itself fails its bars, no control can show firing")
            good = False
            continue
        for mu, bar in (("dD", "B1"), ("own", "B2"), ("h", "B3")):
            r = judge_case(OUT, H, case, bottom, mutate=mu)
            fired = not r["bars"][bar][0] and not r["ok"]
            good &= fired
            n += 1
            lines.append(f"control {case} {mu}: {bar} {'fired' if fired else 'DID NOT FIRE'}; {r['bars'][bar][1]}")
    if "K384" in present and "N384" in present and judge_case(OUT, H, "K384", bottom)["ok"] and judge_case(OUT, H, "N384", bottom)["ok"]:
        k320 = delta(json.load(open(row_of(H, "K384", bottom)["json"])))
        n320 = delta(json.load(open(row_of(H, "N384", bottom)["json"])))
        d320 = n320 - k320
        k384 = judge_case(OUT, H, "K384", bottom)["Delta"]
        dmk = k384 - k320
        for rr in (1, 0.75, 0):
            dmn = k384 + Decimal(str(rr)) * d320 - n320
            want = {1: "CHART", 0.75: "BETWEEN"}.get(rr) or ("TRUNCATION" if abs(dmk) >= abs(d320) and abs(dmn) >= abs(d320) else "BETWEEN")
            _, word, _ = verdict(OUT, H, plant_r=rr, bottom=bottom)
            word = word.split(",")[0]
            ok = word == want
            good &= ok
            n += 1
            lines.append(f"control plant r {rr}: VERDICT {word} (expected {want}) {'ok' if ok else 'WRONG'}")
        if "Z384" in present:
            okz, zl = null_check(OUT, H, bottom, k384, plant="3e-10")
            fired = okz is False
            good &= fired
            n += 1
            lines.append(f"control null 3e-10: {'fired' if fired else 'DID NOT FIRE'}; {zl[:120]}")
    lines.append(f"CONTROLS {'yes' if good and n else 'no'} ({n} controls on {', '.join(present) or 'no case'})")
    return (0 if good and n else 1), lines


# ------------------------------------------------------------------ selftest
def _plant(root, H, case, bottom, delta_s, F=3e-28, own=None, reason="tol", dd=1e-15, last="newton", ctl=True, h_ulp=False,
           replan=None, lam=1.0, spec=None):
    """a case folder as the driver leaves it: start, controls, pilot record and jsonl, state, point-check logs"""
    r = row_of(H, case, bottom)
    d = os.path.join(root, case)
    os.makedirs(os.path.join(d, "start"), exist_ok=True)
    zh, zl, m = load(r["src"])
    m = dict(m, M=r["M"])
    sn = os.path.join(d, "start", f"{r['tag']}s_M{r['M']}.npz")
    np.savez(sn, zh=zh, zl=zl, meta=json.dumps(m))
    json.dump(dict(ok=True, source_sha256=r["sha"], out_sha256=sha(sn), gates={}), open(sn[:-4] + ".json", "w"))
    for c in ("numpy", "parity"):
        json.dump(dict(ok=False, gates=dict(R3=dict(ok=not ctl))), open(os.path.join(d, "start", f"ctl_{c}_fail.json"), "w"))

    def write(base, F, reason, dd, last, mf, own, ds):
        json.dump(dict(converged=reason in ("tol", "floor"), reason=reason, F=F, M=r["M"], Delta_str=ds, newton_calls=2,
                       wall_s=4000.0, F_start=3e-3), open(base + ".json", "w"))
        rows = [dict(it=0, F=3e-3, dDelta=None), dict(it=1, F=1e-6, dDelta=1e-6, dz=1e-2, lam=1.0)]
        rows.append(dict(it=2, F=F, dDelta=dd, dz=dd * 10, lam=lam) if last == "newton" else dict(it=2, F=F, chords=5, dz=dd))
        open(base + ".jsonl", "w").write("".join(json.dumps(x) + "\n" for x in rows))
        np.savez(base + ".npz", zh=zh, zl=zl, meta=json.dumps(mf))
        q = os.path.join(os.path.dirname(base), "planchk")
        os.makedirs(q, exist_ok=True)
        open(os.path.join(q, "stored.log"), "w").write(f"x plan stored; |F| {F:.3e}\n")
        open(os.path.join(q, "own.log"), "w").write(f"x plan own; |F| {(F if own is None else own):.3e}\n")

    mf = dict(m)
    if h_ulp:
        mf["h"] = list(mf["h"])
        mf["h"][3] = float(np.nextafter(mf["h"][3], np.inf))
    write(os.path.join(d, f"{r['tag']}_D3.010312_M{r['M']}"), F, reason, dd, last, mf, own, delta_s)
    if spec == "ok":
        open(os.path.join(d, "spectrum.jsonl"), "w").write(
            json.dumps(dict(res=320, D=3.0103125, F1=266.457377, beta=0.0166992, fit=[21, 63])) + "\n"
            + json.dumps(dict(res=r["M"], D=3.0103125, F1=266.5022, beta=0.0166906, fit=[21, 63])) + "\n")
    elif spec == "bad":
        open(os.path.join(d, "spectrum.jsonl"), "w").write("not json\n")
    if replan:
        q = os.path.join(d, "replan")
        os.makedirs(q, exist_ok=True)
        m2 = dict(m)
        segs = [list(g) for g in m2["segs"]]
        segs[6] = list(np.linspace(segs[6][0], segs[6][-1], len(segs[6]) + 5))
        m2["segs"] = segs
        write(os.path.join(q, f"{r['tag']}r_D3.010312_M{r['M']}"), 4e-28, "tol", 1e-16, "newton", m2, None, replan)


def selftest(H):
    """synthetic task folders on the real M 320 states of H (only their meta and Delta are read): each scenario's expected
    outcome is written here, before its run. Kind 'v' judges the verdict, 'c:CASE' one case's bars."""
    k320 = delta(json.load(open(row_of(H, "K384", "W56")["json"])))
    n320 = delta(json.load(open(row_of(H, "N384", "W56")["json"])))
    b320 = delta(json.load(open(row_of(H, "B384", "W56")["json"])))
    d320 = n320 - k320
    dm = Decimal("-1.3e-6")
    K, Ntr = str(k320 + dm), str(n320 + dm - Decimal("0.9") * d320)
    Nn = str(n320 + dm)
    B = dict(delta_s=str(b320 + Decimal("-2e-6")))
    fl = dict(F=3e-11, reason="floor_cut", dd=1e-12)  # the floor rule at the 22-node M 384 floor's |F|
    sc = [  # name, {case: kwargs}, kind, expected (verdict word or exit code)
        ("truncation", dict(B384=B, K384=dict(delta_s=K), N384=dict(delta_s=Ntr)), "v", "TRUNCATION"),
        ("chart", dict(K384=dict(delta_s=K), N384=dict(delta_s=str(k320 + dm + Decimal("1.05") * d320))), "v", "CHART"),
        ("between", dict(K384=dict(delta_s=K), N384=dict(delta_s=str(k320 + dm + Decimal("0.7") * d320))), "v", "BETWEEN"),
        ("between, M 256 truncation", dict(K384=dict(delta_s=K), N384=dict(delta_s=str(k320 + dm + Decimal("0.7") * d320)),
                                           K256=dict(delta_s=str(k320 - dm)), N256=dict(delta_s=str(k320 - dm + Decimal("1.6") * d320))),
         "v", "BETWEEN, M256 TRUNCATION"),
        ("small M change", dict(K384=dict(delta_s=str(k320 + Decimal("1e-9"))), N384=dict(delta_s=str(n320 + Decimal("1e-9") - d320))),
         "v", "BETWEEN"),
        ("floor rule at 3e-11, |dDelta| 1e-12", dict(K384=dict(delta_s=K, **fl), N384=dict(delta_s=Ntr, **fl)), "v", "TRUNCATION"),
        ("floor rule at 2e-10 (sanity bar)", dict(K384=dict(delta_s=K, F=2e-10, reason="floor_cut", dd=1e-12), N384=dict(delta_s=Ntr)), "v", 1),
        ("stall at 3e-11, |dDelta| 1e-12", dict(K384=dict(delta_s=K, F=3e-11, reason="stall", dd=1e-12), N384=dict(delta_s=Ntr)), "v", "TRUNCATION"),
        ("it_max at 3e-11, |dDelta| 7e-12", dict(K384=dict(delta_s=K, F=3e-11, reason="it_max", dd=7e-12), N384=dict(delta_s=Ntr)), "v", "TRUNCATION"),
        ("it_max at 1e-10, |dDelta| 1e-8", dict(K384=dict(delta_s=K, F=1e-10, reason="it_max", dd=1e-8), N384=dict(delta_s=Ntr)), "v", 1),
        ("stall, M384_B1_STRICT=1", dict(K384=dict(delta_s=K, F=3e-11, reason="stall", dd=1e-12), N384=dict(delta_s=Ntr)), "strict", 1),
        ("stop_lam at 3e-11", dict(K384=dict(delta_s=K, F=3e-11, reason="stop_lam", dd=1e-12), N384=dict(delta_s=Ntr)), "v", 1),
        ("damped last step, dDelta 1e-11 at lam 0.1", dict(K384=dict(delta_s=K, **dict(fl, dd=1e-11, lam=0.1)), N384=dict(delta_s=Ntr)), "v", 1),
        ("spectrum present", dict(K384=dict(delta_s=K, spec="ok"), N384=dict(delta_s=Ntr, spec="bad")), "spec", "TRUNCATION"),
        ("K384 |dDelta| 6e-11", dict(K384=dict(delta_s=K, **dict(fl, dd=6e-11)), N384=dict(delta_s=Ntr)), "v", 1),
        ("K384 chord row, max|dz| 3e-11", dict(K384=dict(delta_s=K, **dict(fl, dd=3e-11, last="chord")), N384=dict(delta_s=Ntr)), "v", "TRUNCATION"),
        ("K384 chord row, max|dz| 8e-11", dict(K384=dict(delta_s=K, **dict(fl, dd=8e-11, last="chord")), N384=dict(delta_s=Ntr)), "v", 1),
        ("B384 |dDelta| 6e-11 (bar 1e-9)", dict(B384=dict(B, **dict(fl, dd=6e-11))), "c:B384", 0),
        ("B384 |dDelta| 2e-9", dict(B384=dict(B, **dict(fl, dd=2e-9))), "c:B384", 1),
        ("own plan 5x final |F|", dict(K384=dict(delta_s=K, **fl, own=1.5e-10), N384=dict(delta_s=Ntr)), "v", "TRUNCATION"),
        ("own plan 20x final |F|", dict(K384=dict(delta_s=K, **fl, own=6e-10), N384=dict(delta_s=Ntr)), "v", 1),
        ("replanned valley", dict(K384=dict(delta_s=K, own=1e-25, replan=K), N384=dict(delta_s=Ntr)), "v", "TRUNCATION"),
        ("h one ulp off", dict(K384=dict(delta_s=K, h_ulp=True), N384=dict(delta_s=Nn)), "v", 1),
        ("resample control did not fire", dict(K384=dict(delta_s=K, ctl=False), N384=dict(delta_s=Nn)), "v", 1),
        ("null 1.5e-10", dict(K384=dict(delta_s=K), N384=dict(delta_s=Ntr), Z384=dict(delta_s=str(k320 + dm + Decimal("1.5e-10")))),
         "v", "TRUNCATION"),
        ("null 3e-10", dict(K384=dict(delta_s=K), N384=dict(delta_s=Ntr), Z384=dict(delta_s=str(k320 + dm + Decimal("3e-10")))), "v", 1),
        ("N384 missing", dict(K384=dict(delta_s=K)), "v", 2),
    ]
    bad = 0
    for name, cases, kind, want in sc:
        with tempfile.TemporaryDirectory() as t:
            for c, kw in cases.items():
                _plant(t, H, c, "W56", **kw)
            if kind in ("v", "strict", "spec"):
                if kind == "strict":
                    global STOP_OK
                    keep, STOP_OK = STOP_OK, ("tol", "floor", "floor_cut")
                code, word, lines = verdict(t, H)
                if kind == "strict":
                    STOP_OK = keep
                got = word if code == 0 else code
                if kind == "spec":
                    lk, ln = judge_case(t, H, "K384")["line"], judge_case(t, H, "N384")["line"]
                    want_k = "|F1| 266.457377 -> 266.502200 (+4.482e-02), beta/sqrt(D-3) 0.164442 -> 0.164358 (-8.469e-05)"
                    if want_k not in lk or "spectrum not read (JSONDecodeError)" not in ln:
                        got = "spectrum text wrong: " + lk[lk.find("spectrum"):][:160] + " | " + ln[ln.find("spectrum"):][:60]
            else:
                r = judge_case(t, H, kind[2:])
                got, lines = (2 if r["missing"] else (0 if r["ok"] else 1)), [r["line"]]
            ok = got == want
            if ok and (code == 0 if kind in ("v", "spec") else (kind != "strict" and got == 0)):
                cc, cl = controls(t, H)
                if cc != 0:
                    ok = False
                    lines += cl
                else:
                    lines.append(cl[-1])
            bad += not ok
            print(f"{'ok  ' if ok else 'MISJUDGED'} {name}: {got} (expected {want}); {lines[-1][:150]}")
            if not ok:
                print("\n".join("      " + x for x in lines))
    with tempfile.TemporaryDirectory() as t:  # a case that fails its bars cannot show its controls firing
        _plant(t, H, "K384", "W56", delta_s=K, F=2e-10, reason="floor_cut", dd=1e-12)
        _plant(t, H, "N384", "W56", delta_s=Ntr)
        cc, cl = controls(t, H)
        ok = cc == 1
        bad += not ok
        print(f"{'ok  ' if ok else 'MISJUDGED'} controls on a failing record: {cl[-1]} (expected CONTROLS no)")
    print("selftest", "passed" if not bad else f"FAILED ({bad} misjudged)")
    return 1 if bad else 0


def main():
    a = [x for x in sys.argv[1:] if not x.startswith("--")]
    opt = {x.split("=")[0][2:]: (x.split("=", 1)[1] if "=" in x else True) for x in sys.argv[1:] if x.startswith("--")}
    bottom = opt.get("bottom", "W56")
    if not a:
        sys.exit(__doc__)
    cmd = a[0]
    if cmd == "selftest":
        sys.exit(selftest(a[1]))
    if cmd == "plan":
        bad = 0
        for r in table(a[1], bottom):
            pin = "pinned" if r["pinned"] and r["pinned"] == r["sha"] else ("SHA MISMATCH" if r["pinned"] else "unpinned")
            bad |= r["src"] is None or pin == "SHA MISMATCH"
            print(f"{r['case']} {r['rel']} {r['M']} {r['tag']} {r['delta0'] or '-'} {pin}")
        sys.exit(1 if bad else 0)
    if cmd == "b1":
        rec = json.load(open(a[1]))
        ok, text, _, _ = b1(rec, a[1][:-5] + ".jsonl", a[2], int(rec.get("M", 0)))
        print(f"{'pass' if ok else 'FAIL'} {text}; Delta {str(rec.get('Delta_str'))[:24]}, calls {rec.get('newton_calls')}, "
              f"chord rows {rec.get('chord_rows')}, wall {rec.get('wall_s')} s")
        sys.exit(0 if ok else 1)
    if cmd == "case":
        r = judge_case(a[1], a[2], a[3], bottom)
        print(r["line"])
        sys.exit(2 if r["missing"] else (0 if r["ok"] else 1))
    if cmd == "verdict":
        pr = opt.get("plant_r")
        code, _, lines = verdict(a[1], a[2], None if pr is None else float(pr), bottom)
        print("\n".join(lines))
        sys.exit(code)
    if cmd == "controls":
        code, lines = controls(a[1], a[2], bottom)
        print("\n".join(lines))
        sys.exit(code)
    sys.exit(f"unknown command {cmd}")


if __name__ == "__main__":
    main()
