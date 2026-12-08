"""Grade the #1231 lifts against hp/data/delta_all.csv by criteria.md of this folder.

  python3 -B -I compare_lifts.py --table <delta_all.csv> --raw <root with I1231-*/> --out <dir> [--mutate=err1e9|nofloor]

<root> holds I1231-dh170, I1231-dh370, I1231-macm3 and I1231-mm5 (git archive of origin/main of
choptuik-large-d-raw). Reads out/lift_D<D>_points.jsonl, run.log and inputs/list.txt of each. Writes compare.csv,
summary.md, grader.txt in <out>. Exit codes: 0 all controls fire and no BAD, 1 a mutation control fired or a BAD row
exists, 2 a control failed (nothing is to be quoted), 3 a check of the inputs failed.
"""
import argparse, csv, glob, hashlib, json, os, re, sys
from decimal import Decimal, getcontext

sys.dont_write_bytecode = True
getcontext().prec = 60
MACH = ("dh170", "dh370", "macm3", "mm5")
FLOOR_NAMED = {("dh370", "3.0875", 384), ("dh370", "3.08125", 384), ("dh370", "3.1", 512)}
FLOOR_F = 2.2e-28            # pass 2 not converged at or below this |F| = at the floor of the arithmetic


def sha(p):
    return hashlib.sha256(open(p, "rb").read()).hexdigest()


def verdict(r):
    return "OK" if r <= 1 else ("WATCH" if r <= 3 else "BAD")


def fmt(x, n=33):
    return format(x, f".{n}f")


def sci(x, n=4):
    return "0" if x == 0 else format(x, f".{n}e")


