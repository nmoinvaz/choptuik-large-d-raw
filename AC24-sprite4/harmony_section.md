## Embedded solitons: the vanishing parameters ε_n

**What ε_n is.** BGP (Baldomá–Guardia–Pelinovsky, arXiv:2412.01563) study ε² u'''' + (1 − ε²) u'' − u + u² + 2γ u³ = 0
for γ in (−1/9, 0). The origin is a saddle-center (eigenvalues ±1 and ±i/ε). A homoclinic orbit to the origin exists
exactly where the oscillation in the tail vanishes. Those values of ε are the ε_n. Their Theorem 1.1 gives
ε_n = α/(nπ) [1 + O(1/(n log n))] with α = arccosh(1/√(1 + 9γ)), so the ε_n accumulate at 0 like 1/n. Their splitting is
−4Θ/(√|γ| ε³) e^(−π/ε) (sin(α/ε) + O(1/|log ε|)). They give no value of Θ and no ε_n.

Malomed, Pearce and Champneys (arXiv:nlin/0505012) study a different system, the χ(2) normal form v'' = 2v + 2vw,
w'' = −εw − v² (origin: eigenvalues ±√2 and ±i√ε). Their law ε_n = 3.27 n^(−6/5) (Bohr–Sommerfeld, their Eq. 37) and
their regression 6·10⁻⁵ + 2.8247 n^(−6/5) on 50 ≤ n ≤ 140 (Eq. 38) are for that system. Neither number belongs to BGP's
equation. Recomputed from their Eqs. 28–37, the Bohr–Sommerfeld constant is 3.278 (3.274 with their rounded 0.373).

**Method** (`solver/harmony/stokes/embedded_eps_n.py`; python-flint arb used as high-precision floats, so no
enclosure). The decaying solution without oscillation is the one-dimensional stable manifold of the origin, a convergent
series in s ∝ e^(−x). Start inside its radius, march back with a Taylor integrator to the k-th critical point of u (BGP)
or v (normal form), and read the second symmetry condition there (u''' = 0, or w' = 0). The roots in ε of that value are the
ε_n. The two runs per root differ in bits (BGP: π/ε/ln 2 + 220 against + 380), series length, step size and start point.
BGP's steps are capped at a few ε: a step h sums terms of size e^(h/ε), and the first pass without the cap agreed to 33
digits at n = 39 against 69 at n = 1. A scan for sign changes runs first, the roots are numbered in order, and α/ε_n − nπ
varies smoothly with n (no root is skipped). The inner constants of `kdv5_inner.py` are not used: they would enter the
amplitude of the splitting, not its zeros. The link between μ and Θ was not checked.

**BGP, γ = −1/18** (α = ln(1 + √2) = 0.88137358701954302523…). Two-run agreement ≥ 69.5 digits for all 39 roots.

| n | ε_n (first 40 digits) | α/ε_n − nπ |
|---|---|---|
| 1 | 0.2169460235347149686232436369614340047214 | 0.921047 |
| 2 | 0.1287730351496009398085947169460672369903 | 0.561210 |
| 3 | 0.0897828902010004684914598985173233741363 | 0.391943 |
| 10 | 0.0279485414239251463424354679115467927430 | 0.119658 |
| 20 | 0.0140141918009234824521763764938827299550 | 0.059650 |
| 39 | 0.0071917948941028513281075592133583356070 | 0.030545 |

The prefactor of the 1/n law is n ε_n → 0.2805499(4), against α/π = 0.28054992617. The ± is the spread over fit windows
(n ≥ 6, 10, 15) and correction families (n⁻², n⁻⁴, n⁻⁶ or n⁻¹, n⁻², n⁻³): about 6·10⁻⁸ for n ≥ 15. The difference
from α/π, 2·10⁻⁸, lies inside it. It is not a rigorous bound. Plain power corrections fit the data only to 10⁻⁹–10⁻⁷
although the data are exact to 10⁻⁶⁹, so the correction series is not a power series in 1/n². The phase is
α/ε_n = nπ + 4.24 ε_n + …, with no constant: for n ≥ 15 the fitted constant is between −3.5·10⁻⁵ and +1.8·10⁻⁵.
At γ = −1/12 (24 roots, two-run agreement ≥ 68.9 digits) n ε_n → 0.4192008(5) against α/π = 0.41920071828. BGP's
O(1/(n log n)) is not seen: the relative correction is about 0.38/n².

