import json, sys
def walk(a, b, path, out):
    if isinstance(a, dict) and isinstance(b, dict):
        for k in set(a) | set(b):
            if k in a and k in b: walk(a[k], b[k], path + '/' + str(k), out)
            else: out.append((path + '/' + str(k), 'missing'))
    elif isinstance(a, list) and isinstance(b, list):
        if len(a) != len(b): out.append((path, 'length'))
        for i, (x, y) in enumerate(zip(a, b)): walk(x, y, path + f'[{i}]', out)
    elif isinstance(a, bool) or isinstance(b, bool) or isinstance(a, str) or a is None or b is None:
        if a != b: out.append((path, f'{a!r} vs {b!r}'))
    elif isinstance(a, (int, float)) and isinstance(b, (int, float)):
        if a != b: out.append((path, abs(a - b) / max(abs(a), abs(b), 1e-300)))
a = json.load(open(sys.argv[1])); b = json.load(open(sys.argv[2]))
out = []; walk(a, b, '', out)
n = sum(1 for _ in __import__('itertools').chain.from_iterable([[x] for x in out]))
num = sorted([r for p, r in out if isinstance(r, float)], reverse=True)
print(len(out), 'differing leaves;', 'max rel', num[:3], [x for x in out if not isinstance(x[1], float)][:5])
