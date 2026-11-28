#!/usr/bin/env python3
"""#1112 winb (t5's order, hc 2026-11-28 16:11 UTC; #1112 body): l = 1 at k_c 127, D 23.0, cases (iii) and (iv), the root scatter between converged states of one system.
Source state R2 (25ba3a91) and its SVD (I1111-local/svd_r2.npz, kept from #1111), code wip/i1101-weakdir 0ee1d95d (worktree choptuik-i1111), venv-md510, my Rust ellrs.
  chord (OPENBLAS_NUM_THREADS=4, seconds each), from solver/matter:
    (iii)       i1101_weakdir.py chord svd_r2.npz R2REC R2STATE 23.0 kappa=0.7  sol_chordR2to07_D23.0000.npy    map 4179 steps exactly (R0's), |F| <= 5e-10
    (iii) ctl   ... kappa=0.69  sol_chordR2to069_D23.0000.npy        a count other than 4179
    (iv)        ... kappa=0.35  sol_selfR2_D23.0000.npy               map 8351 steps exactly (R2's own), |F| <= 5e-10
    (iv) ctl    ... kappa=0.34  sol_selfR2_034_D23.0000.npy          a count other than 8351
  root, one case after the other (OPENBLAS_NUM_THREADS=1 RAYON_NUM_THREADS=4 D18_DIR=<worktree>/solver/matter PYTHONPATH=<ellrs site>), cap 28800 s each:
    (iii)  i1101_weakdir.py root sol_chordR2to07_D23.0000.npy 0.040 0.052 root_iii.jsonl --tol=1e-6 --b12=rust --b12_threads=4     delta = root - 0.0455917
    (iv)   i1101_weakdir.py root sol_selfR2_D23.0000.npy      0.110 0.125 root_iv.jsonl  --tol=1e-6 --b12=rust --b12_threads=4     delta = root - 0.117824909
  a bracket that does not bracket (exit 2, status refused, "the ends have the same hybrid sign") is widened once by 2x about its centre ((iii) 0.034 0.058, (iv) 0.1025 0.1325), new files root_*_w.
The root is the det-linear root lam_lin of the final bracket (as in my earlier lanes); the tool's exits 0 tol, 4 maxev or non-robust (the bracket is valid, reported as printed), 2 refused, 3 not the saved system.
Order of the driver (a failure of step 0 stops it with an hc to t5, exit 2; a failure of one case stops that case only, the other runs):
  0. pins: worktree HEAD, solver files, my ellrs build, R2 state 25ba3a91 and record 9111bfca, the kept SVD (blob 8d373dc5); selftests of d18_secant.py (0, controls 1 1 1) and ell_b12rs.py (0, controls 1 1);
  1. the four chords (cap 3600 s each), then per case: exit 0, the .map.json steps equal the case's count exactly, |F| <= 5e-10; its control's count differs (else the count cannot tell maps apart: stop that case);
     extra, seconds: `coords` of the chord state in R2's bands;
  2. the roots (iii) then (iv).
Caps: cap_seconds.txt in this folder (lines chord=3600, iii=28800, iv=28800) overrides a cap at every poll, only on t5's word. hc to t5 after the chords, after each root and at half a cap.
usage: w127_1112_driver.py [--dry] [--out=DIR] [--loc=DIR]    (--dry: step 0 only; K1112_FAKE=ok|ctlfail|nobracket replaces the steps by stand-ins, for the tests; --out and --loc absolute)"""
import datetime, json, os, re, subprocess, sys, time

import numpy as np

