#!/usr/bin/env python3
"""Windows port of I1158-dh370/audit/audit_run.py (blob b081f259). Runs audit units (id, family, cmd, outputs, expected exit)
in private trees of solver/proof and compares each output with the stored file at the checkout's HEAD.

    audit_run_win.py UNITS_PY [--jobs=N] [--only=id,id] [--skip=id,id] [--timeout=1800] [--out=DIR]

Differences from the original (everything else, in particular every compare function, is unchanged):
  * paths come from the environment (AUDIT_WORK, AUDIT_CHECKOUT, AUDIT_PY) and results/ and new/ go to --out (default this folder);
  * no symlinks (this account has no privilege for them): the other entries of solver/ are directory junctions (hard links for
    files), and solver/proof is a copy, so a command can overwrite nothing of the work copy;
  * the command runs under Git's bash without nice and timeout; at the limit the exact bash pid is killed with its tree
    (taskkill /T /F), exit 124 as with timeout; PYTHONUTF8=1 so that logs are UTF-8 as on Linux;
  * a unit's "keep" list names files that are written fresh and copied to new/<id>/ without a comparison (intermediate
    records such as a mutated box's JSON);
  * WROTE and PATHS also mask this machine's own Windows path prefix, the masks the Linux original has for /home/....
A unit tree holds a copy of every entry of the work copy of solver/proof except the unit's declared outputs, so the
outputs are written as new files and every other file is read as stored. Outputs are copied to new/<id>/ and the result
goes to results/<id>.json.
"""
import concurrent.futures as cf
import importlib.util
import json
import os
import re
import shutil
import subprocess
import sys
import time
import _winapi

SCR = os.path.dirname(os.path.abspath(__file__))
WORK = os.environ.get("AUDIT_WORK", os.path.join(SCR, "..", "audit_work"))
REPO = os.path.join(WORK, "repo", "solver")
CHECKOUT = os.environ.get("AUDIT_CHECKOUT", os.path.expanduser("~/Source/choptuik-1158/solver/proof"))
UNITS = os.path.join(WORK, "units")
PY = os.environ.get("AUDIT_PY", os.path.expanduser("~/Source/venv-i800/bin/python"))
OUT = SCR                                                    # --out=DIR moves results/ and new/
BASH = r"C:\Program Files\Git\usr\bin\bash.exe"
sys.path.insert(0, CHECKOUT)
import step5_compare as sc  # noqa: E402

NUM = re.compile(r"[-+]?\d+\.?\d*(?:[eE][-+]?\d+)?")
TIM2 = re.compile(r"(?<![\w.])\d+(?:\.\d+)?s\b")        # "0.4s" progress times
HDR = re.compile(r"(?:/\S*/)?fixed_point_M\.py, sha256 [0-9a-f]+")   # path and hash of the start-data module
PATHS = re.compile(r"(?:/[\w.\-]+)+/solver/proof/|[A-Za-z]:[\\/](?:[\w.\-]+[\\/])*solver[\\/]proof[\\/]")   # the machine's own work-copy prefix
PYV = re.compile(r"\bpython 3\.\d+\.\d+")  # the interpreter's patch level is not a result
WROTE = re.compile(r"\b(wrote|saved) (/\S+|[A-Za-z]:[\\/]\S+)")  # a file path in the output line names the machine
WRAP = re.compile(r"^(\w+ exit -?\d+|exit -?\d+|\s+exit -?\d+|== .*|BATCH DONE)$")


TIMEKEY = re.compile(r"(^|[\W_])(sec|secs|seconds|elapsed|wall|time|timing)($|[\W_\d])")


def relmax(a, b):
    ta, tb = NUM.findall(a), NUM.findall(b)
    if len(ta) != len(tb):
        return None
    m = 0.0
    for x, y in zip(ta, tb):
        if x == y:
            continue
        try:
            fx, fy = float(x), float(y)
        except ValueError:
            return None
        d = abs(fx - fy) / max(abs(fx), abs(fy), 1e-300)
        m = max(m, d)
    return m


