import re,sys
import os
Q=[
('gr-qc_9604019','Numerically I have constructed one such solution. Locally it is unique.'),
('gr-qc_9604019','One would therefore expect this boundary value problem to have at most a discrete set of solutions.'),
('gr-qc_9604019','I have found exactly one unstable mode of the critical solution.'),
('gr-qc_0304070','(although they can probably arise in other DSS scalar field solutions)'),
('gr-qc_0304070','for the (probably unique) continuation with a regular timelike center'),
('0711.4620','and the conjecture that there is a countable family of DSS solutions with $n$ unstable modes'),
('2507.07636','It is conjectured that there is in fact a countable family of DSS solutions with $n$ unstable modes.'),
('gr-qc_0507088','numerically in terms of a unique, discretely self-similar critical solution which serves as an attractor'),
('1807.10283','perturbations of the Roberts solution contain more than one growing mode'),
('2602.10185','In practice, only a single such solution exists, so the CSC and its echoing period $\\Delta$ are uniquely determined.'),
('2601.14358','We construct, in closed analytic form, an infinite family of such solutions of the Einstein-massless-Klein--Gordon system using the large-$D$ expansion.'),
('2611.07007','This will likely require to add instanton corrections of the form $e^{-1/\\epsilon}$ to our power-law expansion in $\\epsilon$.'),
('2610.04960','Regularity at the center and the self-similar horizon fixes the DSS-compatible auxiliary-field state.'),
('2504.10590','The critical manifold has codimension 1 and contains a single, unique attractor.'),
('gr-qc_9506078','Upon perturbing the critical solution for the complex scalar field, we find two growing modes.'),
('gr-qc_0305003','The existence of a non-spherical unstable mode is in conflict with previous perturbative results'),
('gr-qc_0205107','This means that the CSS background solution with index $n$ has $n-1$ unstable ($k>0$) modes.'),
('gr-qc_0608102','a countable family of DSS solutions with increasing number of unstable modes'),
('math-ph_9910026','it follows by the standard result from Sturm-Liouville theory that there are exactly $n$ positive eigenvalues'),
('0905.3834','the eigenfunction $\\xi^{(n)}(x)$ has $n$ nodes, which in turn'),
('2512.16623','to the best of our knowledge has not been recovered numerically in the physics literature'),
('2612.11914','Requiring the associated Stokes jump to vanish selects a discrete family of solutions, ordered by increasing central density.'),
('2612.11918','Each successive higher central density branch examined beyond GRHA has one additional physical growing mode'),
('2612.11918','Sonic analyticity selects the allowed Lyapunov exponents of the perturbations through a sequence of polynomial equations'),
('2509.14185','For the $n$-th unstable solution discovered, we find $n$ unstable modes'),
('1912.10998','for a sequence of {\\em quantized speeds} accumulating to a critical value'),
('2412.09540','To date, no rigorous construction of discretely self-similar naked singularities has been achieved.'),
('2412.09540','It remains an open problem to smoothly attach interior fill-ins'),
('2412.09540','For any $\\Delta>0$, there exist spherically symmetric exterior-naked singularity solutions'),
('2412.09540','Our examples require however that the mass aspect ratio is uniformly small'),
('hep-th_9502045','It is proven that there are precisely $n$ odd-parity  sphaleron-like'),
('1510.05310','only finitely many independent\ngrowing solutions are left'),
('1610.09496','a simple Sturm oscillation argument'),
('1411.2947','We give a rigorous proof for its mode stability.'),
('1604.00303','We give a rigorous proof for the mode stability of these self-similar wave maps.'),
('2610.36784','Uniqueness remains open in general.'),
('2610.36784','we prove the existence of an\nadditional root'),
('2611.04861','infinitely many self-similar\nsolutions with an increasing number of unstable modes'),
('gr-qc_0112008','a countably infinite family\nof CSS solutions exists'),
('gr-qc_9704040','The perturbation spectrum is found to be not\n  discrete'),
('1601.00837','the first rigorous numerical proof based on Evans function computations'),
('1401.5371','in the small-amplitude KdV limit'),
('2410.05480','We are also able to control the number\n  of monotone intervals of the profiles'),
('gr-qc_0109095','It is also found that the Hunter (A) solution has a single unstable mode'),
('gr-qc_0507088','increases monotonically to an asymptotic value at large $D$ of'),
]
if os.environ.get('MUTATE'): Q[0]=(Q[0][0],Q[0][1].replace('unique','unequal'))
bad=0
for d,q in Q:
    t=open(f'/home/sprite/out1326lit/src/{d}/all.tex',errors='replace').read()
    n=lambda s:re.sub(r'\s+',' ',s)
    ok=n(q) in n(t)
    nw=len(re.sub(r'\$','',q).split())
    print('OK ' if ok else 'MISSING',nw,d,q[:60].replace('\n',' '))
    bad+=not ok
print('missing',bad)
sys.exit(1 if bad else 0)
