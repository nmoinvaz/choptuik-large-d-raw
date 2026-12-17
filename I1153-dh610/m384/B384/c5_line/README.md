# I1153-dh610/m384/B384/c5_line: |F| at B384's state 4, evaluated on call 5's plan and settings

Machine dh610, issue https://github.com/nmoinvaz/choptuik-large-d/issues/1274 (t5's order m479, 2026-12-17).

B384's call 5 ended in "no step: line search" at 19:32:52 UTC. Its trial values and its kept step were never written: the
pilot keeps them in memory (`hist`, `junk["trials"]`) and the failed record is not appended to the jsonl. This folder holds
the part of the check that needs no Jacobian: the residual at state 4 twice, and once with Delta nudged by 1e-12.

- `probe_t0.py`: runs pilot.py's own `main` with the kit's flags, resuming from a copy of B384's state-4 checkpoint (the
  script copies it here and the jsonl; they are removed after the run). `junk_call` is replaced by the probe, which
  stops before the Jacobian. A mismatch of the start fingerprint would start at state 0, and the probe stops unless its
  state equals B384's checkpoint bit for bit.
- `probe_t0.json`, `probe_t0.out`: the three evaluations. `probe_pilot.log` and `probe_pilot_record.json`: pilot.py's
  own log and record of the probe run (reason "probe", not a solve).
- Run: see the docstring of `probe_t0.py`. 81 s wall, 10 threads on CPUs 10-19, nice 10, unit i1153c5line.

## The full-step run (t5's order m482, option A; written 2026-12-17 21:06:05 UTC, before the run)

`probe_full.py` rebuilds call 5's step from state 4 with the kit's flags and records what the pilot keeps only in memory.
Its `rec_call` runs `junk_call`'s own sequence (`newton_step`, `junk_subspace`, the step with the junk directions projected
out) and then, instead of the Armijo search, records:

1. `dz_full` and `dz_kept` (`c5_steps.npz`, written right after the Jacobian), each one's max|dz|, 2-norm and Delta component.
2. The linear model with the exact double-double product `s.jvp(cut=True)`: |F + J dz|_2 and max, for `dz_kept` and `dz_full`.
3. |F(state 4 + t dz)|_2 and max|F| for t = 2^-k, k = 0..12 along `dz_kept` and along `dz_full`, and t = 0 twice.
4. The 10 removed directions' coefficients c = V^T dz_full and the Delta part c_i V[-1, i] each one carries.

Extras, after the four items: whether the rebuilt step prints call 5's log line; J applied to the removed part; each
removed direction's J v_i and the share of F in their image; and a check of the product against the residual's own
difference at t = 2^-12 (control: the other step's product, which must fit worse). Run: see the docstring of
`probe_full.py`; nice 10, 10 threads on CPUs 10-19, cap 4 h (unit i1153c5full). Output: `c5_full.jsonl`.

### How to read it (t5, m482)

- If |F + J dz| is far below |F| but |F(t)| does not fall for small t, the Jacobian is not accurate enough at |F| 2e-12
  (its own rounding): a floor of the f64 step.
- If |F + J dz| is near |F|, removing the junk directions took away the descent, so the filter's settings stop the solve.
- Either way B384 is scored only after the cause is written down. B1's list of lawful stops stays unchanged.

### Forecast of t5 (m479)

|F| along the kept step stays within a factor 3 of 2.2e-12 for small t and rises for t near 1, and the kept step's |dDelta|
is below 1e-9. If so, call 4's state is at the floor of the f64-Jacobian step with these junk settings, not a code fault.

J in the linear model is the exact double-double Jacobian (`s.jvp`), not the f64 matrix of the LU. Against the f64 matrix
the full step solves its model to the LU's backward error by construction, so the exact product is the one that can
disagree with the step.
