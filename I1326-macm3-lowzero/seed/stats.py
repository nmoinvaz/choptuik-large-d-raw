import cmath, glob, json, math
# |F5/F3| over every converged M = 5 point of the box A 6.0-7.3, w 0.4525-0.5525
ratios = []
for f in glob.glob("new5/seed_grid.jsonl") + glob.glob("new5/grid.jsonl"):
    for line in open(f):
        r = json.loads(line)
        if r["status"] == "converged":
            d = json.load(open(r["file"])) if "file" in r else None
            p = [float(x) for x in (d["p_tuned"] if d else r["p"])]
            ratios.append((p[0], p[1], math.hypot(p[4], p[5]) / math.hypot(p[2], p[3])))
for f in glob.glob("edge/*.json") + glob.glob("line/*.json") + glob.glob("cross/*.json"):
    d = json.load(open(f))
    if d["status"] == "converged":
        p = [float(x) for x in d["p_tuned"]]
        ratios.append((p[0], p[1], math.hypot(p[4], p[5]) / math.hypot(p[2], p[3])))
box = [x for x in ratios if 6.0 - 1e-9 <= x[0] <= 7.3 + 1e-9 and 0.4524 < x[1] < 0.5526]
for name, sel in (("box", box), ("box, 0.46 < w < 0.54", [x for x in box if 0.46 < x[1] < 0.54])):
    lo, hi = min(sel, key=lambda x: x[2]), max(sel, key=lambda x: x[2])
    print(f"{name}: {len(sel)} points, |F5/F3| {lo[2]:.4f} at ({lo[0]:.4f}, {lo[1]:.4f}) to {hi[2]:.4f} at ({hi[0]:.4f}, {hi[1]:.4f})")

# size of the part of r1 across dr1/dw on the f = 0 line, against |dr1/dw|
for M, folder in ((3, "line3"), (5, "line")):
    g, slope = [], []
    for f in sorted(glob.glob(f"{folder}/*_c.json")):
        D = [json.load(open(f[:-7] + s + ".json")) for s in ("_a", "_b", "_c")]
        if any(d["status"] != "converged" for d in D):
            continue
        za, zb, zc = (complex(float(d["history"][-1]["r1"][0]), float(d["history"][-1]["r1"][1])) for d in D)
        dz = (zb - za) / (float(D[1]["w"]) - float(D[0]["w"]))
        g.append((zc * (-dz / abs(dz)).conjugate()).imag)
        slope.append(abs(dz))
    changes = sum(a * b < 0 for a, b in zip(g, g[1:]))
    print(f"M = {M}: {len(g)} line points, max |g| {max(map(abs, g)):.2e}, |dr1/dw| {min(slope):.2e} to {max(slope):.2e}, "
          f"sign changes {changes}")
