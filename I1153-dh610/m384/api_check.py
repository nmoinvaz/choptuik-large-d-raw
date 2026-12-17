#!/usr/bin/env python3
"""api_check.py HP [--extra="FLAGS"] [--rev=REV [--driver_rev=REV2]] [--ignore=A,B] [--mutate=drop:NAME] : does the python that runs it (its
hpkernel, with PYTHONPATH's overlay if any) offer everything the worktree's solve scripts call? Run before any solve, so that a
build that lacks something stops the driver at once, not inside a Newton call an hour in.

Needed, from HP (the worktree's hp folder): the scripts i1153/pilot.py and i1274/rii.py and the hp-local modules they import
(recursively), and the hpkernel driver in use (its file is scanned too, since an overlay driver may call kernel methods an
older kernel lacks):
  - every name they import from hpkernel.driver or hpkernel, and every keyword they pass to a driver function;
  - every method they call (x.name(...)) that is a method of the worktree's Solver (the `impl Solver` block of
    HP/src/python.rs). A name probed with hasattr or getattr is optional: reported, not required.
  - --extra: the pilot flags of the run; --junk_sigma_floor needs driver.junk_subspace to take sigma_floor.
Offered: live (default), the imported hpkernel's Solver and driver (inspect.signature for keywords); with --rev, the
python.rs and driver.py of that commit of HP's repository (git show), the driver from --driver_rev when given (an overlay).
--ignore names gaps the caller has shown unreachable (as "Solver.mode_lu" or "driver.junk_subspace(sigma_floor=)"); each is
printed as ignored. Prints one line per missing name and "API yes" or "API no: ..."; exit 0 or 1. --mutate=drop:NAME removes NAME from what is
offered and must fail (the control).
"""
import ast
import inspect
import os
import re
import subprocess
import sys

SCRIPTS = ("i1153/pilot.py", "i1274/rii.py")


def solver_methods(src):
    """the fn names of the `impl Solver {` block of python.rs"""
    out, inside = set(), False
    for line in src.splitlines():
        if re.match(r"^impl Solver \{", line):
            inside = True
            continue
        if inside and line.startswith("}"):
            inside = False
        if inside:
            m = re.match(r"^\s+(?:pub\s+)?fn\s+([a-z_0-9]+)\s*[<(]", line)
            if m:
                out.add(m.group(1))
    return out


def local_module(hp, base, name):
    for d in (os.path.dirname(base), hp, os.path.join(hp, "i1153"), os.path.join(hp, "i1274")):
        p = os.path.join(d, name.split(".")[0] + ".py")
        if os.path.isfile(p):
            return p
    return None


def scan(hp, files):
    """(driver names, hpkernel names, method calls, optional names, driver keywords {fn: set}) over files and their
    hp-local imports"""
    seen, todo = set(), list(files)
    drv_names, hk_names, calls, optional, kw = set(), set(), set(), set(), {}
    while todo:
        f = todo.pop()
        if f in seen or f is None:
            continue
        seen.add(f)
        tree = ast.parse(open(f).read(), f)
        aliases = set()
        for n in ast.walk(tree):
            if isinstance(n, ast.ImportFrom) and n.module:
                if n.module == "hpkernel.driver":
                    drv_names |= {a.name for a in n.names}
                elif n.module == "hpkernel":
                    for a in n.names:
                        (aliases.add(a.asname or a.name) if a.name == "driver" else hk_names.add(a.name))
                elif n.level == 0:
                    todo.append(local_module(hp, f, n.module))
            elif isinstance(n, ast.Import):
                for a in n.names:
                    if a.name == "hpkernel.driver":
                        aliases.add(a.asname or "hpkernel.driver")
                    elif a.name != "hpkernel":
                        todo.append(local_module(hp, f, a.name))
            elif isinstance(n, ast.Call):
                fn = n.func
                if isinstance(fn, ast.Name) and fn.id in ("hasattr", "getattr") and len(n.args) >= 2 \
                        and isinstance(n.args[1], ast.Constant) and isinstance(n.args[1].value, str):
                    optional.add(n.args[1].value)
                if isinstance(fn, ast.Attribute):
                    calls.add(fn.attr)
                name = fn.id if isinstance(fn, ast.Name) else None
                if isinstance(fn, ast.Attribute) and isinstance(fn.value, ast.Name) and fn.value.id in aliases:
                    name = fn.attr
                    drv_names.add(fn.attr)
                if name:
                    kw.setdefault(name, set()).update(k.arg for k in n.keywords if k.arg)
        for n in ast.walk(tree):  # hpkernel.driver.X and drv.X attribute reads
            if isinstance(n, ast.Attribute) and isinstance(n.value, ast.Name) and n.value.id in aliases:
                drv_names.add(n.attr)
    kw = {k: v for k, v in kw.items() if k in drv_names}
    return drv_names, hk_names, calls, optional, kw, sorted(seen)


