"""cmp.py A.json B.json [TOL]: each refined eigenvalue of A with Re >= -0.1 against the nearest of B; exit 1 above TOL (1e-18) or if the counts differ.
--mutate=shift moves one eigenvalue of A by 1e-9 and must exit 1."""
import json, sys
mutate = "--mutate=shift" in sys.argv; args = [v for v in sys.argv[1:] if not v.startswith("--")]
a, b = (json.load(open(p)) for p in args[:2]); tol = float(args[2]) if len(args) > 2 else 1e-18
def vals(d): return [(p["re"], p.get("re_lo", 0), p["im"], p.get("im_lo", 0)) for p in d["pairs"] if p["re"] >= -0.1 and p["converged"]]
A, B = vals(a), vals(b)
if mutate: A[0] = (A[0][0] + 1e-9,) + A[0][1:]
far = max(min(abs(complex((x[0] - y[0]) + (x[1] - y[1]), (x[2] - y[2]) + (x[3] - y[3]))) for y in B) for x in A)
print(f"A: count {a['count']}, winding {a['winding']['winding']:.4f}; B: count {b['count']}, winding {b['winding']['winding']:.4f}; {len(A)} and {len(B)} refined right of the line, farthest {far:.2e}")
ok = far < tol and a["count"] == b["count"]
print("PASS" if ok else "FAIL"); sys.exit(0 if ok else 1)
