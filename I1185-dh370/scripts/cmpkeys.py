import json, os, sys, math
def leaves(o, p=''):
    if isinstance(o, dict):
        for k, v in o.items():
            yield from leaves(v, f'{p}/{k}')
    elif isinstance(o, list):
        for i, v in enumerate(o):
            yield from leaves(v, f'{p}[{i}]')
    else:
        yield p, o
def cmp(a, b):
    A = dict(leaves(a)); B = dict(leaves(b))
    out = []
    for k in sorted(set(A) | set(B)):
        x, y = A.get(k, '<none>'), B.get(k, '<none>')
        if x == y:
            continue
        if isinstance(x, (int, float)) and isinstance(y, (int, float)) and not isinstance(x, bool):
            rel = abs(x - y) / max(abs(x), abs(y), 1e-300)
            out.append((k, x, y, rel))
        else:
            out.append((k, x, y, None))
    return out
if __name__ == '__main__':
    tree, label, K = sys.argv[1:4]
    IA = os.path.expanduser(f'~/Source/{tree}/solver/inner_amp')
    st = json.load(open(f'{IA}/planted_checks_k{K}.json'))
    W = os.path.expanduser(f'~/Source/i1185-dh370-work/{label}/k{K}')
    for s in ('converge', 'plants-check', 'plants', 'real', 'ring', 'calib', 'recomplete', 'project', 'combine'):
        if not os.path.exists(f'{W}/data_{s}/planted_checks_k{K}.json'):
            continue
        c = json.load(open(f'{W}/data_{s}/planted_checks_k{K}.json'))
        for k in sorted(set(c) | set(st)):
            if c.get(k) == st.get(k):
                continue
            d = cmp(st.get(k), c.get(k))
            clock = [x for x in d if any(w in x[0].lower() for w in ('second', 'minute', 'time', 'wall'))]
            rest = [x for x in d if x not in clock]
            nums = [x for x in rest if x[3] is not None]
            print(f'{label} {s:12s} {k}: {len(d)} leaves differ, {len(clock)} clock, {len(rest)} other, max rel {max([x[3] for x in nums], default=0):.2e}')
            for x in sorted(rest, key=lambda x: -(x[3] or 1))[:4]:
                print('      ', x[0][:90], x[1], x[2], x[3])
