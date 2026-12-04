"""f4_run.py MODE OUTDIR [chains]: runs the commands of la_chain_hashes.CHAINS (the cwd's solver/proof) in la mode MODE (flint or numpy),
each chain in a scratch copy of solver/, and keeps under OUTDIR/<chain>/ the stdout of every command and every file it wrote, and
OUTDIR/hashes.txt in la_chain_hashes' format (so that its lines compare with that script's output)"""
import hashlib, os, shutil, subprocess, sys, tempfile
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0, os.getcwd())
import la_chain_hashes as H

mode, out = sys.argv[1], os.path.abspath(sys.argv[2])
chains = sys.argv[3].split(",") if len(sys.argv) > 3 else list(H.CHAINS)
os.makedirs(out, exist_ok=True)


def run(ch):
    d = os.path.join(out, ch)
    os.makedirs(d, exist_ok=True)
    work = tempfile.mkdtemp(prefix=f"f4_{mode}_{ch}_")
    shutil.copytree(H.SOLVER, os.path.join(work, "solver"), ignore=shutil.ignore_patterns("__pycache__", "*.pyc"))
    proof = os.path.join(work, "solver", "proof")
    env = H.make_env(mode)
    res = []
    for n, cmd in H.CHAINS[ch]:
        before = H.snapshot(proof)
        pre = [sys.executable] + ([os.environ["F4_AUDIT"], os.path.join(d, f"{ch}.{n}.audit.json")] if os.environ.get("F4_AUDIT") else [])
        p = subprocess.run(pre + cmd.split(), cwd=proof, env=env, capture_output=True, timeout=7200)
        open(os.path.join(d, f"{ch}.{n}.stdout"), "wb").write(p.stdout)
        rows = [("stdout", "", H.digest(None, p.stdout.decode("utf-8", "replace")))]
        after = H.snapshot(proof)
        for name in sorted(k for k in after if after[k] != before.get(k)):
            if name.endswith((".json", ".log", ".txt", ".out", ".npz", ".npy")):
                new = os.path.join(proof, name)
                old = os.path.join(H.HERE, name)
                same = os.path.isfile(old) and H.digest(old) == H.digest(new)
                rows.append(("file", name, H.digest(new) + ("  =stored" if same else "  !=stored")))
                shutil.copy(new, os.path.join(d, f"{ch}.{n}.{name}"))
        res.append((f"{ch}.{n}", p.returncode, rows))
    shutil.rmtree(work, ignore_errors=True)
    return res


with ThreadPoolExecutor(max_workers=int(os.environ.get("F4_PROCS", "2"))) as ex:
    results = [r for rs in ex.map(run, chains) for r in rs]
allhash = hashlib.sha256()
with open(os.path.join(out, "hashes.txt"), "w") as fh:
    for i, rc, rows in results:
        for kind, name, h in rows:
            line = f"{i} rc={rc} {kind} {name or '-'} {h}"
            allhash.update(line.encode())
            fh.write(line + "\n")
    fh.write(f"ALL {allhash.hexdigest()}\n")
print("done", mode, chains)