def cmp_json(new, old):
    a, b = sc.load_leaves(new), sc.load_leaves(old)
    a, b = ({k: v for k, v in d.items() if not TIMEKEY.search(str(k))} for d in (a, b))   # run times are not results
    keys = sorted(set(a) | set(b))
    diff = [k for k in keys if a.get(k) != b.get(k)]
    if not diff:
        return {"status": "equal", "leaves": len(keys)}
    mx, nonnum = 0.0, 0
    for k in diff:
        r = relmax(str(a.get(k)), str(b.get(k))) if k in a and k in b else None
        if r is None:
            nonnum += 1
        else:
            mx = max(mx, r)
    return {"status": "differs", "leaves": len(keys), "differ": len(diff), "max_rel": mx, "structural": nonnum,
            "example": diff[0]}


def _leaves(o, p=""):
    if isinstance(o, dict):
        for k, v in o.items():
            yield from _leaves(v, p + "/" + str(k))
    elif isinstance(o, list):
        for i, v in enumerate(o):
            yield from _leaves(v, p + f"[{i}]")
    else:
        yield p, o


def jsonl(path):
    """the lines of a log that is one JSON object per line, or None"""
    try:
        ls = [l for l in open(path).read().splitlines() if l.strip()]
        return [json.loads(l) for l in ls] if ls and all(l.lstrip().startswith("{") for l in ls) else None
    except Exception:  # noqa: BLE001
        return None


def cmp_jsonl(a, b):
    la = {f"{i}{k}": v for i, o in enumerate(a) for k, v in _leaves(o) if not TIMEKEY.search(k)}
    lb = {f"{i}{k}": v for i, o in enumerate(b) for k, v in _leaves(o) if not TIMEKEY.search(k)}
    keys = sorted(set(la) | set(lb))
    diff = [k for k in keys if la.get(k) != lb.get(k)]
    if not diff:
        return {"status": "equal", "leaves": len(keys), "kind": "JSON lines, run times ignored"}
    mx, nonnum = 0.0, 0
    for k in diff:
        r = relmax(str(la.get(k)), str(lb.get(k))) if k in la and k in lb else None
        if r is None:
            nonnum += 1
        else:
            mx = max(mx, r)
    return {"status": "differs", "leaves": len(keys), "differ": len(diff), "max_rel": mx, "structural": nonnum,
            "example": diff[0], "kind": "JSON lines"}


def cmp_text(new, old, skip_first=False, subset=False, rsubset=False):
    def lines(path):
        ls = sc.norm_text(path, False)
        if skip_first and ls and ls[0].startswith("# "):  # a dated header line, only some stored logs have one
            ls = ls[1:]
        return [PATHS.sub("", PYV.sub("python 3", WROTE.sub(r"\1 P", HDR.sub("fixed_point_M.py, sha256 H", TIM2.sub("Ts", x))))) for x in ls
                if not WRAP.match(x)]
    a, b = lines(new), lines(old)
    a = [x.rstrip() for x in a if x.strip()]
    b = [x.rstrip() for x in b if x.strip()]
    if rsubset:
        sa = set(a)
        miss = [x for x in b if x not in sa]
        return {"status": "equal" if not miss else "differs", "lines": len(b), "new_lines": len(a), "differ": len(miss),
                "kind": "every stored line is in main's output (the stored log is a filtered subset)",
                "example": miss[0][:160] if miss else ""}
    if subset:
        sb = set(b)
        miss = [x for x in a if x not in sb]
        return {"status": "equal" if not miss else "differs", "lines": len(a), "differ": len(miss),
                "example": miss[0][:160] if miss else ""}
    if a == b:
        return {"status": "equal", "lines": len(a)}
    kind = ""
    if a[:len(b)] == b:
        kind = f"stored is a prefix: main prints {len(a) - len(b)} more lines"
    elif b[:len(a)] == a:
        kind = f"main's output is a prefix: stored has {len(b) - len(a)} more lines"
    nd, mx, nonnum, ex = 0, 0.0, 0, ""
    for i in range(max(len(a), len(b))):
        x = a[i] if i < len(a) else ""
        y = b[i] if i < len(b) else ""
        if x == y:
            continue
        nd += 1
        r = relmax(x, y) if x and y else None
        if r is None:
            nonnum += 1
        else:
            mx = max(mx, r)
        if not ex:
            ex = f"line {i + 1}: new {x[:90]!r} stored {y[:90]!r}"
    return {"status": "differs", "lines": len(b), "new_lines": len(a), "differ": nd, "max_rel": mx, "structural": nonnum,
            "example": ex, "kind": kind}


