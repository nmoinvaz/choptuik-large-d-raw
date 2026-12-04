# outdiff.py TREE: the tracked files that the producers regenerated in TREE against their committed versions: how many numbers differ and the largest relative difference
import re, subprocess, sys, json
tree = sys.argv[1]
def git(*a, text=True):
    return subprocess.run(['git', '-C', tree] + list(a), capture_output=True, text=text, encoding='utf-8' if text else None, errors='replace').stdout
NUM = re.compile(r'[-+]?(?:\d+\.\d*|\.\d+|\d+)(?:[eE][-+]?\d+)?')
out = []
for line in git('status', '--short').splitlines():
    st, path = line[:2].strip(), line[3:].strip()
    if st != 'M':
        continue
    if path.endswith(('.svg', '.npz', '.png')):
        out.append(dict(path=path, kind='binary or svg', numbers=None))
        continue
    new = open(tree + '/' + path, encoding='utf-8', errors='replace').read()
    old = git('show', 'HEAD:' + path)
    a, b = NUM.findall(old), NUM.findall(new)
    if len(a) != len(b):
        out.append(dict(path=path, kind='different count of numbers', old=len(a), new=len(b)))
        continue
    nd, worst = 0, 0.0
    for x, y in zip(a, b):
        if x == y:
            continue
        nd += 1
        fx, fy = float(x), float(y)
        d = abs(fx - fy) / max(abs(fx), abs(fy), 1e-300)
        worst = max(worst, d)
    out.append(dict(path=path, kind='numbers', count=len(a), differ=nd, max_rel=worst))
for o in out:
    print(o)
json.dump(out, open(sys.argv[2], 'w'), indent=1) if len(sys.argv) > 2 else None
