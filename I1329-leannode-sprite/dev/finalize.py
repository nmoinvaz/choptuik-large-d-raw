import re
LEAN = '/home/sprite/wleannode/lean/DSS/'
def body(fn, ns, endns=True):
    t = open(fn).read()
    t = t[t.index("namespace " + ns):].rstrip()
    if endns and not t.endswith("end " + ns):
        t += "\n\nend " + ns
    return t + "\n"
def cut_unif(fn):
    t = open(fn).read()
    return t
# Cont
hdr_cont = open(LEAN + 'EchoFreeCont.lean').read().split("namespace DSS.EchoFreeCont")[0]
open(LEAN + 'EchoFreeCont.lean', 'w').write(hdr_cont + body('d.lean', 'DSS.EchoFreeCont'))
# Flow
hdr_flow = open(LEAN + 'EchoFreeFlow.lean').read().split("namespace DSS.EchoFreeFlow")[0]
open(LEAN + 'EchoFreeFlow.lean', 'w').write(hdr_flow + body('f.lean', 'DSS.EchoFreeFlow'))
# SlowCont
hdr_slow = '''import Mathlib
import DSS.EchoFreeCapstone

/-!
# Theorem 1, step 2: the slow curve depends continuously on N, with one radius near a non-whole N₀ (proof/FORMAL.md row 85; #1329)

* `Rj_cont`, `echoA_cont`: the coefficients a_j(N) of the slow series (`echoA`, `DSS/EchoFreeSigns.lean`) are continuous in N at every
  N₀ > 1 that is not whole (the recursion divides by 2 (N − j), j ≥ 2, and N₀ ≠ j).
* `slow_unif`: for such N₀ there are one gap constant c, one lower bound ρm for the radius `slowRho n N c`, and one upper bound for `slowB N`
  on an open neighborhood of N₀, and for 0 < w < ρm the sum ψ₀(w; N) of the slow series is continuous in N at N₀
  (`continuousOn_tsum` with the bound |a_j| w^j ≤ (B + 1) c (w/ρm)^j from `slow_bound`).

No hypothesis.
-/
'''
open(LEAN + 'EchoFreeSlowCont.lean', 'w').write(hdr_slow + "\n" + body('s.lean', 'DSS.EchoFreeSlowCont'))
# Unif
u = open('u.lean').read(); u = u[u.index("namespace DSS.EchoFreeUnif"):]
u = u[:u.rindex("\nend\n\nend DSS.EchoFreeUnif")]
v = open('v.lean').read(); v = v[v.index("/-- **The plane solution from a start"):]
v = v[:v.rindex("\nend\n\nend DSS.EchoFreeUnif")]
tail = ""
for f in ['w0.lean','w1.lean','w2.lean','w3.lean','w4.lean','w5.lean']:
    x = open(f).read().replace("\nend\n\nend DSS.EchoFreeUnif", "")
    tail += x + "\n"
hdr_unif = open(LEAN + 'EchoFreeUnif.lean').read().split("namespace DSS.EchoFreeUnif")[0]
open(LEAN + 'EchoFreeUnif.lean', 'w').write(hdr_unif + u + "\n" + v + "\n" + tail + "\nend\n\nend DSS.EchoFreeUnif\n")

# Pole
hdr_pole = """import Mathlib
import DSS.EchoFreeUnif

/-!
# Theorem 1, step 3: the pole of C(N) at a whole k (proof/FORMAL.md row 86; #1329)

Near a whole k ≥ 2 the slow series' coefficient a_k = R_k(N)/(2 (N − k)) is large, and its radius `slowRho` shrinks, so the deviation of
`DSS/EchoFreeUnif.lean` is not uniform in N. Here the center's plane curve ψ_c is compared with the reference curve
Φ = P + a_k (w^k − w^N), P = Σ_(i<k) a_i w^i, which is regular at N = k, instead of with the slow curve.

* `one_sub_rpow_bound`: |1 − w^τ| ≤ 4 |τ| w^(−1/2) for 0 < w ≤ 1, |τ| ≤ 1/4.
* `theta`, `theta_deriv`, `theta_resonance`, `theta_bound`, `theta'_bound`: θ = a_k (w^k − w^N) has R_k w^k + 2 w θ′ − 2 N θ = 0,
  |θ| ≤ 2 |R| w^k w^(−1/2) and |θ′| ≤ (|R|/2)(1 + 4|N|) w^(k−1) w^(−1/2).
* `Ppoly`, `Epoly`, `coe_Epoly`, `Eser_trunc_low`, `Eser_trunc_k`, `Eser_trunc_high`, `Epoly_resid`: the residual of the plane system at the
  polynomial P = Σ_(i<k) a_i w^i is R_k w^k + O(w^(k+1)), uniformly in N (the coefficients below k vanish by the recursion of `echoA`, the one at
  k is `Rj n N a k`, and from 3 k on they vanish).
* `EPhi_abstract`: the residual of Φ = P + θ is at most M₅ w^(k+1) w^(−1/2).
* `forced_bound`, `rderiv_forced`: q = (ψ_c − Φ)/w^N has q′ = h q + f with |h| ≤ L w^(ε−1), |f| ≤ M w^(−3/4), so q stays bounded.
* `tail_bound`: ψ₀ − P − a_k w^k = O(w^(k+1)) for fixed N, so C(N) + a_k(N) = lim q (`pole_one`).
* `pole_bound_at`: |C(N) + a_K(N)| ≤ M near a whole K ≥ 2 (uniform constants from `DSS/EchoFreeCont.lean`, `EchoFreeFlow.lean`).
* `pole_limit`: C(N) (N − K) → −R_K/2 as N → K, N ≠ K, from both sides.
* `normalFormData_Cc`: row 57's hypothesis `NormalFormData n (Cc n) k₀` as a theorem (1 < n < 4, k₀ ≥ 2), and `echoFree_zeros_center`:
  the zeros of the center's constant, one in every (k, k + 1), k ≥ k₀.

No hypothesis.
-/
"""
t = open('p1.lean').read()
pole = ""
for f in ['p1.lean','p2.lean','p3.lean','p4.lean','p5.lean','p6.lean','p7.lean','p8.lean','p9.lean','p10.lean','p11.lean','p12.lean','p13.lean','p14.lean']:
    x = open(f).read().replace("\nend\n\nend DSS.EchoFreeUnif\n", "\n")
    pole += x.rstrip() + "\n\n"
open(LEAN + 'EchoFreePole.lean', 'w').write(hdr_pole + "\nnamespace DSS.EchoFreeUnif\n\nopen Set PowerSeries DSS.CentreSeries DSS.EchoFreeCenter DSS.EchoFreeStart DSS.EchoFreeNode DSS.EchoFreeDecay DSS.EchoFreeCone DSS.EchoFreeSigns DSS.EchoFreeAlgebra DSS.EchoFreeCapstone\nopen scoped PowerSeries Topology\nopen Filter\n\nnoncomputable section\n" + pole + "\nend\n\nend DSS.EchoFreeUnif\n")