def read_points(path):
    return [json.loads(l) for l in open(path) if l.strip()]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--table", required=True)
    ap.add_argument("--raw", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--mutate", default="")
    a = ap.parse_args()
    os.makedirs(a.out, exist_ok=True)
    log = []

    def say(s=""):
        print(s)
        log.append(s)

    say(f"table {a.table} sha256 {sha(a.table)}")
    tab = {}
    for r in csv.DictReader(open(a.table)):
        if float(r["D"]) < 4.0:
            tab[Decimal(r["D"])] = r
    say(f"table rows with D < 4: {len(tab)}; kinds {sorted(set(r['kind'] for r in tab.values()))}")
    bad_in = False
    for D, r in tab.items():       # the stored string against its own double-double parts
        s = Decimal(r["Delta"]); q = Decimal(float(r["Delta_q0"])) + Decimal(float(r["Delta_q1"]))
        if abs(s - q) > Decimal("1e-30"):
            say(f"INPUT CHECK: D {D} table Delta string and q0+q1 differ by {abs(s - q):.2e}"); bad_in = True

    lifts, status, lists = {}, {}, {}
    for m in MACH:
        base = os.path.join(a.raw, f"I1231-{m}")
        for f in ("run.log", os.path.join("inputs", "list.txt")):
            say(f"  {m}/{f} sha256 {sha(os.path.join(base, f))[:16]}")
        for l in open(os.path.join(base, "inputs", "list.txt")):
            t = l.split()
            if t:
                lists[t[0]] = (m, t[1], t[2])
        fails = {}
        for l in open(os.path.join(base, "run.log")):
            g = re.search(r"D (\S+) M (\d+) failed, rc (\d+) after (\d+) s", l)
            if g:
                fails[(g.group(1), int(g.group(2)))] = f"rc {g.group(3)} after {g.group(4)} s"
        status[m] = fails
        for p in sorted(glob.glob(os.path.join(base, "out", "lift_D*_points.jsonl"))):
            say(f"  {m}/out/{os.path.basename(p)} sha256 {sha(p)[:16]}")
            d = re.match(r"lift_D(.+)_points\.jsonl", os.path.basename(p)).group(1)
            if d in lifts:
                say(f"INPUT CHECK: D {d} has points files on two machines"); bad_in = True
            lifts[d] = (m, read_points(p))
    say(f"lifted D with a points file: {len(lifts)}; D in the four lists: {len(lists)}")
    for d in lifts:
        if Decimal(d) not in tab:
            say(f"INPUT CHECK: D {d} has no table row"); bad_in = True
    for d in lists:
        if d not in lifts:
            say(f"list D {d} ({lists[d][0]}): no points file")

    # rows: one per (D, M) with its class
    rows = []                      # dicts
    for d, (m, recs) in sorted(lifts.items(), key=lambda kv: Decimal(kv[0])):
        byM = {}
        for r in recs:
            byM.setdefault(r["M"], []).append(r)
        for M, rs in sorted(byM.items()):
            p2 = [r for r in rs if str(r.get("source", "")).startswith("pass 2")]
            p1 = [r for r in rs if not str(r.get("source", "")).startswith("pass 2")]
            if p2 and p2[-1]["converged"]:
                cl, rec = "lift", p2[-1]
            elif p2 and (not p2[-1]["converged"]) and p2[-1]["F"] <= FLOOR_F:
                cl, rec = "floor", p2[-1]
            elif p2:
                cl, rec = "pass2_failed", p2[-1]
            elif p1 and p1[-1]["converged"]:
                cl, rec = "provisional", p1[-1]
            else:
                cl, rec = "unconverged", rs[-1]
            dlt = Decimal(float(rec["Delta"])) + Decimal(float(rec["Delta_lo"]))
            d1 = None
            if p1 and p1[-1]["converged"] and p2:
                d1 = Decimal(float(p1[-1]["Delta"])) + Decimal(float(p1[-1]["Delta_lo"]))
            rows.append(dict(D=d, machine=m, M=M, cls=cl, Delta=dlt, F=rec["F"], seconds=rec["seconds"], its=rec["its"],
                             source=str(rec.get("source")), pass1_minus_pass2=(d1 - dlt) if d1 is not None else None))
    floor_found = {(r["machine"], r["D"], r["M"]) for r in rows if r["cls"] == "floor"}
    say(f"floor class found {sorted(floor_found)}")
    if floor_found != FLOOR_NAMED:
        say(f"INPUT CHECK: the floor class differs from the three named: {sorted(FLOOR_NAMED)}"); bad_in = True
    if bad_in:
        sys.exit(3)

    # grade: per D
    EM = Decimal("1e9") if a.mutate == "err1e9" else Decimal(1)     # the mutation scales err in every grading, controls included

    def grade(errscale=Decimal(1), shift=0, selfcmp=False):
        out = {}
        for d, (m, _) in lifts.items():
            t = tab[Decimal(d)]
            err = Decimal(t["err"]) * errscale * EM
            td = Decimal(t["Delta"])
            ok = [r for r in rows if r["D"] == d and r["cls"] == "lift"]
            fl = [r for r in rows if r["D"] == d and r["cls"] == "floor"]
            pv = [r for r in rows if r["D"] == d and r["cls"] == "provisional"]
            for tag, r in [("top", ok[-1] if ok else None), ("floor", fl[-1] if fl else None), ("prov", pv[-1] if pv else None)]:
                if r is None:
                    continue
                tdd = r["Delta"] if selfcmp else td
                if shift:
                    sgn = 1 if tdd >= r["Delta"] else -1
                    tdd = tdd + sgn * shift * err
                diff = abs(r["Delta"] - tdd)
                rr = diff / err if err > 0 else None
                out[(d, tag)] = dict(diff=diff, r=rr, v=("UNGRADED" if rr is None else verdict(rr)), err=err)
        return out

    def counts(g, with_floor=False):
        c = {"OK": 0, "WATCH": 0, "BAD": 0, "UNGRADED": 0}
        for (d, tag), x in g.items():
            if tag == "top" or (with_floor and tag == "floor"):     # provisional rows are never counted
                c[x["v"]] += 1
        return c

    FLOORIN = a.mutate == "nofloor"       # the mutation counts the floor rows in the totals
    real = grade()
    n_top = sum(1 for k in real if k[1] == "top")
    say(f"graded ordinary rows (one per D, its top converged M): {n_top}; floor-class rows: {sum(1 for k in real if k[1]=='floor')}; "
        f"provisional rows (pass 1 only, never counted): {sum(1 for k in real if k[1]=='prov')}")
    real_c = counts(real, with_floor=FLOORIN)
    say(f"verdict counts {real_c}")

    # controls
    fails = []
    c1 = counts(grade(shift=10)); say(f"C1 shift 10 x err away: {c1}")
    if c1["BAD"] != n_top: fails.append("C1")
    c2 = counts(grade(selfcmp=True)); say(f"C2 self: {c2}")
    if c2["OK"] != n_top: fails.append("C2")
    c3a = counts(grade(errscale=Decimal("1e-9"))); say(f"C3a err x 1e-9: {c3a}")
    c3b = counts(grade(errscale=Decimal("1e9"))); say(f"C3b err x 1e9: {c3b}")
    zero = [k for k, x in grade().items() if k[1] == "top" and x["diff"] == 0]
    if c3a["BAD"] != n_top - len(zero): fails.append("C3a")
    if c3b["OK"] != n_top: fails.append("C3b")
    c4 = counts(real, with_floor=True); say(f"C4 floor rows counted in the totals: {c4} (totals used {real_c})")
    if c4 == real_c: fails.append("C4")
    if fails and not a.mutate:
        say(f"CONTROL FAILED: {fails}; nothing is to be quoted"); open(os.path.join(a.out, "grader.txt"), "w").write("\n".join(log) + "\n"); sys.exit(2)
    if a.mutate:
        if not fails:
            say("MUTATION DID NOT FIRE: the control that should catch it passed"); sys.exit(2)
        say(f"mutation {a.mutate}: controls fired {fails}"); open(os.path.join(a.out, f"grader_mutate_{a.mutate}.txt"), "w").write("\n".join(log) + "\n"); sys.exit(1)

    # compare.csv, long format
    cols = ["D", "machine", "role", "M", "Delta", "change_from_prev_M", "prev_M", "F", "its", "seconds", "pass1_minus_pass2",
            "table_kind", "table_M", "table_err", "table_err_kind", "top", "abs_diff_vs_table", "r", "verdict", "err_new", "err_table_over_err_new", "note"]
    wr = csv.writer(open(os.path.join(a.out, "compare.csv"), "w", newline=""))
    wr.writerow(cols)
    summ = []
    for d in sorted(set(lists) | set(lifts), key=Decimal):
        t = tab.get(Decimal(d))
        m = (lists.get(d) or lifts.get(d))[0]
        chain = [(int(t["M"]), Decimal(t["Delta"]), "table")]
        wr.writerow([d, m, "table", t["M"], fmt(Decimal(t["Delta"])), "", "", "", "", t["seconds"], "", t["kind"], t["M"], t["err"], t["err_kind"],
                     "", "", "", "", "", "", t["source"]])
        mine = [r for r in rows if r["D"] == d]
        startM = int(re.search(r"_M(\d+)\.npz", lists[d][1]).group(1)) if d in lists else None
        note0 = "" if startM == int(t["M"]) else f"table M {t['M']} != ladder start M {startM}"
        top = next((r for r in reversed(mine) if r["cls"] == "lift"), None)
        prev = (int(t["M"]), Decimal(t["Delta"])) if startM == int(t["M"]) else None
        for r in mine:
            ch = (r["Delta"] - prev[1]) if (prev and r["cls"] in ("lift", "floor", "provisional")) else None
            ext = ["", "", "", "", "", ""]
            note = note0 if r is mine[0] else ""
            if r["cls"] in ("lift", "floor", "provisional"):
                g = real.get((d, "top" if r is top else ("floor" if r["cls"] == "floor" else "prov")))
                if g and ((r is top) or r["cls"] in ("floor", "provisional")):
                    en = abs(r["Delta"] - prev[1]) if prev else None
                    ext = ["yes" if r is top else r["cls"], sci(g["diff"]), "" if g["r"] is None else f"{g['r']:.4g}", g["v"],
                           "" if en is None or en == 0 else sci(en), "" if en is None or en == 0 else f"{Decimal(t['err'])/en:.4g}"]
                    summ.append(dict(D=d, machine=m, cls=r["cls"], tM=t["M"], terr=t["err"], M=r["M"], diff=g["diff"], r=g["r"], v=g["v"],
                                     en=en, F=r["F"], ch=ch, kind=t["kind"], src=t["err_kind"]))
                elif r["cls"] == "floor":
                    pass
            wr.writerow([d, m, r["cls"], r["M"], fmt(r["Delta"]), "" if ch is None else sci(ch), "" if prev is None else prev[0], f"{r['F']:.3g}", r["its"], f"{r['seconds']:.0f}",
                         "" if r["pass1_minus_pass2"] is None else sci(r["pass1_minus_pass2"]), "", "", "", ""] + ext + [note])
            if r["cls"] in ("lift",):
                prev = (r["M"], r["Delta"])
        if not mine:
            wr.writerow([d, m, "none", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "no points record on origin/main"])
        summ_d = [s for s in summ if s["D"] == d]
        if not summ_d:
            summ.append(dict(D=d, machine=m, cls="none", tM=t["M"], terr=t["err"], M=None, diff=None, r=None, v="-", en=None, F=None, ch=None, kind=t["kind"], src=t["err_kind"]))

    # summary.md
    o = ["| D | machine | table M | table err | top M | abs diff | r | verdict | err_new | err/err_new | class |", "|---|---|---|---|---|---|---|---|---|---|---|"]
    for s in sorted(summ, key=lambda s: (Decimal(s["D"]), s["cls"] != "lift")):
        fl = {k: v for k, v in status[s["machine"]].items() if k[0] == s["D"]}
        fn = ("; " + ", ".join(f"M {k[1]} failed {v}" for k, v in sorted(fl.items()))) if fl else ""
        o.append(f"| {s['D']} | {s['machine']} | {s['tM']} | {s['terr']} | {s['M'] or '-'} | {'-' if s['diff'] is None else sci(s['diff'], 3)} | "
                 f"{'-' if s['r'] is None else format(s['r'], '.3g')} | {s['v']} | {'-' if s['en'] is None else sci(s['en'], 3)} | "
                 f"{'-' if (s['en'] is None or s['en'] == 0) else format(Decimal(s['terr']) / s['en'], '.3g')} | {s['cls']}{fn} |")
    open(os.path.join(a.out, "summary.md"), "w").write("\n".join(o) + "\n")
    say(f"verdict counts (ordinary rows) {real_c}; floor rows {[(k[0], x['v']) for k, x in real.items() if k[1]=='floor']}; "
        f"provisional rows {[(k[0], x['v']) for k, x in real.items() if k[1]=='prov']}")
    say("controls C1 C2 C3a C3b C4 all fired as required")
    open(os.path.join(a.out, "grader.txt"), "w").write("\n".join(log) + "\n")
    anybad = any(x["v"] == "BAD" for x in real.values())
    sys.exit(1 if anybad else 0)


if __name__ == "__main__":
    main()