S = os.path.dirname(os.path.abspath(__file__)).replace("\\", "/")
_o = {a[2:].split("=", 1)[0]: a[2:].split("=", 1)[1] for a in sys.argv if a.startswith("--") and "=" in a}
OUT = _o.get("out", S + "/I1112-win").replace("\\", "/")
LOC = _o.get("loc", "C:/Users/nathan/Source/I1111-local").replace("\\", "/")
IN = S + "/inputs"
WT = "C:/Users/nathan/Source/choptuik-i1111"
WTM = WT + "/solver/matter"
SITE = "C:/Users/nathan/Source/i1102_1025/site"
PY = "C:/Users/nathan/Source/venv-md510/Scripts/python.exe"
HC = "C:/Users/nathan/AppData/Local/Programs/herdr-core/hc.exe"
COORD = "nathans-macbook-air-m5-3/t5"
DRY = "--dry" in sys.argv
FAKE = os.environ.get("K1112_FAKE", "")
QUIET = DRY or bool(FAKE)
D = "23.0"
REC, STATE, SVD = IN + "/r2_record.jsonl", IN + "/r2_state.npy", LOC + "/svd_r2.npz"
SFX = ".dry" if DRY else (".fake" if FAKE else "")
LOG = OUT + "/driver_w.log" + SFX
CAPS = {"chord": 3600, "iii": 28800, "iv": 28800}
NOTIFY = {"iii": 14400, "iv": 14400, "chord": 1800}
PINS = [(WTM + "/i1101_weakdir.py", "472e820df216e1d7f4ada8eb2f8312fb4e2178a7", True), (WTM + "/d18_secant.py", "9706e506111357e5e6a3f1bccd60154ac3d17cbc", True),
        (WTM + "/ell_b12rs.py", "a1fff74ff07c20bdee50d210c8b8fb1753fcf5ef", True), (WTM + "/ell_fastm.py", "3431e32e39541b4869b1179939e1a0af65ead666", True),
        (WTM + "/ell_ddm.py", "64c4337f490771c98e6deccfd0371a45ea4599f2", True), (WTM + "/dss_ell.py", "5d28c19e17efa6b0103cb81d650891706605532d", True),
        (WTM + "/ell_dd.py", "7e58fcbc2288eca8f8f1ebfc36f7250a328b0c4e", True), (WTM + "/ddnp.py", "9b1fb195d0fa95d5dd7abd1083ac9b36fef04869", True),
        (WTM + "/ell_fastdd.py", "237ebfdd984b280416a53d8c328131db69c23b4e", True),
        (SITE + "/ellrs/ellrs.cp314-win_amd64.pyd", "ddd5a08281f4aa325bd8564f08f9f2c3cebba33d", False), (SITE + "/ellrs/__init__.py", "76c7cfbc8fdfe90adb0debb60ac2d4754974cb1d", False),
        (STATE, "25ba3a91", False), (REC, "9111bfca", False), (SVD, "8d373dc56d6aed033dc51e1a0848d2af507d213a", False)]
# case: chord map, chord output, its control map and output, the step count wanted, the root bracket, the reference root, the widened bracket
CASES = {"iii": dict(name="(iii) reverse #1110: R2 onto R0's map", map="kappa=0.7", st="sol_chordR2to07_D23.0000.npy", cmap="kappa=0.69", cst="sol_chordR2to069_D23.0000.npy", steps=4179,
                     lo=0.040, hi=0.052, ref=0.0455917, wlo=0.034, whi=0.058, root="root_iii", ref_name="R0's refined root 0.0455917"),
         "iv": dict(name="(iv) self-control: R2 onto its own map", map="kappa=0.35", st="sol_selfR2_D23.0000.npy", cmap="kappa=0.34", cst="sol_selfR2_034_D23.0000.npy", steps=8351,
                    lo=0.110, hi=0.125, ref=0.117824909, wlo=0.1025, whi=0.1325, root="root_iv", ref_name="R2's refined root 0.117824909")}


def now():
    return datetime.datetime.now(datetime.timezone.utc)


def say(m):
    line = f"== {now():%Y-%m-%d %H:%M:%S} {m}"
    print(line, flush=True)
    open(LOG, "a").write(line + "\n")


def sh(cmd, **kw):
    return subprocess.run(cmd, capture_output=True, text=True, **kw)


