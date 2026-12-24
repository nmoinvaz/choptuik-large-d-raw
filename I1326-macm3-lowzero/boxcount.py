"""Winding of r1 at M = 5 around the box A 6.0-7.3, w/w_inf 0.452467316-0.552467316 from tuned points on its
boundary, and the transverse part of r1 along the line inside it where the large part vanishes.

usage (from the raw folder): boxcount.py [--expect=N] [--plant=A0,w0] [--mutate=noplant|top]
Exit 1 if the winding differs from --expect or a boundary phase step reaches 170 degrees.
--plant multiplies every r1 by ((A - A0) + 20i (w - w0)), one more zero of winding +1; --mutate=noplant leaves it out
and keeps the expectation; --mutate=top flips the sign of r1 at one top-edge point."""
import cmath
import glob
import json
import math
import sys

BOTTOM, TOP = 0.452467316, 0.552467316
ENDS = (6.0, 7.3)


def final(d):
    h = d["history"][-1]["r1"]
    return complex(float(h[0]), float(h[1]))


def main(argv):
    opts = dict(a.lstrip("-").split("=", 1) for a in argv)
    pts = {}
    for f in ("new5/seed_grid.jsonl", "new5/grid.jsonl"):
        for line in open(f):
            r = json.loads(line)
            if r["status"] == "converged":
                pts[round(float(r["A"]), 6), round(float(r["w"]), 9)] = complex(float(r["r1"][0]), float(r["r1"][1]))
    for f in glob.glob("edge/*.json") + glob.glob("line/*.json") + glob.glob("cross/*.json"):
        d = json.load(open(f))
        if d["status"] == "converged":
            pts[round(float(d["A"]), 6), round(float(d["w"]), 9)] = final(d)

    # the line: the third point of each column, its g taken across the local direction of dr1/dw
    print("line points: A, w, theta (deg), part along dr1/dw (f), part across it (g)")
    line = []
    for f in sorted(glob.glob("line/*_c.json")):
        D = [json.load(open(f[:-7] + s + ".json")) for s in ("_a", "_b", "_c")]
        if any(d["status"] != "converged" for d in D):
            continue
        za, zb, zc = map(final, D)
        u = -(zb - za) / abs(zb - za)
        q = zc * u.conjugate()
        A, w = float(D[2]["A"]), float(D[2]["w"])
        line.append((A, w, q.imag))
        print(f"  {A:.6f} {w:.9f} {math.degrees(cmath.phase(u)):.4f} {q.real:+.3e} {q.imag:+.3e}")
    changes = [(a[0], b[0], int(math.copysign(1, b[2]))) for a, b in zip(line, line[1:]) if a[2] * b[2] < 0]
    print(f"sign changes of g along the line: {len(changes)}")
    for a, b, s in changes:
        print(f"  between A {a:.6f} and {b:.6f}: winding {s:+d}")

    at_line = {round(A, 6): round(w, 9) for A, w, _ in line}
    bottom = sorted(k for k in pts if abs(k[1] - BOTTOM) < 1e-8 and ENDS[0] <= k[0] <= ENDS[1])
    top = sorted((k for k in pts if abs(k[1] - TOP) < 1e-8 and ENDS[0] <= k[0] <= ENDS[1]), reverse=True)
    right = sorted((k for k in pts if abs(k[0] - ENDS[1]) < 1e-8 and BOTTOM < k[1] < TOP), key=lambda k: k[1])
    left = sorted((k for k in pts if abs(k[0] - ENDS[0]) < 1e-8 and BOTTOM < k[1] < TOP), key=lambda k: -k[1])
    for name, edge, k in (("bottom", bottom, 0), ("top", top, 0), ("right", right, 1), ("left", left, 1)):
        xs = [e[k] for e in edge]
        print(f"{name} edge: {len(edge)} points, {min(xs, default=0):.6f} to {max(xs, default=0):.6f}")
    for A in ENDS:
        if round(A, 6) not in at_line or (A, at_line[round(A, 6)]) not in pts:
            print(f"FAIL: no line point at A {A}")
            return 1
    for edge in (bottom, top):
        if not edge or {min(edge)[0], max(edge)[0]} != set(ENDS):
            print("FAIL: the bottom or top edge does not reach both ends")
            return 1

    if opts.get("mutate") == "top":
        k = top[len(top) // 2]
        pts[k] = -pts[k]
    loop = bottom + right + top + left
    z = [pts[k] for k in loop]
    if "plant" in opts and opts.get("mutate") != "noplant":
        A0, w0 = map(float, opts["plant"].split(","))
        z = [v * complex(k[0] - A0, 20 * (k[1] - w0)) for k, v in zip(loop, z)]
    steps = [cmath.phase(b / a) for a, b in zip(z, z[1:] + z[:1])]
    wind = sum(steps) / (2 * math.pi)
    big = math.degrees(max(map(abs, steps)))
    print(f"boundary: {len(loop)} points, winding {wind:+.6f}, largest phase step {big:.1f} deg")
    signs = [{math.copysign(1, (pts[k] * cmath.exp(1j * math.radians(26.6))).real) for k in e} for e in (bottom, top)]
    print(f"sign of f on the bottom edge {sorted(signs[0])}, on the top edge {sorted(signs[1])}")
    if "expect" in opts and round(wind) != int(opts["expect"]):
        print(f"FAIL: expected winding {opts['expect']}, found {round(wind)}")
        return 1
    if big >= 170:
        print("FAIL: a boundary phase step reaches 170 degrees")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
