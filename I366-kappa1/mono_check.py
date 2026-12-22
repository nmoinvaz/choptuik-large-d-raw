"""Cross-check of Lemma D' for Lemma LC: the closure map P(h) evaluated at ln n0' >= ln n0 with the radius held at Z_B
(--kappa1=0.6/73.89) and the SAME constants h must not exceed P(h) at ln n0, entry by entry, and the kernel constants
must move the right way.  Control: the check applied to ln n0' < ln n0 must fail.   usage: mono_check.py LOG L0 L1 L2 ..."""
import sys, json
sys.path.insert(0, "/home/sprite/w366k/solver/proof")
log, L0, others = sys.argv[1], sys.argv[2], sys.argv[3:]
sys.argv = ["x"]
import b8m_lc as LC, b8m_atoms as AT
from flint import arb
rec = None
for line in open(log):
    r = json.loads(line)
    if r.get("closes") and abs(r["L0"] - float(L0)) < 1e-9 and not r.get("mutate"):
        rec = r
h = LC.unflat({s: arb(repr(v)) for s, v in rec["hyp"].items()})
at = AT.atoms(4, "2e-6", "2e-6")
SPEC = "kappa1=0.6/73.89"
def run(L):
    g = LC.GeoLC(4, L, xa="1.5", atoms=at, kappa1=LC.radius_kappa1(SPEC, L))
    k = LC.known_lc(g); kc = LC.kernel_lc(g, k)
    o = LC.evaluate(g, k, kc, h)
    P = LC.flat(o["P"])
    return {a: float(v) for a, v in P.items()}, {a: float(v) for a, v in kc.items()}, float(g.rho_max)
base = run(L0)
print(f"base ln n0 = {L0}: rho_max {base[2]:.6g}; closes with ratios max {max(base[0][s]/float(h_) for s, h_ in LC.flat(h).items() if float(h_) > 0):.4f}")
bad = 0
for L in others:
    P, kc, rm = run(L)
    up_dir = float(L) >= float(L0)
    # P and kernel constants that are upper bounds: must not exceed base when L >= L0 (for L < L0 they should exceed somewhere)
    worse = {s: P[s] / base[0][s] for s in P if P[s] > base[0][s] * (1 + 1e-12)}
    kw = {s: kc[s] / base[1][s] for s in ("gF", "gN0", "gNa", "gNb", "KF", "HF", "etaL", "c1", "sstar") if s in kc and
          ((kc[s] > base[1][s] * (1 + 1e-12)) if s != "sstar" else (kc[s] < base[1][s] * (1 - 1e-12)))}
    print(f"ln n0' = {L}: rho_max {rm:.6g}; P entries above the base: {len(worse)} (max ratio {max(worse.values(), default=1):.6g}); "
          f"kernel constants moved the wrong way: {sorted(kw)}")
    if up_dir and (worse or kw):
        bad += 1
    if not up_dir and not (worse or kw):
        bad += 1; print("  CONTROL DID NOT FIRE")
print("mono_check", "FAIL" if bad else "ok")
sys.exit(1 if bad else 0)
