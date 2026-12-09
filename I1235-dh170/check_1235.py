#!/usr/bin/env python3
"""#1235 checks. `check_1235.py control` grades control/trueres.jsonl against criteria.md; `check_1235.py run DIR` reads a
release_ls run's nk.jsonl and release_ls.jsonl. --mutate seqt0|at changes the control's readings (the check must then exit 1)."""
import json, os, sys
R = os.path.dirname(os.path.abspath(__file__))
SEQT, AT = 6.6939867100689375e-3, 2.0462582199366585e-35


def rows(p):
    return [json.loads(x) for x in open(p) if x.strip()]


def control(mut):
    rec = {r["name"]: r for r in rows(os.path.join(R, "control", "trueres.jsonl")) if r.get("check") == "trueres"}
    s, a = rec["Seqt"]["rho"], rec["At"]["rho"]
    if mut == "seqt0":
        s = 1e-35
    if mut == "at":
        a = 6.7e-3
    ok1 = abs(s - SEQT) <= 1e-6 * SEQT
    ok2 = a <= 1e-30
    print(f"  J1 {'PASS' if ok1 else 'FAIL'}: Seqt rho {s:.16e} against stored {SEQT:.16e} (rel {abs(s - SEQT) / SEQT:.2e}, tol 1e-6)")
    print(f"  J2 {'PASS' if ok2 else 'FAIL'}: At rho {a:.6e} at most 1e-30 (stored {AT:.6e})")
    return ok1 and ok2


def run(d):
    nk = rows(os.path.join(d, "nk.jsonl"))
    j = [r for r in nk if r.get("event") == "judge"]
    sv = [r for r in nk if r.get("event") == "solve"]
    rl = [r for r in rows(os.path.join(d, "release_ls.jsonl")) if "dDelta_full" in r]
    last = j[-1] if j else {}
    rho = last.get("rho", last.get("true_res", float("nan")))
    print("  judges:", len(j), "last", {k: last.get(k) for k in ("rho", "true_res", "products", "converged")})
    print("  solve:", {k: sv[-1].get(k) for k in ("products", "true_converged", "true_stalled", "judges", "res")} if sv else None)
    print("  dDelta_full:", rl[-1]["dDelta_full"] if rl else None)
    ok = rho == rho and rho <= 1e-20
    print(f"  P {'PASS' if ok else 'FAIL (does not reach)'}: last judged rho {rho} at most 1e-20")
    return ok


if __name__ == "__main__":
    a = sys.argv[1:]
    mut = a[a.index("--mutate") + 1] if "--mutate" in a else None
    ok = control(mut) if a[0] == "control" else run(a[1])
    print("check", "PASS" if ok else "FAIL")
    sys.exit(0 if ok else 1)
