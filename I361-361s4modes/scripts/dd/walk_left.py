"""walk_left.py STEM: from a walk's points so far, the pieces of the top side not yet taken and the log-modulus change across them"""
import glob, json, math, sys

rows = {}
for p in glob.glob(sys.argv[1] + "_*.jsonl"):
    for l in open(p).read().split("\n")[1:]:
        if l.strip().endswith("}"):
            r = json.loads(l); rows[complex(r["re"], r["im"])] = r["a"]
top = sorted((z for z in rows if abs(z.imag - max(w.imag for w in rows)) < 1e-9), key=lambda z: -z.real)
gaps = [abs(rows[a] - rows[b]) for a, b in zip(top, top[1:])]
print(f"{len(rows)} points; top side: {len(top)} points, Re {top[-1].real:.3g} to {top[0].real:.6g}, log-modulus change between neighbours: largest {max(gaps):.2f}, "
      f"{sum(g >= 3 for g in gaps)} of {len(gaps)} at 3 or more, total {sum(gaps):.0f}")