def hc(m):
    msg = f"winb ({now():%H:%M} UTC), #1112 k_c 127 D 23.0 (R2 chord re-solves, cases iii and iv): {m}"
    if QUIET:
        say("hc (not sent in a dry or fake run): " + msg)
    else:
        sh([HC, "send", COORD, msg])


def stop(m):
    say("STOP: " + m)
    hc("stopped: " + m)
    sys.exit(2)


os.makedirs(OUT + "/rows", exist_ok=True)
say(f"w127_1112_driver.py{' (dry run)' if DRY else ''}{' (FAKE=' + FAKE + ')' if FAKE else ''}: R2 chord re-solves onto R0's map (iii) and its own map (iv), then their roots; checking pins")
env_base = dict(os.environ, PYTHONDONTWRITEBYTECODE="1")
if not FAKE:
    head = sh(["git", "-C", WT, "rev-parse", "HEAD"]).stdout.strip()
    if not head.startswith("0ee1d95d"):
        stop(f"the worktree is at {head[:8]}, not 0ee1d95d")
    for p, b, filt in PINS:
        g = sh(["git", "hash-object"] + ([] if filt else ["--no-filters"]) + [p]).stdout.strip()
        if not g.startswith(b):
            stop(f"{p} is blob {g[:8]}, not {b[:8]}")
    say("pins ok: worktree 0ee1d95d, i1101_weakdir.py 472e820d, d18_secant.py 9706e506, ell_b12rs.py a1fff74f, ell_fastm.py 3431e32e, ell_ddm.py 64c4337f, the other solver files, my ellrs build, "
        "R2 state 25ba3a91, R2 record 9111bfca, the kept SVD 8d373dc5")
    senv = dict(env_base, PYTHONPATH=SITE, OPENBLAS_NUM_THREADS="1", OMP_NUM_THREADS="1", MKL_NUM_THREADS="1", VECLIB_MAXIMUM_THREADS="1")
    ex, ex2 = [], []
    for mut in ("", "--mutate=half", "--mutate=norobust", "--mutate=nosigncheck"):
        r = sh([PY, "-u", WTM + "/d18_secant.py", "selftest"] + ([mut] if mut else []), cwd=WTM, env=senv)
        ex.append(r.returncode)
        open(OUT + "/selftest_d18_secant.txt" + SFX, "a").write(f"== {now():%Y-%m-%d %H:%M:%S} UTC d18_secant.py selftest {mut}\n" + r.stdout + r.stderr + f"exit {r.returncode} ({0 if not mut else 1} wanted)\n")
    for mut in ("", "--mutate=nolam", "--mutate=harm"):
        r = sh([PY, "-u", WTM + "/ell_b12rs.py", "selftest"] + ([mut] if mut else []), cwd=WTM, env=senv)
        ex2.append(r.returncode)
        open(OUT + "/selftest_ell_b12rs.txt" + SFX, "a").write(f"== {now():%Y-%m-%d %H:%M:%S} UTC ell_b12rs.py selftest {mut}\n" + r.stdout + r.stderr + f"exit {r.returncode} ({0 if not mut else 1} wanted)\n")
    if ex != [0, 1, 1, 1] or ex2 != [0, 1, 1]:
        stop(f"selftests: d18_secant.py (and half, norobust, nosigncheck) exits {ex}, wanted [0, 1, 1, 1]; ell_b12rs.py (and nolam, harm) exits {ex2}, wanted [0, 1, 1]")
    say(f"d18_secant.py selftest exit 0 and its controls exit 1, 1, 1; ell_b12rs.py selftest exit 0 and its controls nolam, harm exit 1, 1, as wanted (ellrs from {SITE})")

cenv = dict(env_base, OPENBLAS_NUM_THREADS="4", OMP_NUM_THREADS="4", MKL_NUM_THREADS="4", VECLIB_MAXIMUM_THREADS="4")
renv = dict(env_base, OPENBLAS_NUM_THREADS="1", OMP_NUM_THREADS="1", MKL_NUM_THREADS="1", VECLIB_MAXIMUM_THREADS="1", RAYON_NUM_THREADS="4", D18_DIR=WTM, PYTHONPATH=SITE)
W = WTM + "/i1101_weakdir.py"


