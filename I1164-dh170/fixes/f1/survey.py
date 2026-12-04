import ast, sys, collections
sys.path.insert(0, ".")
import check_la_sites as C

def int_names(fn):
    """names bound only to ints in a function: range / enumerate loop targets, int(...) / len(...) / int arithmetic"""
    good, bad = set(), set()
    def is_int(e):
        if isinstance(e, ast.Constant): return isinstance(e.value, int) and not isinstance(e.value, bool)
        if isinstance(e, ast.Name): return e.id in good
        if isinstance(e, ast.UnaryOp): return is_int(e.operand) and isinstance(e.op, (ast.USub, ast.UAdd))
        if isinstance(e, ast.BinOp) and isinstance(e.op, (ast.Add, ast.Sub, ast.Mult, ast.FloorDiv, ast.Mod)):
            return is_int(e.left) and is_int(e.right)
        if isinstance(e, ast.Call) and isinstance(e.func, ast.Name) and e.func.id in ("int", "len", "round") and (e.func.id != "round" or len(e.args) == 1): return True
        if isinstance(e, ast.IfExp): return is_int(e.body) and is_int(e.orelse)
        return False
    for _ in range(3):
        for nd in ast.walk(fn):
            if isinstance(nd, (ast.For, ast.comprehension)):
                it, tg = nd.iter, nd.target
                if isinstance(it, ast.Call) and getattr(it.func, "id", "") == "range" and isinstance(tg, ast.Name): good.add(tg.id)
                elif isinstance(it, ast.Call) and getattr(it.func, "id", "") == "enumerate" and isinstance(tg, ast.Tuple) and isinstance(tg.elts[0], ast.Name): good.add(tg.elts[0].id)
            elif isinstance(nd, ast.Assign) and len(nd.targets) == 1 and isinstance(nd.targets[0], ast.Name):
                (good if is_int(nd.value) else bad).add(nd.targets[0].id)
            elif isinstance(nd, ast.AugAssign) and isinstance(nd.target, ast.Name):
                if not is_int(nd.value): bad.add(nd.target.id)
        good -= bad
    return is_int
files = C.discover()
cnt = collections.Counter(); ex = {}
for f, tree in sorted(files.items()):
    name = C.rel(f)
    funcs = [n for n in ast.walk(tree) if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef))]
    def owner(nd):
        best = None
        for fn in funcs:
            if fn.lineno <= nd.lineno <= fn.end_lineno and (best is None or fn.lineno >= best.lineno): best = fn
        return best
    for nd in ast.walk(tree):
        if isinstance(nd, ast.BinOp) and isinstance(nd.op, ast.Pow) or isinstance(nd, ast.AugAssign) and isinstance(nd.op, ast.Pow):
            e = nd.right if isinstance(nd, ast.BinOp) else nd.value
            b = nd.left if isinstance(nd, ast.BinOp) else nd.target
            fn = owner(nd)
            isint = int_names(fn)(e) if fn else int_names(tree)(e)
            if not isint and C.pow_kind(b, e) is None:   # new
                key = (name, fn.name if fn else "<module>")
                cnt[key] += 1; ex.setdefault(key, []).append((nd.lineno, ast.unparse(nd)[:60]))
print(len(cnt), "functions,", sum(cnt.values()), "sites not already flagged")
for k, v in sorted(cnt.items()): print(v, k, ex[k][0])