**χ(2) normal form** (k = 2…145, two-run agreement ≥ 55.3 digits). Here k is the index, counted from the tail, of the
critical point of v at which the even solution is centred (v has k − 1 zeros for x > 0). The main branch is the root of
smallest ε for each k, and k = 1 has none. Their text does not say whether their n is k, k − 1 or another offset. The
limit does not depend on it.

| k | ε_k (first 40 digits) | ε_k k^(6/5) | ε_k (k − 1)^(6/5) |
|---|---|---|---|
| 2 | 2.0596289035827287204032565415461180422659 | 4.7318 | 2.0596 |
| 3 | 1.0034330614873932001362722335829359320445 | 3.7500 | 2.3053 |
| 10 | 0.1861148376178069159271434358457541436409 | 2.9497 | 2.5994 |
| 50 | 0.0253587520024156919110288275631385038070 | 2.7726 | 2.7062 |
| 100 | 0.0109686943730833145847768434813932656856 | 2.7552 | 2.7222 |
| 145 | 0.0070103935558144468608846112101802147402 | 2.7503 | 2.7276 |

| quantity | value |
|---|---|
| Bohr–Sommerfeld prefactor, their Eq. 37 | 3.27 |
| their regression, Eq. 38 (n from 50 to 140) | 2.8247 (with 6·10⁻⁵) |
| our limit C of ε_n n^(6/5), corrections n^(−0.8, −1, −1.2, −1.4), k ≥ 60 | 2.7424 |
| spread over 6 correction families, 3 windows, labels k and k − 1 | 2.739 – 2.7428 |
| best exponent on a grid, same family of fits | 1.199 |
| their regression form on our values, n = k, 50 ≤ n ≤ 140 | c₀ = −8.9·10⁻⁵, C = 2.779 |
| same, n = k − 1 | c₀ = +8.3·10⁻⁵, C = 2.701 |

The exponent 6/5 is confirmed: the best p is 1.199, and p = 1.1 or 1.3 leaves residuals 100× larger. The prefactor is
2.742 ± 0.003, where the ± is the spread over correction families and windows, calibrated on a planted law (other
families miss the planted truth by up to 3·10⁻³). It is neither 3.27 (19% high) nor 2.8247 (3% high). No integer offset
of n reproduces their pair (c₀, C) on our values, and the regression constant changes sign between n = k and n = k − 1.
The sequences ε_k k^(6/5) (falling) and ε_k (k − 1)^(6/5) (rising) approach the same limit, with a leading correction of
order 1/k.

**Controls (all can fail).** `embedded_eps_n.py selftest` has residual, forced-Taylor, explicit-homoclinic and
series-against-march checks. The explicit homoclinic is the ε → 0 orbit u₀ = 3/(√(1 + 9γ) cosh x + 1). Each check fails
under a planted bug in the series or the integrator (four bugs, two per system). A scipy DOP853 integrator started on the
same stable-manifold series agrees with the arb marcher on the symmetry value (BGP n ≤ 3, normal form k ≤ 6) and
disagrees when γ or ε is changed by 10⁻³. The two-run agreement fails (4 digits) when the second run has BGP's nonlinear terms
scaled by 1.0001 or the normal form's ε scaled by 1.0001, and fails (0 to 11 digits) when its series is cut to 12 terms.
`fit_eps_laws.py selftest` recovers planted laws (prefactor, exponent) and refuses a wrong exponent or a wrong family.

**Reproduce** (from `solver/harmony/stokes`): `python3 embedded_eps_n.py selftest`; `python3 embedded_eps_n.py bgp
--gamma=-1/18 --nmax=39 --procs=4 --out=bgp.json` (6 min); `python3 fit_eps_laws.py bgp bgp.json`;
`python3 fit_eps_laws.py selftest`. The normal form needs the scan file of the signs of G_k on a log grid in ε, then
`python3 embedded_eps_n.py normal --scan=scan_normal.json --ns=2,3,... --procs=4 --out=normal.json` (11 and 13 min for
k ≤ 90 and k ≤ 145) and `python3 fit_eps_laws.py normal a.json b.json`. The CSV of every ε_n is in the raw-data
repository's folder for this task.

