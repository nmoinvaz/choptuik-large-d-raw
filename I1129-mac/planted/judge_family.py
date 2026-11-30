"""#1129 measurement 3, the judgement written before the results (README, measurement 3 and its amendments).
Reads fam/fam_D{250,1000}_a{a}_b{P}.json (and _r.json, the K1 rounding control) and prints, per a:
  C and K_0 at N 124 and 499 beside the model, K1 (margin >= 20; rounding to P_r agrees: C and log10 V_f to 0.01, K_0
  equal; 326 against 641 bits at D 250 for a = 0 and 4), K2 (y-tail against the split <= 1e-40 where converged),
  J1 (C <= 32 and K_0 reached, at each D), J2 (C(N) = c_0 + c_1 N through N 124 and 499 is <= 32 at N 9999, 49999,
  124999, 499999), J3 (K_0(499)/K_0(124) <= 1.5), and the verdict: an a works iff J1 at both D, J2 at every D and J3.
Usage: judge_family.py [--dir=fam] [--json=OUT]"""
import sys
import json
import math
import os
from math import lgamma, log, log10

D_TIER = {"2e4": 9999, "1e5": 49999, "2.5e5": 124999, "1e6": 499999}
AS = ("0", "0.25", "0.5", "1", "2", "4", "16", "inf")


def opt(name, default=None):
    v = [x.split("=", 1)[1] for x in sys.argv if x.startswith("--" + name + "=")]
    return v[0] if v else default


def model_C(N, a):
    t = 1 / (2 + a)
    return max((lgamma(N + 1) - lgamma(j + 1) - lgamma(N - j + 1)) / log(10) + j * log10(t) for j in range(N + 1))


def load(d, D, a, P):
    tag = f"fam_D{D}_{'w' if a == 'inf' else 'a'}{a}_b{P}"
    p = os.path.join(d, tag + ".json")
    if not os.path.exists(p):
        return None, None
    r = json.load(open(p))
    pr = os.path.join(d, tag + "_r.json")
    return r, (json.load(open(pr)) if os.path.exists(pr) else None)


def same_k0(x, y):
    return (math.isinf(x) and math.isinf(y)) or (not math.isinf(x) and not math.isinf(y) and round(x) == round(y))


def k1(r, rr):
    s = r["summary"]
    ok_m = s.get("margin", 99) >= 20
    if rr is None:
        return False, "no rounding control"
    sr = rr["summary"]
    dC = abs(s["C"] - sr["C"])
    dV = max(abs(r["fields"][f]["lV"] - rr["fields"][f]["lV"]) for f in r["fields"])
    k0 = same_k0(s["K0"], sr["K0"])
    ok = ok_m and dC <= 0.01 and dV <= 0.01 and k0
    return ok, (f"margin {s.get('margin', float('nan')):.1f}, P_r {rr['meta']['round']}: dC {dC:.1e}, dlogV {dV:.1e}, "
                f"K_0 {s['K0']:.0f}/{sr['K0']:.0f}")


def k2(r):
    v = r["summary"].get("K2_worst")
    if v is None:
        return None, "y-tail not converged"
    return v <= -40, f"y-tail diff 1e{v:.1f}"