def chord_cmd(mp, outname):
    return [PY, "-u", W, "chord", SVD, REC, STATE, D, mp, OUT + "/" + outname]


def root_cmd(c, lo, hi, tag):
    return [PY, "-u", W, "root", OUT + "/" + c["st"], f"{lo:g}", f"{hi:g}", OUT + f"/{tag}.jsonl", "--tol=1e-6", "--b12=rust", "--b12_threads=4"]


if DRY:
    for k, c in CASES.items():
        for mp, o in ((c["map"], c["st"]), (c["cmap"], c["cst"])):
            say(f"DRY: would run chord {k}: " + " ".join(chord_cmd(mp, o)) + f" (cwd {WTM})")
        say(f"DRY: would run root {k}: " + " ".join(root_cmd(c, c["lo"], c["hi"], c["root"])) + f" (cwd {WTM}; caps {CAPS})")
    say("DRY: nothing started")
    sys.exit(0)


def fake_chord(mp, outname, steps):
    z = np.load(STATE)
    n = steps
    if FAKE == "ctlfail" and "069" not in outname and "034" not in outname and steps == 4179:
        pass
    return ("import numpy as np, json; z = np.load(r'%s'); z[0] += 1e-9; np.save(r'%s', z); json.dump(dict(steps=%d, F=3.0e-10, Delta=1.17, map='%s', steps_map={}), open(r'%s', 'w')); "
            "print('%s: steps %d (record 8351); chord |F| 3.1e-10 3.0e-10; kept 3.0e-10; Delta 1.17 (from 1.17); saved')" % (STATE, OUT + "/" + outname, n, mp, (OUT + "/" + outname).replace(".npy", ".map.json"), mp, n))


def fake_root(c, tag, wide):
    lam = c["ref"] + 0.0004
    if FAKE == "nobracket" and not wide:
        r1 = dict(kind="eval", it=0, role="lo", lam=c["lo"], sign=1, ln=-4000.0, dln=1e-5, robust=True, sec=100)
        r2 = dict(kind="eval", it=1, role="hi", lam=c["hi"], sign=1, ln=-4001.0, dln=1e-5, robust=True, sec=100)
        rt = dict(kind="root", status="refused", why="the ends have the same hybrid sign", bracket=[c["lo"], c["hi"]], width=c["hi"] - c["lo"], signs=[1.0, 1.0], robust=[True, True], lam_lin=None, lam_brent=None, n_eval=2, tol=1e-6, sec=200)
        return "import json, sys; open(r'%s', 'a').write(%r); print('root: status refused (the ends have the same hybrid sign)'); sys.exit(2)" % (OUT + f"/{tag}.jsonl", "".join(json.dumps(r) + chr(10) for r in (r1, r2, rt)))
    recs = []
    for i, (l, sg, role) in enumerate(((c["lo"], -1, "lo"), (c["hi"], 1, "hi"), (lam, 1, "interior"))):
        recs.append(dict(kind="eval", it=i, role=role, lam=l, sign=sg, ln=-4000.0 + i, dln=1e-5 if role != "interior" else 3e-2, robust=True, sec=100))
    recs.append(dict(kind="root", status="tol", why="", bracket=[lam - 5e-7, lam + 5e-7], width=1e-6, signs=[-1.0, 1.0], robust=[True, True], lam_lin=lam, lam_brent=lam + 5e-7, n_eval=3, tol=1e-6, sec=300))
    code = "import json; open(r'%s', 'a').write(%r); print('root: status tol (-), bracket fake')" % (OUT + f"/{tag}.jsonl", "".join(json.dumps(r) + "\n" for r in recs))
    return code


