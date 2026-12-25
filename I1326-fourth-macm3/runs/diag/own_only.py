# own_only.py : D 42.75 predicted from this task's own solves only (again/ 45, 46; own32/ 43.75, 44.5), and D 45, 46 against stored
import sys
import mpmath as mp
sys.path.insert(0, "/Users/nathan/Source/choptuik-1328s4/hp")
import second_full as sf

mp.mp.dps = 60
own = {D: sf.read(f"{d}/D{D}.npz") for d, D in (("again", "45"), ("again", "46"), ("own32", "43.75"), ("own32", "44.5"), ("own32", "42.75"))}
for D in ("45", "46"):
    print(f"D {D}: {mp.nstr(own[D]['Delta'], 16)}, less the stored value {float(own[D]['Delta'] - sf.read(f'known/D{D}.npz')['Delta']):+.2e}")
at = mp.mpf("42.75")
nodes = [own[D] for D in ("43.75", "44.5", "45", "46")]
t, x = [1 / (p["D"] - 2) for p in nodes], 1 / (at - 2)
w = [mp.fprod((x - t[j]) / (t[i] - t[j]) for j in range(len(t)) if j != i) for i in range(len(t))]
print("weights " + ", ".join(f"{float(p['D']):g}: {float(wi):+.1f}" for p, wi in zip(nodes, w)))
for deg in (2, 3):
    miss = own["42.75"]["Delta"] - sf.lagrange(nodes[:deg + 1], at)
    print(f"D 42.75 less the polynomial of degree {deg}: {float(miss):+.2e}")

own["47"] = sf.read("again/D47.npz")
print(f"D 47: {mp.nstr(own['47']['Delta'], 16)}, less the stored value {float(own['47']['Delta'] - sf.read('known/D47.npz')['Delta']):+.2e}")
nodes = [own[D] for D in ("43.75", "44.5", "45", "46", "47")]
t = [1 / (p["D"] - 2) for p in nodes]
w = [mp.fprod((x - t[j]) / (t[i] - t[j]) for j in range(len(t)) if j != i) for i in range(len(t))]
print("weights " + ", ".join(f"{float(p['D']):g}: {float(wi):+.1f}" for p, wi in zip(nodes, w)))
print(f"D 42.75 less the polynomial of degree 4: {float(own['42.75']['Delta'] - sf.lagrange(nodes, at)):+.2e}")
