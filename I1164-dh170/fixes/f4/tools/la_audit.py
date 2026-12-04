"""python3 la_audit.py OUT.json script.py args...: runs the script with every `la.<fn>(...)` of the modules under the current
directory (fn one of sin cos exp cexp log pow_pos pow_arb gamma hypgeom_u) replaced by a call that also forms the old path's value
(the ball method, as in numpy mode) and records per site: calls, the largest radius of an argument, the largest radius of the
result over the old path's radius (re and im parts, where the old radius is positive), and the calls whose two results do not
overlap. The script's own result is la's, unchanged. Writes [[site, fn, calls, max_arg_radius, max_ratio, no_overlap, old_path_errors]]"""
import ast, atexit, importlib.machinery, json, os, sys

ROOT = os.getcwd()
REC = {}
FNS = ("sin", "cos", "exp", "cexp", "log", "pow_pos", "pow_arb", "gamma", "hypgeom_u")


def parts(x):
    if type(x).__name__ == "acb":
        return [x.real, x.imag]
    return [x] if type(x).__name__ == "arb" else []


def rad(x):
    return max([float(p.rad()) for p in parts(x)] or [0.0])


def old(fn, args, kw):
    from flint import acb
    if fn in ("sin", "cos", "exp", "log", "gamma"):
        return getattr(args[0], fn if fn != "exp" else "exp")()
    if fn == "cexp":
        return args[0].exp()
    if fn == "pow_pos":
        return acb(args[0]) ** args[1]
    if fn == "pow_arb":
        return args[0] ** args[1]
    if fn == "hypgeom_u":
        a, c, z = args
        return (z if isinstance(z, acb) else acb(z)).hypgeom_u(a, c)


def _la_(fn, loc, *args, **kw):
    import la
    r = getattr(la, fn)(*args, **kw)
    e = REC.setdefault((loc, fn), [0, 0.0, 0.0, 0, 0])
    e[0] += 1
    e[1] = max([e[1]] + [rad(a) for a in args])
    try:
        o = old(fn, args, kw)
        ps, qs = parts(r) if not isinstance(r, (int, float)) else [], parts(o) if not isinstance(o, (int, float)) else []
        for p, q in zip(ps, qs):
            if float(q.rad()) > 0:
                e[2] = max(e[2], float(p.rad()) / float(q.rad()))
        if not r.overlaps(o):
            e[3] += 1
    except Exception as ex:
        e[4] += 1
    return r


class T(ast.NodeTransformer):
    def __init__(self, name):
        self.name = name

    def visit_Call(self, n):
        self.generic_visit(n)
        f = n.func
        if isinstance(f, ast.Attribute) and isinstance(f.value, ast.Name) and f.value.id == "la" and f.attr in FNS:
            c = ast.Call(ast.Name("_la_", ast.Load()), [ast.Constant(f.attr), ast.Constant(f"{self.name}:{n.lineno}")] + list(n.args), n.keywords)
            return ast.copy_location(c, n)
        return n


def xform(src, path):
    tree = T(os.path.relpath(path, ROOT)).visit(ast.parse(src, path))
    ast.fix_missing_locations(tree)
    return compile(tree, path, "exec")


class L(importlib.machinery.SourceFileLoader):
    def source_to_code(self, data, path, *, _optimize=-1):
        if os.path.abspath(path).startswith(ROOT) and "site-packages" not in path and os.path.basename(path) not in ("la.py", "detla.py"):
            return xform(data, path)
        return super().source_to_code(data, path, _optimize=_optimize)


_hook = importlib.machinery.FileFinder.path_hook((L, [".py"]))


def _ours(path):
    if not os.path.abspath(path).startswith(ROOT) or "site-packages" in path:
        raise ImportError
    return _hook(path)


sys.path_hooks.insert(0, _ours)
sys.path_importer_cache.clear()
import builtins
builtins._la_ = _la_
out, script = sys.argv[1], sys.argv[2]
sys.argv = sys.argv[2:]
sys.path.insert(0, os.path.dirname(os.path.abspath(script)))


def dump():
    json.dump([[*k, *v] for k, v in sorted(REC.items())], open(out, "w"))


atexit.register(dump)
g = {"__name__": "__main__", "__file__": os.path.abspath(script)}
try:
    exec(xform(open(script).read(), os.path.abspath(script)), g)
except SystemExit:
    dump()
    raise