def main():
    d = opt("dir", "fam")
    out = {"rows": {}, "verdict": {}}
    print("a | C N124 (model) | C N499 (model) | K_0 N124 | K_0 N499 | J1 250 | J1 1e3 | J2 (C at 2e4, 1e5, 2.5e5, 1e6) "
          "| J3 ratio | works")
    works_any = False
    undecided = []
    pair_ok = {}
    for a, P2 in (("0", "1302"), ("0", "326"), ("4", "326")):
        lo, _ = load(d, 250, a, P2)
        hi, _ = load(d, 250, a, "641")
        if not (lo and hi):
            continue
        own = lo["summary"].get("margin", -1) >= 20
        dC = abs(lo["summary"]["C"] - hi["summary"]["C"])
        same = same_k0(lo["summary"]["K0"], hi["summary"]["K0"])
        ok = dC <= 0.01 and same
        print(f"K1 precision pair, D 250 a {a}: {P2} against 641 bits, dC {dC:.1e}, K_0 {lo['summary']['K0']:.0f}/"
              f"{hi['summary']['K0']:.0f}: {'PASS' if ok else 'FAIL'}"
              + ("" if own else f" ({P2} bits fails its own margin, {lo['summary'].get('margin', float('nan')):.1f}:"
                 " reported, not used)"))
        out["verdict"][f"K1_pair_a{a}_{P2}"] = ok
        if own:
            pair_ok[("250", a)] = pair_ok.get(("250", a), True) and ok
        elif ("250", a) not in pair_ok:
            pair_ok[("250", a)] = None
    for k, v in list(pair_ok.items()):
        if v is None:
            pair_ok[k] = False
            print(f"K1 precision pair, D 250 a {k[1]}: no second precision passes its own margin yet; the 641-bit entry"
                  " is void until one does")
    for a in AS:
        af = math.inf if a == "inf" else float(a)
        P250 = "641"
        P1k = "641" if a == "16" else "1302"
        r1, rr1 = load(d, 250, a, P250)
        r2, rr2 = load(d, 1000, a, P1k)
        row = {"a": a}
        notes = []
        for lab, r, rr, N in (("250", r1, rr1, 124), ("1000", r2, rr2, 499)):
            if r is None:
                row[lab] = None
                continue
            s = r["summary"]
            ok1, n1 = k1(r, rr)
            ok2, n2 = k2(r)
            j1 = s["C"] <= 32 and not s["K0_extrapolated"]
            row[lab] = {"C": s["C"], "K0": s["K0"], "K0_ext": s["K0_extrapolated"], "J1": j1, "K1": ok1, "K1_note": n1,
                        "K2": ok2, "K2_note": n2, "model_C": None if a == "inf" else model_C(N, af)}
            if not ok1:
                notes.append(f"K1 FAIL at D {lab} ({n1}): entry void, rerun")
            if ok2 is False:
                notes.append(f"K2 FAIL at D {lab} ({n2}): entry void, rerun")
        j2, j3, cs = None, None, {}
        if row.get("250") and row.get("1000"):
            C1, C2 = row["250"]["C"], row["1000"]["C"]
            c1 = (C2 - C1) / (499 - 124)
            c0 = C1 - c1 * 124
            cs = {k: c0 + c1 * N for k, N in D_TIER.items()}
            j2 = all(v <= 32 for v in cs.values())
            ratio = row["1000"]["K0"] / row["250"]["K0"] if row["250"]["K0"] else math.inf
            j3 = ratio <= 1.5
            if row["250"]["K0_ext"] or row["1000"]["K0_ext"]:
                notes.append("J3 uses an extrapolated K_0")
            row["c0"], row["c1"], row["C_tier"], row["K0_ratio"] = c0, c1, cs, ratio
        row["J2"], row["J3"] = j2, j3
        works = None
        valid = [row[l] for l in ("250", "1000") if row.get(l) and row[l]["K1"] and row[l]["K2"] is not False
                 and pair_ok.get((l, a), True)]
        if a == "inf":
            if row.get("250") and row["250"]["K1"]:
                works = False if row["250"]["K0_ext"] else None
            notes.append("a = infinity, run at D 250 only: K_0 not reached there means no bounded order (fails J3); "
                         "a reached K_0 leaves J3 open")
        elif row.get("250") and row.get("1000") and row["250"]["K1"] and row["1000"]["K1"] \
                and row["250"]["K2"] is not False and row["1000"]["K2"] is not False:
            works = bool(row["250"]["J1"] and row["1000"]["J1"] and j2 and j3)
        if a != "inf":
            if any(e["C"] > 32 for e in valid) or (len(valid) == 2 and j2 is False):
                works = False
            elif works is False and not (j3 is False) and all(e["C"] <= 32 for e in valid):
                works = None
                notes.append("J1 fails only on K_0 not reached in the stored orders (C <= 32): open, extend the series")
            for lab in ("250", "1000"):
                e = row.get(lab)
                if e and e in valid and e["C"] <= 32 and e["K0_ext"]:
                    notes.append(f"D {lab}: C <= 32 but K_0 {e['K0']:.0f} is extrapolated: extend past it if this a "
                                 "stays open")
        row["works"] = works
        works_any |= bool(works)
        if works is None and a != "inf":
            undecided.append(a)
        f = lambda e, k, fmt: (fmt.format(e[k]) if e else "-")
        m1 = f"{row['250']['model_C']:.1f}" if row.get("250") and row["250"]["model_C"] is not None else "-"
        m2 = f"{row['1000']['model_C']:.1f}" if row.get("1000") and row["1000"]["model_C"] is not None else "-"
        ext = lambda e: "" if not e else (" ext" if e["K0_ext"] else "")
        print(f"{a} | {f(row.get('250'), 'C', '{:.2f}')} ({m1}) | {f(row.get('1000'), 'C', '{:.2f}')} ({m2}) | "
              f"{f(row.get('250'), 'K0', '{:.0f}')}{ext(row.get('250'))} | {f(row.get('1000'), 'K0', '{:.0f}')}"
              f"{ext(row.get('1000'))} | {f(row.get('250'), 'J1', '{}')} | {f(row.get('1000'), 'J1', '{}')} | "
              f"{', '.join(f'{v:.0f}' for v in cs.values()) or '-'} {'PASS' if j2 else ('FAIL' if j2 is False else '')} | "
              f"{row.get('K0_ratio', float('nan')):.2f} {'PASS' if j3 else ('FAIL' if j3 is False else '')} | {works}")
        for lab in ("250", "1000"):
            if row.get(lab):
                print(f"    D {lab}: K1 {row[lab]['K1']} ({row[lab]['K1_note']}); K2 {row[lab]['K2']} ({row[lab]['K2_note']})")
        for n in notes:
            print("    " + n)
        out["rows"][a] = row
    if works_any:
        v = "an a works"
    elif undecided:
        v = "incomplete: no valid entry yet for a in " + ", ".join(undecided)
    else:
        v = "no a works; next: the w resonance analysis (k = nu), then #1131's connection-formula route"
    print("measurement 3 verdict: " + v)
    out["verdict"]["works_any"], out["verdict"]["undecided"] = works_any, undecided
    if opt("json"):
        json.dump(out, open(opt("json"), "w"), indent=1, default=str)


if __name__ == "__main__":
    main()
