# mkraw.py DEST : lay the states, records and logs of this folder out as the raw-data folder I1326-fourth-macm3
import glob
import os
import shutil
import sys

SRC = os.path.dirname(os.path.abspath(__file__))
STATES = dict(own=["again/D4[567].npz", "own32/D[0-9]*.npz"], walk2=["walk2/D[0-9]*.npz"], walk3=["walk3/D[0-9]*.npz"],
              d46=["raw_try/s/d46/m48_*.npz", "pilot/lr46/m48_h2[13].npz"], lift48=["lift48/D[0-9]*.npz"], top33=["top33/D[0-9]*.npz"], top63=["top63/D[0-9]*.npz"],
              top33n8=["top33n8/D[0-9]*.npz"], top23n8=["top23n8/D[0-9]*.npz"], top47s=["top47s/D[0-9]*.npz"], top47w=["top47w/D[0-9]*.npz"], top47n=["top47n/D[0-9]*.npz"],
              top63n=["top63n/D[0-9]*.npz"], top47o=["own48/D[0-9]*.npz"])
# kept under runs/, not rows: solved with the center series short of convergence (first node 0.15 below D 30), and
# top47n/D24, solved again on its own quotients as top47o
SHORT = {"top47w/D24", "top47w/D22", "top63/D28", "top47n/D24"}
dest, done = sys.argv[1], set()


def copy(src, *to):
    path = os.path.join(dest, *to)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    shutil.copy2(src, path)
    done.add(os.path.realpath(src))


for run, globs in STATES.items():
    for g in globs:
        for p in sorted(glob.glob(os.path.join(SRC, g))):
            stem = os.path.basename(p)[:-4]
            if "_" in stem.replace("m48_", "") or ".failed" in stem or stem.endswith(".J") or f"{run}/{stem}" in SHORT:
                continue
            for f in (p, p + ".jsonl", p[:-4] + ".ham.json"):
                if os.path.exists(f):
                    copy(f, "s", run, os.path.basename(f))
    walk = os.path.join(SRC, run, "walk.jsonl")
    if os.path.exists(walk):
        copy(walk, "s", run, "walk.jsonl")
for ext in ("", ".jsonl"):                       # D 30 on 64 points, beside the 48-point state it has the name of
    copy(os.path.join(SRC, "run80", "D30.npz" + ext), "s", "top33", "D30m64.npz" + ext)
for root, dirs, files in os.walk(SRC):
    dirs[:] = [d for d in dirs if d not in ("in", "cache", "raw", "raw_try", "rtbuild", "rtmain", "__pycache__") and not d.startswith("pushed_")]
    for f in files:
        p = os.path.join(root, f)
        stage = f.startswith("rtshoot-") or f.endswith(".J.npz") or f.endswith(".npz") and ("_h" in f or "_lag" in f or "index_guess" in f)
        if os.path.realpath(p) not in done and not stage:
            copy(p, "runs", os.path.relpath(p, SRC))
print(sum(len(f) for _, _, f in os.walk(dest)), "files")
