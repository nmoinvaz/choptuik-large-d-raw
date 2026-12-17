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

## Result of the full-step run (2026-12-17 23:27:58 UTC)

Unit i1153c5full ran 21:12:37 to 23:25:52 UTC (7,995 s wall; 20 h 3 min CPU, about 9.0 cores; pilot peak RSS 2,091.5 MB,
cgroup peak 2 G). The step was built after 6,891 s (t_jac 6,839 s). `c5_full.jsonl` is the record, `c5_summary.md`
(`python3 summarize.py`) its tables, `c5_steps.npz` the arrays (state 4 as zh and zl, dz_full as dz_full_h and
dz_full_l, dz_kept, V, the sigmas, F), `c5_pilot.log` and `c5_pilot_record.json` the pilot's own files (reason
"recorded", not a solve). The rebuilt step prints call 5's log line character for character (junk 10, the sigma list,
max|dz| 6.454e-06, the edge window).

- The full step solves the exact linear model: |F + J dz_full|_2 is 6.2e-20 against |F|_2 2.26e-11, a ratio of 2.7e-9.
  The residual itself falls along it as (1 - t) to ten digits, and at t = 1 to |F|_2 4.56e-17 and max|F| 2.18e-17
  (from 2.22e-12). Every t passes the Armijo test.
- The full step lies in the 10 removed directions: max|dz_kept| is 6.9e-10 against max|dz_full| 6.454e-06. Their images
  hold 0.9999977 of |F|_2 (|F_kept|_2 = 4.8e-14). Along the kept step |F|_2 falls by 2.3e-6 of itself at t = 1 and by
  4.6e-6 t at small t. The Armijo test needs 1e-4 t, so it fails at every t, the 13 here and call 5's 11.
- Delta: the full step's component is -1.5e-14, the kept step's 1.0e-16, and the 10 directions' parts are 1e-15 each
  (their Delta rows are below the filter's 1e-9, 9.9e-10 at most).
- Branch of m482's rule: |F + J dz_kept| is near |F| (0.99999768), so removing the junk directions took away the descent.
  Not the f64 floor: |F + J dz_full| is far below |F| and |F(t)| does fall along dz_full.
- Controls: the residual's own difference at t = 2^-12 fits the product of the step's own J (1e-10 and 5e-10) and not the
  other step's (1.0 and 468); the t = 0 repeat and the first residual equal newton_step's F bit for bit.

State 4 plus dz_full is state 5 with max|F| 2.2e-17; it is in `c5_steps.npz` and was not formed or saved as a state.

## State 5 = state 4 + dz_full (t5's order m483; a deviation; written 2026-12-17 23:30:19 UTC, before the run)

Deviation from the kit: the kit's filter refuses this step (its 10 directions are removed on purpose). It is formed by t5's
order, to check whether state 4 had converged and only the filter stopped it, not to continue the solve. Nothing of the
kit changes, the unit m384 stays failed, and B384 is not scored here (t5 scores it after the report).

Order (t5, m483, item 1): form state 5 = state 4 + dz_full from `c5_steps.npz` and evaluate its residual once, with no
Jacobian, on CPUs 10-19 as before. Save it as a new file beside state 4 (state 4 unchanged), with max|F|, |F|_2,
Delta(384) as a decimal string and Delta(384) - Delta(320). Bar, fixed before the run: max|F| <= 1e-15 and
|Delta(5) - Delta(4)| <= 1e-12 confirm that state 4 had converged and only the filter stopped it.

`state5.py` runs pilot.py's own `main` resumed from a copy of state 4's checkpoint (as probe_t0 and probe_full), with
`junk_call` replaced by the formation of state 5, one `s.residual`, and the files below. It checks that state 4 equals
B384's checkpoint and that the step equals `c5_steps.npz`'s dz_full, and takes Delta(320) from the M 320 source's json as
m384_summary.py does. Its `--selftest` runs the bars on state 4's numbers and on a planted Delta shift; both must fail.
Output: `../k384bw56_D3.009156_M384_state5.npz` (state 5, as zh and zl), `..._state5.json` (the numbers),
`state5.json` and `state5.out` here.

### Result of the state-5 run (2026-12-17 23:32:38 UTC)

Unit `i1153s5` (CPUs 10-19, nice 10, 10 threads), 23:31:36 to 23:32:01 UTC: 25 s wall, 62.5 s CPU, memory peak 687 MB. The unit
ends with exit 1 because pilot.py ends on the replaced call's failed row ("no step: state5"); its own log and record
(`state5_pilot.log`, `state5_pilot_record.json`) describe state 4, not state 5. The one residual took 19.0 s. The copies
of state 4's checkpoint and jsonl that the pilot resumed from were moved to the Trash. B384's state-4 files are unchanged.

State 5 is `../state5_k384bw56_D3.009156_M384.npz` (zh, zl) with `../state5_k384bw56_D3.009156_M384.json` (the numbers).

| quantity | state 4 | state 5 |
|---|---|---|
| max\|F\| | 2.2249508322830444e-12 | 2.180704806764014e-17 |
| \|F\|_2 | 2.2577139022208957e-11 | 4.5628144985169307e-17 |
| Delta(384) | 2.0509531383259773394734212293593481185732437223378 | 2.0509531383259622340837216403737676373740926868113 |
| Delta(384) - Delta(320) | -7.6037087284580867e-06 | -7.6037087435634764e-06 |

Delta(320) is 2.0509607420347057975601610797382392635814362787138, from the M 320 source's json
(`I1153-mm5/frontier/h22/W56/nh30915625h22w_D3.009156_M320.json`).

| bar (t5, m483, fixed before the run) | value | result |
|---|---|---|
| max\|F\| <= 1e-15 | 2.18e-17 | met |
| \|Delta(5) - Delta(4)\| <= 1e-12 | 1.5105e-14 (Delta(5) - Delta(4) = -1.51053896995889855804811991510355265e-14) | met |

Both bars are met, so state 4 had converged and only the filter stopped it, by t5's reading rule. Checks that could fail:
- Formation: state 5 - state 4 equals the stored dz_full to 4.1e-33 of max|z| (bar 1e-30). The same check on a state nudged
  by 1e-20 in one element (below an ulp of its high part) gives 4.5e-24 and fails, as it must. `state5_selftest.out`: the
  bars fire on state 4's own numbers (F bar) and on a planted dDelta of 2e-12 (Delta bar).
- State 5's |F|_2 and max|F| equal the t = 1 trial of the full-step run (`c5_full.jsonl`) bit for bit.

What this does not show: it is one residual at one point, with no Jacobian. It does not say that the next call's step is
small or that the pilot would have stopped on "tol" or "floor". The 1.51e-14 is |dDelta| of a step the kit's filter refuses,
so it is not a B384 row. B384 is not scored here.

t5's forecast that call 5's failure was the f64 Jacobian's floor is refuted (m483) and recorded as missed in forecast.md.
