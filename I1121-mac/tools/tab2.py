import re, sys
f = sys.argv[1]
U = {'ns': 1e-6, 'µs': 1e-3, 'us': 1e-3, 'ms': 1, 's': 1e3}
rows = {}
for line in open(f):
    m = re.match(r'^(mullow|decayed|walk) (\S+)/(ntt|f64)/(\d+)\s+time:\s+\[(\S+) (\S+) (\S+) (\S+) (\S+) (\S+)\]', line)
    if m:
        g, e, r, n = m.group(1), m.group(2), m.group(3), int(m.group(4))
        rows[(g, e, n, r)] = float(m.group(7)) * U[m.group(8)]
print("| group | exp | size | ntt ms | f64 ms | change |\n|---|---|---:|---:|---:|---:|")
for (g, e, n, r) in sorted({(g, e, n, 'x') for (g, e, n, r) in rows}, key=lambda k: (k[0], ['dd', 'qd', 'od'].index(k[1]), k[2])):
    a, b = rows.get((g, e, n, 'ntt')), rows.get((g, e, n, 'f64'))
    if a and b:
        print(f"| {g} | {e} | {n} | {a:.1f} | {b:.1f} | {100 * (a / b - 1):+.1f}% |")
