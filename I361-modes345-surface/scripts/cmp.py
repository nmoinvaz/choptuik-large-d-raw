import json, sys
def load(p):
    r = json.load(open(p)); return r, sorted([complex(z) for z in r["strip"] if complex(z).real >= -0.1], key=lambda z: (-z.real, -z.imag))
runs = [load(p) for p in sys.argv[1:]]
for z in runs[-1][1]:
    print(f"{z.real:+.7f}{z.imag:+.7f}i  " + "  ".join(f"{min(abs(z - w) for w in zs):.1e}" for r, zs in runs[:-1]))
