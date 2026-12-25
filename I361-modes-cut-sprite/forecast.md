# Forecast (written before any run of mode_cut.py; 2026-12-25)

Made after one exploratory pass of the idea on the stored centre at J = 80, N = 121, 200 cells (not kept): the
resolvent applied to g(s) = Phi_J(pi, s) e_(k_J) is 1.08 at s = pi and 6e-11 or less for s < pi - 1.5, against |R| of
1e9 or more.  So the product term is about (b/(2J+2)) * eps_th with b = s_J/omega = 18, i.e. 0.5 * eps_th.

| quantity | forecast |
|---|---|
| left side of the new (*) at J = 64 | 3e-2 (a_f = 0.2, proved Q = 0.80); 1e-4 with the old a_f = 0.3, Q = 0.70 |
| J = 80 | 1e-3 (a_f = 0.2) |
| J = 96 | 4e-5 |
| J = 112 | 1e-6, then flat: the harmonic term |R| * eps_Delta(N) takes over |
| harmonic term | |R|_sup between 1e9 and 1e11 times eps_Delta: N = 121 about 1e-2 to 1e-4, N = 111 and below fails (1e1 and more) |
| smallest J with a factor 10 to spare, N = 121 | 72 (range 64 to 88) for solution 2 |
| smallest N | 121 (the largest the centre stores); 111 only if the harmonic term gets the same structure as the product term |
| solution 1 | passes at smaller J than solution 2 (its fields fall faster?): J about 48 to 64 |
| head precision | |M_J error| must be below about 1/(10 |R|) = 1e-12 to 1e-10: float64 is at the floor, 128 bits is enough |

Where the idea may fail: (1) |R| from the Neumann tail of the quotient is far above the true 1e9 (the bound needs
|T22^K| r^-K < 1, K about 40 to 60); (2) the weighted log norm with the proved Q = 0.80 caps a_f at 0.22, and then
eps_th(J) falls only like e^(-0.2 J), so J is set by eps_th; (3) the harmonic term and the data term carry |R| whole.
Time: the monodromy of one J = 120 head in float64, 800 Magnus steps, about 1 to 2 minutes; the log-norm profiles of
mode_tail about 2 to 3 minutes per J.

## Score of the first forecast (after the first real run, J = 80, N = 121, solution 2; 2026-12-25)

| item | forecast | measured (data/mode_cut.csv, J = 80) |
|---|---|---|
| left side at J = 80 | 1e-3 | 1.1e-2 at N = 121: a1 1.2e-3 (as forecast), data term 9.8e-3 (not forecast), harmonic term 4e-8 |
| \|R\| sup | 1e9 to 1e11 | 1.46e12 (bound), 1.29e12 (sampled): above the forecast |
| smallest N | 121 | 101 (1.7e-2); 91 gives 2.4 |
Surprise: the data term (the certificate's radius 1.37e-20 acting on the whole head) is the floor, not the cut.

## Final score (all runs done; data/mode_cut.csv)

| item | forecast | measured |
|---|---|---|
| left side, J = 64 (N = 121) | 3e-2 | 1.4: wrong. a1/eps_th is 57 here (g reaches the modes' powers); I took it as 1.3 from J = 80 |
| J = 80 | 1e-3 | 1.5e-3 (N = 121), 1.6e-3 (N = 101): right |
| J = 96 | 4e-5 | 2.7e-4: the data slack (2.2e-4, flat in J) is the floor, which the forecast left out |
| J = 112 | 1e-6 | 2.2e-4, the same floor |
| \|R\| sup | 1e9 to 1e11 | 1.46e12 (bound), 1.29e12 sampled: low |
| smallest J with a factor 10 | 72 (64 to 88) | 68 (J = 64: 1.4), inside the range |
| smallest N | 121 | 91 (0.072 at J = 68; N = 86: 0.99): better; the harmonic term got the same structure as the cut, which I had put as the option |
| solution 1 | J 48 to 64 | 48 (1.1e-3) with the hypothetical relative slack 1e-14; fails with 1e-10; the stored radius makes the tail unsound |
| head precision | 1e-12 to 1e-10 | 6.9e-14 (0.1 / \|R\|): lower than forecast, so float64 is not enough |
| where it may fail | R from the Neumann tail; a_f cap; data/harmonic terms carry \|R\| whole | the first as feared (1e16 with the triple product R11 T12 R22) until the Sylvester form brought it to 1.46e12; the data and harmonic terms were the real limit, as the third item said |
