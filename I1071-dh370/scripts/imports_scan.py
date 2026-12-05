import ast, sys, os, importlib.util
root = os.getcwd()
files = [l.strip() for l in open(sys.argv[1]) if l.strip().endswith('.py')]
# every directory holding a tracked .py is a possible sys.path entry (scripts add hp/ etc. by sys.path.insert)
import subprocess
tracked = subprocess.run(['git','ls-files','*.py'],capture_output=True,text=True).stdout.split()
mods = {}
for t in tracked:
    mods.setdefault(os.path.splitext(os.path.basename(t))[0], []).append(os.path.dirname(t))
miss = {}
for f in files:
    try: tree = ast.parse(open(f).read())
    except Exception as e: print('PARSE', f, e); continue
    d = os.path.dirname(f)
    for n in ast.walk(tree):
        names = []
        if isinstance(n, ast.Import): names = [a.name.split('.')[0] for a in n.names]
        elif isinstance(n, ast.ImportFrom) and n.level == 0 and n.module: names = [n.module.split('.')[0]]
        for m in names:
            if m in sys.stdlib_module_names: continue
            if os.path.exists(os.path.join(d, m + '.py')) or os.path.isdir(os.path.join(d, m)): continue
            if importlib.util.find_spec(m) is not None: continue
            where = mods.get(m)
            miss.setdefault((f, m), where)
for (f, m), where in sorted(miss.items()):
    print(f"{f}: {m} ->", ("in " + ", ".join(where)) if where else "NOT IN REPO, not installed")
