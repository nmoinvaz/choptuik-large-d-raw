"""horizon_ks_check.py --kc2 on the state of every table row, lowest D first; or on the states given. Results append to
logs/kscheck.jsonl; a state already there is skipped."""
import json, os, subprocess, sys
S = "D:/choptuik-1326s3-out/kscheck/hp"
R = "D:/choptuik-raw-1326s3/I1326-1326s3"
sys.path.insert(0, "D:/choptuik-1326s3/hp")
from octo_corrector import load_o
OUT = R + "/logs/kscheck.jsonl"
if sys.argv[1:]:
    states = sys.argv[1:]
else:
    import fourth_solution_low as t
    t.mp.dps = 40
    states = [r["state"] for r in sorted(t.records(R), key=lambda r: r["D"])]
done = {json.loads(l)["state"] for l in open(OUT)} if os.path.exists(OUT) else set()
env = dict(os.environ, OPENBLAS_NUM_THREADS="1", OMP_NUM_THREADS="1", RAYON_NUM_THREADS="1")
for path in states:
    name = os.path.relpath(path, R).replace("\\", "/")
    if name in done:
        continue
    meta = load_o(path)[1]
    kc, ks = int(meta["kc"]), int(meta["ks"])
    p = subprocess.run([sys.executable, S + "/horizon_ks_check.py", path, f"--kc={kc}", f"--kc2={kc + 90}", f"--ks={ks},{ks + 150}",
                        "--threads=1"], capture_output=True, text=True, env=env)
    try:
        r = json.loads(p.stdout.strip().splitlines()[-1])
    except (IndexError, ValueError):
        print(name, "no result", p.returncode, p.stderr[-400:], flush=True)
        continue
    r.update(state=name, exit=p.returncode)
    with open(OUT, "a") as f:
        f.write(json.dumps(r) + "\n")
    print(f"D {r['D']} M {r['M']} first node {r.get('first_node')} kc {r.get('kc')} center moved {r.get('moved_center')} horizon moved {r['moved']} "
          f"exit {p.returncode} {name}", flush=True)
