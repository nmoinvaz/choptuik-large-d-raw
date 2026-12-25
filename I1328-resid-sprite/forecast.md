# Forecast (written 2026-12-25 09:50 UTC, before any run)

Facts read before this: D line is `D hi lo` with lo = 0.0 in all five files (so D is the double itself, e.g. the
double nearest 40.020065); mu is 0.129 (D 40), 0.168 (D 4), 0.113 (D 3.003), 0.138 (D 8). M is 32 (D 40) or 48.

Mismatch = max over a segment's right end of |omega_1|, |s_i|, |d_i| difference between my integration of the
state's left node and the state's right node, in 45-digit arithmetic. Convention for the top harmonic: derivative
of the Nyquist mode of a periodic field is 0 (as rt_shoot_check.py); omega_4 is antiperiodic, no Nyquist mode.
If the solver uses another convention every state will show about 1e-9..1e-12 at the top harmonic and I stop and
look for it before reading further.

| state | mismatch per block (centre, interior, cone) | constraint at nodes | Omega_5 at nodes |
|---|---|---|---|
| s1_d4_M48 | 1e-27 .. 1e-30 each | 5e-13 (17.2's table) | about 1e-13 |
| s1_d3003_M48 | 1e-24 .. 1e-27 (steep ends, M 48 at D 3.003: harder to hold) | 1e-4 (17.5) | 1e-4 |
| s2_d8_M48 | 1e-26 .. 1e-30 | 1e-6 .. 1e-8 | 1e-8 .. 1e-10 |
| d40_new | 1e-28 .. 1e-33 (qd floor of the solve was 3.4e-27 at D 20, M 32) | 1e-15 .. 1e-9 | same order |
| d40_old | 1e-28 .. 1e-30, centre block and the first segments worst | same as new to 2 digits | same as new |

Old against new at D 40: the constants were off by 1e-32 relative, so the equations the old state solves differ from
the exact ones by 1e-32 times the size of the terms (a few hundred at D 40). I expect old's mismatch to be 1e-30 .. 1e-27,
that is 10 to 1000 times new's in the block that carries the constants (all interior blocks). The two states'
difference itself is 2e-12 in the centre, which the residual does not show (it is a weak direction). Chance that old does
not stand out from the bar fixed on the other four: about 35%. Then the planted-truth rule says: find out why first
(candidates: the other four's mismatch floor is higher than 1e-30 because of their own qd floor; the state's rounding
of the 4th part).

Cost: M 32 one run, 4 processes (segments are independent): 1 to 2 minutes; M 48 about 3 to 5 minutes. Memory < 1 GB.
Integration error against order and step: below 1e-45 at 192 bits with the Taylor step z = M h / (2 mu) <= 6.

# Score (written 2026-12-25 after the runs; numbers from the final JSON files)

| item | forecast | result | verdict |
|---|---|---|---|
| s1_d4 block mismatch | 1e-27 .. 1e-30 | 3.3e-43 largest (1e-49 most blocks) | too pessimistic by 13+ digits |
| s1_d4 constraint, Omega_5 | 5e-13, 1e-13 | 5.1e-13, 9.0e-14 | right |
| s1_d3003 block mismatch | 1e-24 .. 1e-27 | 3.5e-30 centre, 1.7e-31 interior | pessimistic by 3 digits |
| s1_d3003 constraint, Omega_5 | 1e-4, 1e-4 | 2.2e-3, 8.6e-6 | wrong (20x, 10^4 x) |
| s2_d8 block mismatch | 1e-26 .. 1e-30 | 3.5e-39 | pessimistic |
| s2_d8 constraint, Omega_5 | 1e-6..1e-8, 1e-8..1e-10 | 1.2e-13, 3.3e-14 | wrong, far too large |
| d40_new block mismatch | 1e-28 .. 1e-33 | 1.1e-32 centre, 3.8e-39 cone | right |
| d40_new constraint, Omega_5 | 1e-15 .. 1e-9 | 9.4e-17, 1.7e-16 | just below the range |
| d40_old block mismatch | 1e-30 .. 1e-27 | 1.1e-30 centre; interior 7e-31 | right at the low end |
| old / new | 10 .. 1000 x in the interior blocks | 92 .. 3e5 x (all 10 blocks) | larger than forecast |
| chance old does not stand out from the bar | 35% | it did not | the 35% case happened |
| time, M 32 | 1 to 2 min | 112 s (4 processes) | right |
| time, M 48 | 3 to 5 min | 209, 237 s; D 3.003 612 s | right, except D 3.003 |
| integration error | below 1e-45 | at most 6e-54 | right |
