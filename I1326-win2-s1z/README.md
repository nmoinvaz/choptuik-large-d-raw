# I1326-win2-s1z: sigma to k = 53 at omega/omega_inf 1.18, 1.19, 1.20, for the zero of S1 the third solution should sit on

Machine: win2 (Intel Core Ultra 7 265K, 20 cores, 96 GB). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1326

Question: is the third echoing solution (solved at D 1291, 896, 747 on the Mac mini, `I1326-mm5/third`) the selection rule's
third zero? The first test compared its limit with the zero of the 7-harmonic rule, and it missed the bar fixed beforehand
(Delta by 1.26e-3 against 1e-3, A by 6.05e-3 against 3e-3). That zero carries its own cut-off error in the harmonics: for the
second solution the 7-harmonic zero is 1.1e-3 off in omega/omega_inf too. The amplitude series S1 has every harmonic, so it
gives the comparison without that error, as it did for the second solution (issue 203: crossing 1.09873 to 1.09894, solves
1.0988427).

## Runs

`run_s1z.sh`: `amp_flint_par.py W 53 1250 1280 --procs 3 --fit phys --mf 6:12 --fit-step 1` at W = 1.18, 1.19, 1.20 at once, code
origin/main f3b3fd6b in `D:/choptuik-s1z`, `venv-t177`. Every order writes `*.partial.json`, so orders up to K 45 are usable first.

J 1250 is enough: at 1.09 to 1.11 it agrees with J 1500 to 4.1e-14 up to sigma_22 (I213-win2), and at 1.00 to 3.4e-12 at
sigma_24, against the 1e-10 the crossing needs.

Forecast: 13 to 16 hours to order 45 (47,400 s in I213-win2), 20 to 26 hours to order 53, at most 70 GB of memory for the three
nodes. Stop rule: 48 h; if the machine has less than 12 GiB of memory available, the 1.20 node is stopped first.

## The test, fixed before the runs

The zero x(W) of S1 near x = 19 is followed by `solver/independent_second_zero/lapl.py`; it is a zero of the rule where Im x = 0,
and there A = sqrt(Re x).

1. Planted truth first: a family with a known zero near 19 crossing at 1.187, through the same code with the same number of
   coefficients. Its error in the crossing and in x is the test's resolution.
2. Identity: the crossing W* and sqrt(Re x) agree with the solves' own limit (written by the Mac mini's runner in
   `I1326-mm5/third/forecast.md` before D 519) within the larger of three times the solves' own error and the approximants' spread.
3. The spread must be below 0.01 in W, or the test decides nothing. The neighbouring zeros are 0.08 away.

A first look at the stored nodes (23 coefficients at 1.09, 1.10, 1.11, few approximants, no control): the zero is near 18.2 with
Im x about 1.4, 1.2 and 1.1, so its straight line reaches the real axis near 1.19.

## The solves' limit, written 2026-12-23 14:56 UTC, before any order past 20 was done

From the third solution's Delta and A at D 1291, 896, 747, 519 (Mac mini, `I1326-mm5/third`), a cubic in 1/(D - 2):
Delta 1.385299, omega/omega_inf 1.186670, A 4.365166, so A^2 = 19.0547. The quadratic through the first three D gives 1.385301,
1.186669 and 4.365172. The prediction for S1: its zero x near 19 is real at omega/omega_inf = 1.18667, and x = 19.0547 there. The
rule cut at 7 harmonics has its zero at 1.185592 with A^2 = 19.0019.
