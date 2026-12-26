"""RAW/states_for_rt/: copies of the best state at each D, with a README written from each state's meta, its solve record and
logs/kscheck.jsonl. states_rt.py RAW NAME=REL.npz ... (REL from RAW); run again to add or replace."""
import json, os, shutil, sys, time
sys.path.insert(0, "D:/choptuik-1326s3/hp")
import numpy as np
from octo_corrector import load_o
R = sys.argv[1]
out = os.path.join(R, "states_for_rt")
os.makedirs(out, exist_ok=True)
listing = os.path.join(out, "states.json")
have = json.load(open(listing)) if os.path.exists(listing) else {}
for a in sys.argv[2:]:
    name, rel = a.split("=")
    have[name] = rel
checks = {r["state"]: r for r in map(json.loads, open(R + "/logs/kscheck.jsonl"))}


def record(rel):
    p = os.path.join(R, rel)
    if os.path.exists(p + ".jsonl"):
        return json.loads(open(p + ".jsonl").read().strip().splitlines()[-1])
    folder = os.path.dirname(p)
    for l in open(os.path.join(folder, "s3.jsonl")):
        r = json.loads(l)
        if r["state"] == os.path.basename(p):
            found = r
    return found


rows = []
for name, rel in have.items():
    shutil.copy(os.path.join(R, rel), os.path.join(out, name + ".npz"))
    z, m = load_o(os.path.join(R, rel))
    r, c = record(rel), checks.get(rel)
    x = sum(np.asarray(q) for q in z[::-1])
    M = int(m["M"])
    p, th = x[:M], np.pi * np.arange(M) / M
    top = max(n for n in range(1, M, 2) if abs(complex(p @ np.cos(n * th), p @ np.sin(n * th))) * 2 / M > 1e-12)
    tail = f"tied {r['kf'] + 2} to {top}, zero above" if r.get("tail") else f"zero above {top}"
    nodes = " ".join(f"{v:g}" for v in m["nodes"])
    steps = sum(len(s) - 1 for s in m["segs"]) if m.get("segs") else "planned"
    rows.append((-float(m["D_str"]), name, f"| {name}.npz | {m['D_str']} | {M} | {r['kf']} | {tail} | {float(r['Delta']):.13f} "
                 f"| {nodes} | {m['kc']}, {m['ks']}, {steps} | {c['moved_center'] if c else 'not run'} | {rel} |"))
with open(os.path.join(out, "README.md"), "w", newline="\n") as f:
    f.write("# states_for_rt: form-S states of the third echoing solution (#1326) as starts for the RT form\n\n"
            "desktop-pc, https://github.com/nmoinvaz/choptuik-large-d/issues/1326. Written by states_rt.py (scripts/) on "
            f"{time.strftime('%Y-%m-%d %H:%M', time.gmtime())} UTC.\n\n"
            "Each npz is save_o's format (hp/octo_corrector.py), eight parts and meta. M is the points of t; the last freed "
            "harmonic is p1's; the tail above it is held at zero or tied to fixed quotients (runs/wq32n08/quot.json). 'center' "
            "is the move of the center rows from kc to kc+90 terms (horizon_ks_check.py of 40f17e2f3). Numerical evidence.\n\n"
            "| file | D | M | last freed | p1 tail | Delta | nodes x | kc, ks, Taylor steps | center | from |\n"
            "|---|---|---|---|---|---|---|---|---|---|\n" + "\n".join(t for _, _, t in sorted(rows)) + "\n")
json.dump(have, open(listing, "w"), indent=1)
for _, _, t in sorted(rows):
    print(t)
