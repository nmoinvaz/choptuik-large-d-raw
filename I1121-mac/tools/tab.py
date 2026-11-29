import re, sys
rows = {}
for f in sys.argv[1:]:
    cur = None
    for line in open(f):
        m = re.match(r'^(mullow \S+)\s+time:\s+\[(\S+) (\S+) (\S+) (\S+) (\S+) (\S+)\]', line)
        if m:
            name = m.group(1)
            v = float(m.group(4)); u = m.group(5)
            ms = v * {'ns': 1e-6, 'µs': 1e-3, 'us': 1e-3, 'ms': 1, 's': 1e3}[u]
            rows[(f, name)] = ms
        elif re.match(r'^(\S.*?)\s+time:', line):
            m2 = re.match(r'^(\S.*?)\s+time:\s+\[(\S+) (\S+) (\S+) (\S+) (\S+) (\S+)\]', line)
            if m2:
                v = float(m2.group(4)); u = m2.group(5)
                ms = v * {'ns': 1e-6, 'µs': 1e-3, 'us': 1e-3, 'ms': 1, 's': 1e3}[u]
                rows[(f, m2.group(1))] = ms
for (f, n), ms in rows.items():
    print(f.split('mac-bench-')[-1][:-4], n, f"{ms:.2f}")
