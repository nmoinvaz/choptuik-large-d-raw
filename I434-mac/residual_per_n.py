"""I434-mac, information: the relative residual (c_data - c_family)/c_data per n at each node for arc2 and arc3,
double precision, from fit_rich's design matrix.  Run from solver/independent_second_zero of the code checkout:
    python3 -I residual_per_n.py <dir with I82-win2's sigF_*.json> > residual_per_n.txt"""
import json
import os
import sys

sys.path.insert(0, os.getcwd())
import fit_arc  # noqa: E402
import fit_rich  # noqa: E402
import rich_family  # noqa: E402

D = sys.argv[1]
print("relative residual (c_data - c_family)/c_data, n = 0..22, double precision (fit_rich.solve_e)")
for kind in ["arc2", "arc3"]:
    f = json.load(open(f"rich_fit_{kind}.json"))
    arcs = rich_family.KINDS[kind]["arcs"]
    for w in ["1.09", "1.10", "1.11"]:
        c = fit_arc.load_c(D, w)
        ps = [{k: complex(*v) for k, v in a.items() if k != "e"} for a in f["nodes"][w]["arcs"]]
        A, e = fit_rich.solve_e(fit_rich.pack(ps, arcs), arcs, c)
        r = (c - A @ e) / c
        sg = "".join("+" if x > 0 else "-" for x in r.real[1:])
        print(f"{kind} {w} Re", " ".join(f"{x:+.1e}" for x in r.real))
        print(f"{kind} {w} Im", " ".join(f"{x:+.1e}" for x in r.imag))
        print(f"{kind} {w} sign of Re, n = 1..22: {sg}; sign changes {sum(1 for a, b in zip(sg, sg[1:]) if a != b)}")
