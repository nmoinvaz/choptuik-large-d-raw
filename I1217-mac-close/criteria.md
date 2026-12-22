# Criteria for #1217's one reading of stored data (written 2026-12-22 before any product was computed)

Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1217. Tool: `plan_read.py`. No solve, no Jacobian, no LU:
double-double products J x of the stored weak vectors x_1 to x_4 (raw `I1153-mm5/out/weak/*_X.npz`), M 384.

**Question.** Order k7 showed at D 3.0220 that the smallest singular value on the stored step plan (8.3e-13) is that
plan's error: on the plan the kernel asks for it is 1.4e-7. The two M 384 values nearest the issue's D, 1.33e-8 at D 3.0320
(fixed tilt, the issue's own chart) and 2.17e-9 at D 3.0280 (designed chart), were read on stored plans only. Are they the
plan's too?

| symbol | meaning |
|---|---|
| r | norm of J x_1 on the asked plan (tol 1e-30, hmax 0.05, every segment) over the one on the stored plan |
| b | the same on the asked plan with every step halved, over the asked plan's, minus 1 |
| w7 | the share of the squared norm of J x_1 in residual block 7, the tilted segment x 0.01 to 0.02 |

- **R1, per D.** r >= 10 and abs(b) <= 0.01: the stored value is the plan's error and not the chart's. abs(r - 1) <= 0.1:
  the plan is not the cause there. Otherwise undecided.
- **R2, per D** (on the asked plan). w7 >= 0.9 at D 3.0320, 3.0280 and 3.0220: what is left of the weak direction sits in
  the tilted segment, so the direction is centre data that this segment damps. w7 <= 0.5 at any D: refuted. Otherwise undecided.
- r says that the stored vector is not weak on the asked plan. It gives no smallest singular value there: that needs an LU.

**Controls, each can fail.** The stored plan reproduces the stored values of all four vectors to 1e-3; at D 3.0220 the asked
plan reproduces k7_cross's 4.8157e-7 to 1e-3; a random unit vector gives at least 100 times J x_1. `--mutate` puts
random vectors in place of x_1 to x_4 and must exit 1.

**Forecasts.** D 3.0320: r between 3 and 40, at least 10 with probability 0.6. D 3.0280: r at least 10, 0.85. abs(b) below
1e-6. w7 at least 0.9 at all three, 0.6.

**Change before any product was read (2026-12-22 03:26 UTC).** The first run would have taken over 40 minutes on this
Mac, so it was stopped with an empty log. It now runs one D at a time, D 3.0320 first, with x_1 and x_2 in place of x_1 to
x_4 and the random vector on the stored plan only. The bars are unchanged.

# Second reading: the centre series at hp's own order (written 2026-12-22 03:28 UTC, before it was run)

The issue's hypothesis 1 was read on 2026-12-05 at order 24, where the tail rises 219 times from D 3.0325 to the stopped
D 3.030 state. hp runs at order kc = 100. The rule for that order was written then (`I1217-sprite/REPORT.md`, Amendment 4,
run A) and never run. It is run here with the kernel's own series, tool `series_read.py`.

T_k is the largest order-k term of the centre series at the first node x = 1.57e-4, over the four fields and the grid.
States, M 320, raw `I1153-dh610/pilot/`: D 3.0425, 3.0325, 3.0310 and the stopped 3.0300. The converged D 3.0300 state
(`p5y`) is read too and does not enter the rule.

- **Ruled out** if T_100 < 1e-15 at all four and T_(k+8)/T_k < 0.5 for every k from 40 to 92.
- **Supported** if T_100 >= 1e-10 at the stopped state and it is at least 10 times D 3.0325's. Otherwise undecided.
- Control: `--mutate`, the same series at 4 x, must not read "ruled out" and exits 1.

Forecast: ruled out (0.95), T_100 below 1e-20 at all four.

# Amendment to the first reading (written 2026-12-22 04:07 UTC, after D 3.0320 was read and before D 3.0220 and 3.0280)

`plan_read.py` died at D 3.0220 with no value logged: it looked for the node x = 0.01, which that chart does not have.
The states at D 3.0220 and 3.0280 are on the re-noded chart, whose tilted segment runs from x 0.005 to 0.02. Residual
block b is the step from node b - 1 to node b, so the tilted segment is block 7 at D 3.0320 and block 6 at D 3.0220 and
3.0280, where block 7 is the step 0.02 to 0.05. In `plan_read_v2.py` w7 is the share in the tilted segment's own block,
which is what R2 was written for. The rules, bars and controls are unchanged. R2 is already refuted by D 3.0320 (w7
0.0028, bar 0.5 at any D), so this choice changes no verdict.