def cmp_npz(new, old):
    import numpy as np
    a, b = np.load(new), np.load(old)
    if sorted(a.files) != sorted(b.files):
        return {"status": "differs", "differ": 1, "structural": 1, "example": "array names"}
    nd, mx = 0, 0.0
    for k in a.files:
        x, y = a[k], b[k]
        if x.shape != y.shape:
            nd += 1
            mx = max(mx, 1.0)
        elif not np.array_equal(x, y, equal_nan=True):
            nd += 1
            with np.errstate(all="ignore"):
                mx = max(mx, float(np.nanmax(np.abs(x - y) / np.maximum(np.maximum(np.abs(x), np.abs(y)), 1e-300))))
    return {"status": "equal" if not nd else "differs", "leaves": len(a.files), "differ": nd, "max_rel": mx,
            "kind": "npz arrays"}


def compare(new, old, opts):
    if not os.path.exists(new):
        return {"status": "no output"}
    if not os.path.exists(old):
        return {"status": "no stored file"}
    if new.endswith(".npz"):
        return cmp_npz(new, old)
    if new.endswith(".json") and not opts.get("text"):
        try:
            return cmp_json(new, old)
        except Exception as e:  # noqa: BLE001
            return {"status": "json error", "error": str(e)[:200]}
    ja, jb = jsonl(new), jsonl(old)
    if ja is not None and jb is not None and len(ja) == len(jb) and not (opts.get("subset") or opts.get("rsubset")):
        return cmp_jsonl(ja, jb)
    return cmp_text(new, old, opts.get("skip_first", False), opts.get("subset", False), opts.get("rsubset", False))


def build_tree(u, outs):
    root = os.path.join(UNITS, u["id"])
    if os.path.exists(root):
        shutil.rmtree(root)
    proof = os.path.join(root, "solver", "proof")
    os.makedirs(proof)
    for e in os.listdir(REPO):
        if e != "proof":
            s, d = os.path.join(REPO, e), os.path.join(root, "solver", e)
            if os.path.isdir(s):
                _winapi.CreateJunction(os.path.abspath(s), os.path.abspath(d))
            else:
                os.link(s, d)
    skip = {}
    for o in outs:
        skip.setdefault(os.path.dirname(o), set()).add(os.path.basename(o))

    def fill(rel):
        src, dst = os.path.join(REPO, "proof", rel), os.path.join(proof, rel)
        os.makedirs(dst, exist_ok=True)
        for e in os.listdir(src):
            r = os.path.join(rel, e) if rel else e
            if e in skip.get(rel, ()):
                continue
            if any(o.startswith(r + "/") for o in outs):
                fill(r)
            elif os.path.isdir(os.path.join(src, e)):
                shutil.copytree(os.path.join(src, e), os.path.join(dst, e))
            else:
                shutil.copy2(os.path.join(src, e), os.path.join(dst, e))
    fill("")
    return root, proof


def kill_tree(pid):
    subprocess.run(["taskkill", "/T", "/F", "/PID", str(pid)], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)