def offered_static(hp, rev, driver_rev):
    git = lambda path, r: subprocess.run(["git", "-C", hp, "show", f"{r}:hp/{path}"], capture_output=True, text=True,  # noqa: E731
                                         check=True).stdout
    rs = git("src/python.rs", rev)
    dsrc = git("python/hpkernel/driver.py", driver_rev or rev)
    t = ast.parse(dsrc)
    defs = {}
    for n in t.body:
        if isinstance(n, (ast.FunctionDef, ast.ClassDef)):
            if isinstance(n, ast.FunctionDef):
                a = n.args
                defs[n.name] = (set(x.arg for x in a.args + a.kwonlyargs), a.kwarg is not None)
            else:
                defs[n.name] = (None, True)
        elif isinstance(n, ast.Assign):
            for tg in n.targets:
                if isinstance(tg, ast.Name):
                    defs[tg.id] = (None, True)
        elif isinstance(n, (ast.Import, ast.ImportFrom)):
            for al in n.names:
                defs[(al.asname or al.name).split(".")[0]] = (None, True)
    return solver_methods(rs), defs, dsrc, f"git {rev}" + (f", driver {driver_rev}" if driver_rev else "")


def offered_live():
    import hpkernel
    import hpkernel.driver as d
    meth = set()
    for v in vars(hpkernel).values():
        if isinstance(v, type):
            meth |= {m for m in dir(v) if not m.startswith("__")}
    defs = {}
    for k, v in vars(d).items():
        if callable(v) and not isinstance(v, type):
            try:
                ps = inspect.signature(v).parameters.values()
                defs[k] = ({p.name for p in ps}, any(p.kind == p.VAR_KEYWORD for p in ps))
            except (TypeError, ValueError):
                defs[k] = (None, True)
        else:
            defs[k] = (None, True)
    hk = set(vars(hpkernel))
    return meth, defs, open(d.__file__).read(), f"live {hpkernel.__file__}, driver {d.__file__}", hk


def main():
    a = [x for x in sys.argv[1:] if not x.startswith("--")]
    opt = {x.split("=")[0][2:]: (x.split("=", 1)[1] if "=" in x else "") for x in sys.argv[1:] if x.startswith("--")}
    if not a:
        sys.exit(__doc__)
    hp = os.path.abspath(a[0])
    main_methods = solver_methods(open(os.path.join(hp, "src", "python.rs")).read()) if os.path.isfile(
        os.path.join(hp, "src", "python.rs")) else set()
    if "rev" in opt:
        meth, defs, dsrc, what = offered_static(hp, opt["rev"], opt.get("driver_rev"))
        hk = None
    else:
        meth, defs, dsrc, what, hk = offered_live()
    drop = opt.get("mutate", "")
    if drop.startswith("drop:"):
        n = drop[5:]
        meth.discard(n)
        defs.pop(n, None)
        if hk is not None:
            hk.discard(n)
    tmp = os.path.join(os.environ.get("TMPDIR", "/tmp"), f"api_check_driver_{os.getpid()}.py")
    open(tmp, "w").write(dsrc)
    try:
        drv_names, hk_names, calls, optional, kw, files = scan(hp, [os.path.join(hp, s) for s in SCRIPTS] + [tmp])
    finally:
        os.unlink(tmp)
    need_m = (calls & main_methods) if main_methods else set()
    bad = []
    for n in sorted(need_m - meth):
        (print(f"optional, absent: Solver.{n} (probed with hasattr/getattr)") if n in optional else bad.append(f"Solver.{n}"))
    for n in sorted(drv_names - set(defs)):
        bad.append(f"driver.{n}")
    for fn, ks in sorted(kw.items()):
        if fn in defs and defs[fn][0] is not None and not defs[fn][1]:
            for k in sorted(ks - defs[fn][0]):
                bad.append(f"driver.{fn}({k}=)")
    if "--junk_sigma_floor" in opt.get("extra", ""):
        j = defs.get("junk_subspace")
        if not j or (j[0] is not None and "sigma_floor" not in j[0] and not j[1]):
            bad.append("driver.junk_subspace(sigma_floor=)")
    if hk is not None:
        bad += [f"hpkernel.{n}" for n in sorted(hk_names - hk)]
    bad = list(dict.fromkeys(bad))
    ign = [x for x in opt.get("ignore", "").split(",") if x]
    for b in [b for b in bad if b in ign]:
        print(f"ignored: {b} (named by --ignore)")
    bad = [b for b in bad if b not in ign]
    for b in bad:
        print(f"missing: {b}")
    print(f"offered: {what}; scanned {len(files) - 1} files of {hp} and the driver; {len(need_m)} Solver methods, "
          f"{len(drv_names)} driver names, {sum(len(v) for v in kw.values())} driver keywords needed")
    print("API yes" if not bad else f"API no: {len(bad)} missing ({', '.join(bad[:6])}{', ...' if len(bad) > 6 else ''})")
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
