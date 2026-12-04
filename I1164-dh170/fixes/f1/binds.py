"""for each left site: where the names of its exponent are bound in the enclosing function"""
import ast, sys, os, subprocess
sys.path.insert(0, os.getcwd())
import check_la_sites as C
out = subprocess.run([sys.executable, "check_la_sites.py"], capture_output=True, text=True).stdout.splitlines()
sites = []
for l in out:
    if l.startswith("SITE LEFT: ") and "not proved int" in l:
        f, rest = l[len("SITE LEFT: "):].split(":", 1)
        line = int(rest.split()[0]); fn = rest.split(" in ", 1)[1].split(":", 1)[0]
        sites.append((f, line, fn))
by = {}
for f, line, fn in sites:
    by.setdefault(f, []).append((line, fn))
want = set(sys.argv[1:])
for f, lst in sorted(by.items()):
    if want and f not in want: continue
    src = open(f).read(); tree = ast.parse(src); lines = src.splitlines()
    funcs = {n.name: n for n in ast.walk(tree) if isinstance(n, (ast.FunctionDef,))}
    for line, fn in lst:
        scope = funcs.get(fn, tree)
        node = next((n for n in ast.walk(scope) if isinstance(n, ast.BinOp) and isinstance(n.op, ast.Pow) and n.lineno == line), None)
        if node is None: continue
        names = {n.id for n in ast.walk(node.right) if isinstance(n, ast.Name)}
        print(f"--- {f}:{line} in {fn}: {ast.unparse(node)[:80]}")
        if isinstance(scope, ast.FunctionDef):
            args = [a.arg for a in scope.args.args]
            print("   params:", args)
        seen = set()
        for nm in sorted(names):
            for nd in ast.walk(scope):
                if isinstance(nd, ast.Assign) and any(isinstance(n, ast.Name) and n.id == nm for t in nd.targets for n in ast.walk(t)):
                    t = f"   {nm} = {ast.unparse(nd.value)[:90]}  (line {nd.lineno})"
                    if t not in seen: seen.add(t); print(t)
                elif isinstance(nd, (ast.For, ast.comprehension)) and any(isinstance(n, ast.Name) and n.id == nm for n in ast.walk(nd.target)):
                    t = f"   {nm} for-in {ast.unparse(nd.iter)[:90]}"
                    if t not in seen: seen.add(t); print(t)
