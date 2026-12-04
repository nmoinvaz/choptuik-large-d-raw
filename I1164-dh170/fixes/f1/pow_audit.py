"""python3 pow_audit.py OUT.json script.py args...: runs the script with every `a ** b` of the modules under the current directory
replaced by a call that records (file, line, type of b), then writes the counts to OUT.json"""
import ast, atexit, collections, importlib.abc, importlib.machinery, json, os, sys

ROOT = os.getcwd()
REC = collections.Counter()


def _pw(a, b, loc):
    REC[(loc, type(b).__module__ + "." + type(b).__name__, type(a).__module__ + "." + type(a).__name__)] += 1
    return a ** b


class T(ast.NodeTransformer):
    def __init__(self, name):
        self.name = name

    def visit_BinOp(self, n):
        self.generic_visit(n)
        if isinstance(n.op, ast.Pow):
            c = ast.Call(ast.Name("_pw_", ast.Load()), [n.left, n.right, ast.Constant(f"{self.name}:{n.lineno}")], [])
            return ast.copy_location(c, n)
        return n


def xform(src, path):
    name = os.path.relpath(path, ROOT)
    tree = T(name).visit(ast.parse(src, path))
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
builtins._pw_ = _pw
out, script = sys.argv[1], sys.argv[2]
sys.argv = sys.argv[2:]
sys.path.insert(0, os.path.dirname(os.path.abspath(script)))


def dump():
    json.dump([[*k, v] for k, v in REC.items()], open(out, "w"))


atexit.register(dump)
g = {"__name__": "__main__", "__file__": os.path.abspath(script)}
try:
    exec(xform(open(script).read(), os.path.abspath(script)), g)
except SystemExit as e:
    dump()
    raise
