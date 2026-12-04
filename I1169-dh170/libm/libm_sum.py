import re, sys, collections
got = {l.split()[0].lstrip('0'): l.split()[1].split('@')[0] for l in open(sys.argv[2])}
cnt = collections.Counter()
for l in open(sys.argv[1]):
    fn, _, ins = l.partition(' :: ')
    m = re.search(r'# ([0-9a-f]+) ', ins)
    if not m: continue
    sym = got.get(m.group(1).lstrip('0'), '?')
    f = re.sub(r'^[0-9a-f]+ <', '', fn.strip())
    f = re.sub(r'>:$', '', f)
    for _ in range(12):
        g = re.sub(r'<[^<>]*>', '', f)
        if g == f: break
        f = g
    f = re.sub(r'(::)+$', '', f)
    f = re.sub(r'::\{\{closure\}\}', '', f)
    cnt[(sym, f)] += 1
for (sym, f), c in sorted(cnt.items()):
    print(f"{sym:7} {c:5d}  {f}")