def cap_for(step, cap):
    try:
        for ln in open(OUT + "/cap_seconds.txt"):
            m = re.match(r"\s*(\w+)\s*=\s*(\d+)", ln)
            if m and m.group(1) == step:
                return int(m.group(2))
    except OSError:
        pass
    return cap


def run_capped(step, cmd, logf, cap, env, notify_at=None, fakecode=None):
    if FAKE:
        cmd = [PY, "-c", fakecode]
    p = subprocess.Popen(cmd, cwd=WTM if not FAKE else OUT, env=env, stdout=open(logf, "w"), stderr=subprocess.STDOUT, stdin=subprocess.DEVNULL, creationflags=0x00004000 | 0x08000000)
    say(f"{step}: started pid {p.pid}: {' '.join(cmd)[:420]} > {logf}")
    t0, notified = time.time(), False
    while True:
        rc = p.poll()
        if rc is not None:
            say(f"{step}: pid {p.pid} ended with exit {rc} after {time.time() - t0:.0f} s")
            return rc, time.time() - t0
        if notify_at and not notified and time.time() - t0 > notify_at:
            notified = True
            say(f"{step}: still running at {notify_at} s (pid {p.pid}); cap {cap} s; hc to t5")
            hc(f"the {step} (pid {p.pid}) is still running after {notify_at} s; its cap is {cap} s (cap_seconds.txt overrides it).")
        c2 = cap_for(step.split(":")[0], cap)
        if c2 != cap:
            say(f"{step}: cap changed from {cap} s to {c2} s (cap_seconds.txt)")
            cap = c2
        if time.time() - t0 > cap:
            r = sh(["taskkill", "/PID", str(p.pid), "/T", "/F"])
            say(f"{step}: CAP {cap} s: killed pid {p.pid} (and its children) by exact pid: {r.stdout.strip()} {r.stderr.strip()}")
            p.wait()
            return "killed at the cap", time.time() - t0
        time.sleep(15 if not FAKE else 0.2)


def tail(f, n=3):
    try:
        return " | ".join(l.strip() for l in open(f, errors="replace").read().strip().splitlines()[-n:])[:700]
    except OSError:
        return "(no log)"


if not FAKE:
    for c in CASES.values():
        for fn in (c["st"], c["cst"], c["root"] + ".jsonl"):
            if os.path.exists(OUT + "/" + fn):
                stop(f"{OUT}/{fn} exists already")
    samp = subprocess.Popen(["powershell", "-NoProfile", "-ExecutionPolicy", "Bypass", "-File", S + "/sample_driver_1112.ps1", "-Drv", str(os.getpid()), "-Out", OUT + "/rows/driver_samples.csv", "-Interval", "60"],
                            stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, creationflags=0x00004000 | 0x08000000)
    wat = subprocess.Popen([PY, "-u", S + "/k127_watch_alert_1112.py", str(os.getpid()), "driver"], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, stdin=subprocess.DEVNULL,
                           creationflags=0x00004000 | 0x08000000)
    kaw = subprocess.Popen([PY, "-u", S + "/keepawake_1112.py", str(os.getpid()), "driver", str(CAPS["chord"] * 5 + CAPS["iii"] * 2 + CAPS["iv"] * 2 + 3600)], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
                           stdin=subprocess.DEVNULL, creationflags=0x00004000 | 0x08000000)
    say(f"alert-only memory watcher pid {wat.pid} (kills nothing), sampler pid {samp.pid}, keep-awake helper pid {kaw.pid} (SetThreadExecutionState until this driver, pid {os.getpid()}, ends; power plan untouched)")
