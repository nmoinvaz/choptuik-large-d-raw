import re, sys
txt = open(sys.argv[1]).read().split("== worst over")[1]
def block(title):
    a = txt.index(title); b = txt.find("\n\n", a)
    lines = txt[a:b].split("\n")[1:]
    return [l for l in lines if l.strip()]
def num(s): return float(s)
# table A: q and B-1
A = block("size of q and of B - 1")[1:]
print("| D | n − 1 | q_min | q_max | (n − 1) q_max | (n − 1)² max\\|B − 1\\| |\n|---|---|---|---|---|---|")
for l in A:
    d, n1, qmin, qmax, nq, nu = l.split()
    print(f"| {float(d):g} | {float(n1):g} | {float(qmin):+.2e} | {float(qmax):.3e} | {nq} | {nu} |")
print()
L = block("L2: (n-1)")
print("| D | (n − 1)‖L⁻¹‖₂ measured, smallest | largest | lower bound (n − 1)/rms μ, smallest | upper bound (n − 1)/m₀, largest | worst measured/upper |\n|---|---|---|---|---|---|")
for l in L:
    d, a, b, c, e, r = l.split()[:6]
    print(f"| {float(d):g} | {a} | {b} | {c} | {e} | {r} |")
print()
W = block("weighted l1")
print("| D | σ = 0: measured, bound | σ = 0.1: measured, bound | σ = 0.25: measured, bound | max ‖q − q̄‖_σ at σ = 0, 0.1, 0.25 |\n|---|---|---|---|---|")
for l in W:
    d = l.split()[0]
    items = re.findall(r"s=([\d.]+): (\S+) (\S+) (\S+) \(([^)]+)\)", l)
    cells = [f"{m}, {b}" for (_, m, b, r, q) in items]
    qs = ", ".join(q for (_, _, _, _, q) in items)
    print(f"| {float(d):g} | " + " | ".join(cells) + f" | {qs} |")
print()
S = block("continuous sup norm")
print("| D | max B | bound (n − 1)/(n − 1 + q_min) | min B | bound (n − 1)/(n − 1 + q_max) | collocation (n − 1)‖L⁻¹‖_∞ | collocation B vs continuous B |\n|---|---|---|---|---|---|---|")
for l in S:
    p = l.split()
    print(f"| {float(p[0]):g} | {p[1]} | {p[2]} | {p[3]} | {p[4]} | {p[6]} | {p[8]} |")
print()
T = block("strip sigma")
print("| D | worst max\\|u\\|/bound on Im θ = 0.25 | (n − 1)/m_σ |\n|---|---|---|")
for l in T:
    p = l.split(); print(f"| {float(p[0]):g} | {p[1]} | {p[2]} |")
print()
F = block("first derivatives")
print("| D | worst ‖∂B/∂p‖₂: measured, bound | ‖∂B/∂m‖₂ | ‖∂B/∂c‖₂ | ‖∂B_h/∂m_h‖₂ | second-derivative ratio | ‖∂(x c_x/c)/∂m‖₂ |\n|---|---|---|---|---|---|---|")
for l in F:
    d = l.split()[0]
    g = dict(re.findall(r"d(\w+): (\S+) (\S+) (\S+)", l) and [(k, (a, b)) for k, a, b, c in re.findall(r"d(\w+): (\S+) (\S+) (\S+)", l)])
    r2 = re.search(r"d2 ratio (\S+)", l).group(1)
    f = lambda k: "%s, %s" % g[k]
    print(f"| {float(d):g} | {f('p')} | {f('m')} | {f('c')} | {f('mh')} | {r2} | {f('cx_m')} |")
print()
C = block("centre, q")
print("| D | max\\|p₁\\| | max\\|ω∂p₁\\| | q₂ min | q₂ max | bound −2 max\\|ω∂p₁\\|²/(n² − 1) | first node's max q/(x² q₂ max) |\n|---|---|---|---|---|---|---|")
for l in C:
    p = l.split(); print(f"| {float(p[0]):g} | " + " | ".join(p[1:]) + " |")
print()
N = block("c-equation check")
print("| D | c-equation residual (relative to max\\|ln c\\|) |\n|---|---|")
for l in N:
    p = l.split(); print(f"| {float(p[0]):g} | {p[1]} |")
