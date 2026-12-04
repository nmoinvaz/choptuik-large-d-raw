"""python3 call_audit.py OUT.json NAMES script.py args...: runs the script with every `X.<name>(...)` of the modules under the
current directory (name in NAMES, comma separated) replaced by a call that first records (file, line, name, type of X, the
largest radius of X and of every argument that is a ball), then writes the table to OUT.json"""
import ast, atexit, collections, importlib.machinery, json, os, sys

ROOT = os.getcwd()
REC = {}


def rad(x):
    r = getattr(x, "rad", None)
    try:
        if callable(r):
            return float(r().upper()) if hasattr(r(), "upper") else float(r())
        if hasattr(x, "real") and hasattr(x, "imag") and hasattr(x.real, "rad"):
            return max(float(x.real.rad()), float(x.imag.rad()))
    except Exception:
        return None
    return None


def radmax(x):
    try:
        if hasattr(x, "real") and hasattr(x, "imag") and type(x).__name__ == "acb":
            return max(float(x.real.rad()), float(x.imag.rad()))
        if type(x).__name__ == "arb":
            return float(x.rad())
    except Exception:
        pass
    return None


def _rc(x, name, loc, *args):
    key = (loc, name, type(x).__module__ + "." + type(x).__name__)
    rs = [radmax(x)] + [radmax(a) for a in args]
    rs = [r for r in rs if r is not None]
    m = max(rs) if rs else None
    e = REC.setdefault(key, [0, None])
    e[0] += 1
    if m is not None:
        e[1] = m if e[1] is None else max(e[1], m)
    return x


class T(ast.NodeTransformer):
    def __init__(self, name, names):
        self.name, self.names = name, names

    def visit_Call(self, n):
        self.generic_visit(n)
        f = n.func
        if isinstance(f, ast.Attribute) and f.attr in self.names:
            rc = ast.Call(ast.Name("_rc_", ast.Load()), [f.value, ast.Constant(f.attr), ast.Constant(f"{self.name}:{n.lineno}")] + list(n.args), [])
            n.func = ast.Attribute(ast.copy_location(rc, n), f.attr, ast.Load())
        return n


NAMES = set(sys.argv[2].split(","))


def xform(src, path):
    tree = T(os.path.relpath(path, ROOT), NAMES).visit(ast.parse(src, path))
    ast.fix_missing_locations(tree)
    return compile(tree, path, "exec")


class L(importlib.machinery.SourceFileLoader):
    def source_to_code(self, data, path, *, _optimize=-1):
        if os.path.abspath(path).startswith(ROOT) and "site-packages" not in path:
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
builtins._rc_ = _rc
out, script = sys.argv[1], sys.argv[3]
sys.argv = sys.argv[3:]
sys.path.insert(0, os.path.dirname(os.path.abspath(script)))


def dump():
    json.dump([[*k, *v] for k, v in REC.items()], open(out, "w"))


atexit.register(dump)
g = {"__name__": "__main__", "__file__": os.path.abspath(script)}
try:
    exec(xform(open(script).read(), os.path.abspath(script)), g)
except SystemExit:
    dump()
    raise