t00 = time.time()
ok = {}                                  # case -> chord acceptance
steps_of = {}
# ---- step 1: the four chords
for k, c in CASES.items():
    res = {}
    for role, mp, o in (("chord", c["map"], c["st"]), ("control", c["cmap"], c["cst"])):
        tag = f"chord_{k}" + ("" if role == "chord" else "_control")
        rc, sec = run_capped("chord:" + tag, chord_cmd(mp, o), OUT + f"/{tag}.log", CAPS["chord"], cenv, CAPS["chord"] // 2,
                             fakecode=fake_chord(mp, o, c["steps"] if (role == "chord" or (FAKE == "ctlfail" and k == "iii")) else c["steps"] + 37) if FAKE else None)
        mj = OUT + "/" + o.replace(".npy", ".map.json")
        meta = json.load(open(mj)) if rc == 0 and os.path.exists(mj) else None
        res[role] = (rc, sec, meta)
        say(f"{tag}: exit {rc}, {sec:.0f} s" + (f", map {meta['map']}, {meta['steps']} steps, |F| {meta['F']:.4e}, Delta {meta['Delta']:.13f}" if meta else f": {tail(OUT + f'/{tag}.log')}"))
    (rc1, _, m1), (rc2, _, m2) = res["chord"], res["control"]
    why = []
    if rc1 != 0 or not m1:
        why.append(f"the chord exited {rc1}")
    else:
        if m1["steps"] != c["steps"]:
            why.append(f"its map has {m1['steps']} steps, not {c['steps']}")
        if not m1["F"] <= 5e-10:
            why.append(f"|F| {m1['F']:.4e} > 5e-10")
    if rc2 != 0 or not m2:
        why.append(f"the control chord exited {rc2}")
    elif m2["steps"] == c["steps"]:
        why.append(f"the control ({c['cmap']}) gives {m2['steps']} steps, the same count: the count cannot tell maps apart")
    ok[k] = not why
    if not why:
        steps_of[k] = (m1["steps"], m1["F"], m2["steps"], m2["F"], m1["Delta"])
        cr, _ = run_capped("chord:coords_" + k, [PY, "-u", W, "coords", SVD, STATE, f"chord_{k}=" + OUT + "/" + c["st"]], OUT + f"/coords_{k}.log", 600, cenv, fakecode="print('coords fake')" if FAKE else None)
        dzv = np.load(OUT + "/" + c["st"]) - np.load(STATE)
        say(f"case {k} chord accepted: {m1['steps']} steps (wanted {c['steps']}), |F| {m1['F']:.4e} <= 5e-10; control {c['cmap']} gives {m2['steps']} steps (other than {c['steps']}), |F| {m2['F']:.4e}; |z_chord - z_R2| {np.linalg.norm(dzv):.4e}, dDelta {m1['Delta'] - float(np.load(STATE)[-1]):+.4e}; coords exit {cr}")
    else:
        say(f"case {k} chord NOT accepted: " + "; ".join(why))
parts = []
for k, c in CASES.items():
    parts.append(f"case {k}: " + (f"chord {steps_of[k][0]} steps (wanted {c['steps']}), |F| {steps_of[k][1]:.3e}; control {c['cmap']} {steps_of[k][2]} steps (other count: fires)" if ok[k] else "NOT accepted, its root is not run"))
hc("chords done: " + "; ".join(parts) + ". The roots run now, (iii) then (iv), 4 threads, cap 28800 s each.")