def run_unit(u, timeout):
    keep = list(u.get("keep", []))
    outs = [o if isinstance(o, str) else o[0] for o in u["outs"]] + keep
    root, proof = build_tree(u, outs)
    env = dict(os.environ, OPENBLAS_NUM_THREADS="1", OMP_NUM_THREADS="1", PY=PY, PYTHONHASHSEED="0", PYTHONUTF8="1",
               PATH=r"C:\Program Files\Git\usr\bin;C:\Program Files\Git\mingw64\bin;" + os.environ.get("PATH", ""))
    t0 = time.time()
    lim = min(timeout, u.get("limit", timeout))
    log = os.path.join(proof, "_unit_stderr.txt")
    with open(log, "w") as lf:
        p = subprocess.Popen([BASH, "-c", u["cmd"]], cwd=proof, env=env, stdout=lf, stderr=subprocess.STDOUT)
        try:
            rc = p.wait(timeout=lim)
        except subprocess.TimeoutExpired:
            kill_tree(p.pid)                 # the exact pid of this unit's bash, with its tree
            p.wait()
            rc = 124
    sec = time.time() - t0
    res = {"id": u["id"], "fam": u["fam"], "cmd": u["cmd"], "exit": rc, "expected_exit": u.get("exp", 0),
           "sec": round(sec, 1), "timed_out": rc == 124, "files": {}}
    dst = os.path.join(OUT, "new", u["id"])
    os.makedirs(dst, exist_ok=True)
    for k in keep:                                  # written fresh, kept, not compared
        if os.path.exists(os.path.join(proof, k)):
            shutil.copy(os.path.join(proof, k), os.path.join(dst, "keep__" + k.replace("/", "__")))
    for o in u["outs"]:
        name, stored, opts = (o, o, {}) if isinstance(o, str) else (o[0], o[1] if len(o) > 1 and o[1] else o[0],
                                                                      o[2] if len(o) > 2 else {})
        newp = os.path.join(proof, name)
        if os.path.exists(newp):
            shutil.copy(newp, os.path.join(dst, name.replace("/", "__")))
        res["files"][stored] = compare(newp, os.path.join(CHECKOUT, stored), opts)
    shutil.copy(log, os.path.join(dst, "_unit_stderr.txt"))
    os.makedirs(os.path.join(OUT, "results"), exist_ok=True)
    json.dump(res, open(os.path.join(OUT, "results", u["id"] + ".json"), "w"), indent=1)
    shutil.rmtree(root)
    return res


def main():
    global OUT
    spec = importlib.util.spec_from_file_location("units", sys.argv[1])
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    opt = {a.split("=", 1)[0][2:]: a.split("=", 1)[1] for a in sys.argv[2:] if a.startswith("--") and "=" in a}
    if "out" in opt:
        OUT = os.path.abspath(opt["out"])
    units = m.UNITS
    if "only" in opt:
        units = [u for u in units if u["id"] in opt["only"].split(",")]
    if "skip" in opt:
        units = [u for u in units if u["id"] not in opt["skip"].split(",")]
    units = [u for u in units if not os.path.exists(os.path.join(OUT, "results", u["id"] + ".json"))]
    first = getattr(m, "FIRST", [])
    units.sort(key=lambda u: first.index(u["id"]) if u["id"] in first else len(first))
    jobs, timeout = int(opt.get("jobs", 4)), int(opt.get("timeout", 1800))
    print(time.strftime("%H:%M:%S", time.gmtime()), "units", len(units), flush=True)
    with cf.ThreadPoolExecutor(jobs) as ex:
        futs = {ex.submit(run_unit, u, timeout): u for u in units}
        for f in cf.as_completed(futs):
            r = f.result()
            st = {k: v["status"] for k, v in r["files"].items()}
            print(time.strftime("%H:%M:%S", time.gmtime()), r["id"], "exit", r["exit"], f"{r['sec']}s",
                  sorted(set(st.values())), flush=True)


if __name__ == "__main__":
    main()
