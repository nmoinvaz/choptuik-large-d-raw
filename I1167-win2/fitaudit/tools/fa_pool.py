"""fa_pool.py JOBS.tsv OUTDIR [--procs 5]: runs each job of the table under fit_audit.py at below-normal priority, a cap per job.

JOBS.tsv, tab separated, no header: id, cap in minutes, directory (relative to the work copy), the command after `python`
(a script and its arguments, split like a shell). A job already in OUTDIR/_exits.tsv is skipped. Per job: OUTDIR/<id>.fa.log (the
audit's lines, flushed per call, so a capped job leaves its partial log), OUTDIR/<id>.out (the script's own output). _exits.tsv: id,
exit status, seconds, whether the cap killed it (the tree is killed with taskkill /T /F)."""
import concurrent.futures as cf
import os
import shlex
import subprocess
import sys
import time

WORK = os.environ.get("FA_WORK", "C:/Users/nathan/AppData/Local/Temp/claude/523dfab21076911b/1a0c5d8e-d913-46b1-bc96-29cee8f668ec/scratchpad/fitaudit/work")
PY = os.environ.get("FA_PY", "C:/Users/nathan/Source/venv-i1167fa/Scripts/python.exe")
AUDIT = os.path.join(WORK, "solver", "proof", "fit_audit.py")
BELOW_NORMAL, NEW_GROUP = 0x00004000, 0x00000200


def run(job, out):
    jid, cap, cwd, cmd = job
    env = dict(os.environ, FA_SWAP=("1" if jid.endswith("__swap") else "0"), PYTHONUTF8="1", OPENBLAS_NUM_THREADS="1", OMP_NUM_THREADS="1", MKL_NUM_THREADS="1", PYTHONUNBUFFERED="1",
               PYTHONIOENCODING="utf-8")
    try:
        args = shlex.split(cmd, posix=True)
    except ValueError:
        return jid, 127, 0.0, False
    t0 = time.time()
    capped = False
    with open(os.path.join(out, jid + ".out"), "wb") as fo:
        p = subprocess.Popen([PY, AUDIT, "--log=" + os.path.join(out, jid + ".fa.log")] + args, cwd=os.path.join(WORK, cwd), env=env,
                             stdout=fo, stderr=subprocess.STDOUT, stdin=subprocess.DEVNULL, creationflags=BELOW_NORMAL | NEW_GROUP)
        try:
            rc = p.wait(timeout=cap * 60)
        except subprocess.TimeoutExpired:
            capped = True
            subprocess.run(["taskkill", "/T", "/F", "/PID", str(p.pid)], capture_output=True)
            rc = p.wait()
    return jid, rc, time.time() - t0, capped


def main():
    jobs_file, out = sys.argv[1], sys.argv[2]
    procs = int(sys.argv[sys.argv.index("--procs") + 1]) if "--procs" in sys.argv else 5
    os.makedirs(out, exist_ok=True)
    done = set()
    ex = os.path.join(out, "_exits.tsv")
    if os.path.exists(ex):
        done = {l.split("\t")[0] for l in open(ex, encoding="utf-8")}
    jobs = []
    for l in open(jobs_file, encoding="utf-8"):
        l = l.rstrip("\n")
        if not l.strip() or l.startswith("#"):
            continue
        f = l.split("\t")
        if f[0] not in done:
            jobs.append((f[0], float(f[1]), f[2], f[3]))
    print(f"{len(jobs)} jobs, {procs} at a time", flush=True)
    with cf.ThreadPoolExecutor(procs) as pool:
        futs = [pool.submit(run, j, out) for j in jobs]
        for fu in cf.as_completed(futs):
            jid, rc, sec, capped = fu.result()
            with open(ex, "a", encoding="utf-8") as fh:
                fh.write(f"{jid}\t{rc}\t{sec:.0f}\t{'capped' if capped else ''}\n")
            print(f"{time.strftime('%H:%M:%S')} {jid}: exit {rc}, {sec:.0f} s{' (capped)' if capped else ''}", flush=True)


if __name__ == "__main__":
    main()
