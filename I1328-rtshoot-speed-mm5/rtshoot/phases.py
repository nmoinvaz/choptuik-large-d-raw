"""phases.py LOG...: where a solve's seconds went, from rtshoot's own lines and the timers of the bench copy"""
import re, sys
for f in sys.argv[1:]:
    t = open(f).read()
    o = [float(x) for x in re.findall(r"orthonormal .*: ([\d.]+) s", t)]
    fac = [float(x) for x in re.findall(r"factors ([\d.]+) s", t)]
    sub = [float(x) for x in re.findall(r"subspaces ([\d.]+) s", t)]
    sm = [float(x) for x in re.findall(r"small matrix ([\d.]+) s", t)]
    j0 = re.search(r"jacobian 0: .*; (\d+) s, the factors at (\d+) s", t)
    real = re.search(r"([\d.]+) real\s+([\d.]+) user", t)
    ins = re.search(r"(\d+)  instructions retired", t)
    fac0 = float(j0[2]) if j0 else 0
    print(f"{f}: orthonormal {len(o)} times {sum(o):.1f} s; factors {fac0 + sum(fac):.1f}; first strong {float(j0[1]) - fac0 if j0 else 0:.1f}; subspaces {sum(sub):.1f}; small {sum(sm):.1f}; "
          f"all {real[1] if real else '-'} s, user {real[2] if real else '-'} s, instr {float(ins[1]) / 1e12 if ins else 0:.2f}e12")
    parts = {}
    for n, x in re.findall(r"part (\w+): ([\d.]+) s", t): parts.setdefault(n, []).append(float(x))
    if parts: print("   " + "; ".join(f"{n} {sum(v):.1f} s in {len(v)}" for n, v in parts.items()))