# ---- step 2: the roots
final = {}
for k, c in CASES.items():
    if not ok[k]:
        continue
    lo, hi, tag, wide = c["lo"], c["hi"], c["root"], False
    while True:
        rc, sec = run_capped(k, root_cmd(c, lo, hi, tag), OUT + f"/{tag}.log", CAPS[k], renv, NOTIFY[k], fakecode=fake_root(c, tag, wide) if FAKE else None)
        recs = [json.loads(l) for l in open(OUT + f"/{tag}.jsonl") if l.strip()] if os.path.exists(OUT + f"/{tag}.jsonl") else []
        root = next((r for r in reversed(recs) if r.get("kind") == "root"), None)
        if root and root["status"] == "refused" and "same hybrid sign" in (root["why"] or "") and not wide:
            say(f"case {k}: the bracket ({lo:g}, {hi:g}) does not bracket (the ends have the same hybrid sign): widened once by 2x to ({c['wlo']:g}, {c['whi']:g}), files {tag}_w")
            lo, hi, tag, wide = c["wlo"], c["whi"], tag + "_w", True
            continue
        break
    ev = [r for r in recs if r.get("kind") == "eval"]
    lines = [f"eval {r['it']} ({r['role']}) lam {r['lam']!r}: hybrid {r['sign']:+.0f} ln|det| {r['ln']:.10f} dln {r['dln'] if r['dln'] is None else format(r['dln'], '.2e')} robust {r['robust']}, {r.get('sec')} s" for r in ev]
    if root:
        lin = root["lam_lin"] if root["lam_lin"] is not None else float("nan")
        d, dl, dh = lin - c["ref"], root["bracket"][0] - c["ref"], root["bracket"][1] - c["ref"]
        lines.append(f"root: status {root['status']} ({root['why'] or '-'}), bracket [{root['bracket'][0]!r}, {root['bracket'][1]!r}] width {root['width']:.3e}, signs {root['signs']}, robust {root['robust']}, "
                     f"det-linear {root['lam_lin']!r}, Brent {root['lam_brent']!r}, {root['n_eval']} evaluations, {root['sec']} s")
        final[k] = dict(root=root, delta=d, dlo=dl, dhi=dh, rc=rc, sec=sec, wide=wide, lines=lines)
        if k == "iv":
            rd = ("no root (nan)" if d != d else "|delta| <= 1e-5: chord steps on one map are idempotent, the scatter is the map change's" if abs(d) <= 1e-5 else
                  ("|delta| >= 1e-3: the solver's strong-band convergence itself scatters the root" if abs(d) >= 1e-3 else "1e-5 < |delta| < 1e-3: neither bar of #1112"))
        else:
            rd = f"delta {d:+.4e} against #1110's +9.8e-3 (macm3: chord035 on R2's map from R0, +9.7664e-3): ratio {d / 9.7664e-3:+.3f}"
        final[k]["reading"] = rd
        say(f"case {k} root: exit {rc}, {sec:.0f} s; det-linear {lin:.10f}, delta {d:+.4e} against {c['ref_name']}; robust bracket [{root['bracket'][0]:.8f}, {root['bracket'][1]:.8f}] (delta {dl:+.4e} to {dh:+.4e}); reading: {rd}")
    else:
        final[k] = dict(root=None, rc=rc, sec=sec, wide=wide, lines=lines + ["no root record"], delta=None, reading="no root record")
        say(f"case {k} root: exit {rc}, {sec:.0f} s: no root record: {tail(OUT + f'/{tag}.log')}")
    for ln in lines:
        say(ln)
    if root:
        hc(f"case {k} {c['name']} root done (exit {rc}, {sec:.0f} s, status {root['status']}): det-linear {lin:.8f}, delta = root - {c['ref']} = {d:+.4e}; robust bracket [{root['bracket'][0]:.8f}, {root['bracket'][1]:.8f}] "
           f"(delta {dl:+.4e} to {dh:+.4e}), {root['n_eval']} evaluations{', bracket widened once' if wide else ''}. #1112's reading: {rd}. Lines: " + " | ".join(lines[-4:]))
    else:
        hc(f"case {k} root ended with exit {rc} after {sec:.0f} s and no root record; log tail: {tail(OUT + f'/{tag}.log')}")
total = time.time() - t00
summ = "; ".join(f"case {k}: " + (f"root {(v['root']['lam_lin'] if v['root']['lam_lin'] is not None else float('nan')):.8f} delta {v['delta']:+.4e} exit {v['rc']} {v['sec']:.0f} s" if v.get("root") else "no root") for k, v in final.items()) + f"; total {total:.0f} s"
open(OUT + "/summary_1112.txt", "w").write(summ + "\n" + "\n".join(f"{k}: {v['reading']}" for k, v in final.items()) + "\n")
say(summ)
hc(f"both cases ended: {summ}. Raw I1112-win after my next push.")
time.sleep(70 if not FAKE else 0)
say("w127_1112_driver.py done")
sys.exit(0)
