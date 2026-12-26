"""compare_blocks.py FILE FILE...: the eigenvalues with Re >= -0.1 of each spectrum file, and how far each pair of consecutive files differs on them"""
import json, sys

runs = []
for p in sys.argv[1:]:
    j = json.load(open(p)); runs.append((p, [complex(v) for v in j["strip"] if complex(v).real >= -0.1]))
for p, v in runs:
    print(f"{p}: {len(v)} with Re >= -0.1")
for (p, a), (q, b) in ((x, y) for i, x in enumerate(runs) for y in runs[i + 1:]):
    d = [(min(abs(z - w) for w in b), z) for z in a]
    pairs = [x for x, z in d if abs(z.imag) > 0.5]
    print(f"{p.split('/')[-2]} and {q.split('/')[-2]}: the pairs differ by at most {max(pairs):.1e}, 0, 1, 2 by at most {max(x for x, z in d if abs(z.imag) <= 0.5):.1e}")
