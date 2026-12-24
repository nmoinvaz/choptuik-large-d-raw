# verdict (written after the runs listed, before reading sections 2 to 6 of proof/A_all_modes.md)

Runs behind it: Hill block spectra at (40,21), (60,31), (80,41) (exit 0 each; (20,11) exits 1: too coarse), the monodromy at J = 40, 60 (numbers
of the modes, no certificate: the Taylor bound or the closed-form tail was too large for those settings) and at J = 52 (N = 48, K = 36, 80-bit
longdouble: exit 0, certificate passes: contraction 0.9289 in the weighted norm, change to cover 4.5e-8 against a tolerance of 1.1e-7).

For Re lambda >= -0.1 and |Im lambda| <= omega the linear operator L has exactly three eigenvalues, 0, 1 and 2, each simple.
0, 1, 2 are exact (closed-form eigenvectors, relative residual 1e-12 at the center). The next eigenvalues are -1.270058 +- 3.415809 i and
-1.381665 +- omega i (the strip edge). The margin of the next one to the line -0.1 is 1.1701 in Re lambda.

Strength of the evidence: two float64 discretizations (the Hill block in (j, mu), the monodromy in theta) agree to 1e-6 on the modes; a certificate
holds for the J = 52 truncation of the model system (the center's fields), conditional on: the part of the system beyond power J (not bounded; the
float64 blocks that couple it are 1e-8 to 1e-19 at J0 = 40 to 64), the closed forms' dependence on the error of the center beyond the rho-norm
(assumed 1e-13), the Lipschitz constants of the data term (crude l1 bounds), the cut of the theta harmonics at |nu| <= 70, Floquet theory
for the infinite system, and the float64 / 80-bit rounding bound. It is not a certificate of the claim.
