# I1107-dh610: form S at negative n (#1107), the runs on dh610

Machine: dh610 (Fedora 45, i7-12700), at most 4 threads at nice 10. Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1107

The scripts are in `hp/i1107/` of the branch `wip/i1107-negn` of choptuik-large-d; each CSV row names the commit it
ran on. The Mac's runs, the step 1 checks and the bars are in `I1107-mac/`.

## step2/

`planted3.csv` (bars 1-2 at 87554a0d, the code of record; logs and records in `planted3/`, script `run_planted.sh`):
Bratu's fold and the pole control on both paths of `negn_cont.py planted`: `arc` (arclength from lam = 1) and `fix`
(fixed-e march, then an arclength turn after a de_min stop; the path of the n < 0 march). Each is also judged by the
other's criteria, which must FAIL (exit 1).

| problem | path | kind | abs err e* | alpha | own criteria | other's |
|---|---|---|---|---|---|---|
| bratu | arc | fold | 3.8e-08 | 0.488 | PASS 0 | FAIL 1 |
| bratu | fix | fold | 9.1e-14 | 0.4998 | PASS 0 | FAIL 1 |
| pole | arc | pole | 0 | -1.000 | PASS 0 | FAIL 1 |
| pole | fix | pole | 1.4e-13 | -1.000 | PASS 0 | FAIL 1 |

Earlier runs, kept for the record: `planted.csv` and `planted/` (cfc675f5 and d5b584c0, the arclength path only, same
numbers at both); `planted3.old2/` (00f6ed98) and `planted3.old1/` (db99e165), where the pole on the arclength path
FAILED its own criteria: after 88a6fad4 the corrector refreshed its Jacobian at the residual floor, the step control
shrank ds, and the run stalled at |Delta| 6e5-9e5 within 300 steps. Fixed at 3a32caf1 (no refresh at the floor);
the pole on the fixed-e path then needed 87554a0d (judged with the march's points).

`hp16j11/`, `hp16j9/` (script `run_hp16.sh`, code b9b5f610): Newton at fixed e from hp's stored states, D 67.77 to
173.5, M 16, jP 11 and 9, x_m 0.6875, kc 260, ks 200; `hp.jsonl` has one `hp_done` record per D and `pts/` the states.
`bar3b_hp16j11.csv`, `bar3b_hp16j9.csv`: bar 3b, Delta against hp's `delta_all.csv` interpolated in e
(`negn_poscheck.py --tag hp`). All 10 points judged: max |diff| 4.9e-11 (jP 11) and 3.4e-11 (jP 9), bar 1e-9, PASS
(exit 0). Control `--mutate 1e-8`: max 1.0e-8, FAIL (exit 1). The differences are the truncation in M and jP against
hp's M >= 48, not error bars. The `.old1`/`.old2` folders are attempts at x_m 0.46875 (the horizon series diverges
from D 68 on) and with the save threshold of the first code.

`march16j11/`, `march16j9/` (script `run_pos16.sh`): the e > 0 arclength marches of amendment 2, stopped: the corrector
failed at steps above about 2e-4 in e.

## step3/

`run_neg16.sh` (code a2595fc7, unit `i1107-neg16`): for M 16 at jP 11 and jP 9, 2 processes each, the seed from hp's
states, the jump to e = −1/124, the fixed-e march to −0.03 (`fix1`), bar 4's solves at −0.02, −0.025, −0.03, bar 5's
control, and the march on to −0.065 with the turn (`fix2`). Logs `neg16j11.log`, `neg16j9.log`; records and states in
`neg16j11/`, `neg16j9/`.

- jP 9's `fix1` ended at its point 4 (e −0.01384): the next predicted start overflowed the residual, the Jacobian's
  workers raised, and the march stopped instead of halving its step (fixed in d90708a0). Its `at` solves failed the same
  way from that point (exit 1). Its `fix2` continues from point 4.
- The probes in `I1107-mac/README.md` (step3) show that from n = −124 to n = −72 the solutions form a family of 12
  dimensions in double-double, along which Δ moves freely. These marches' Δ is therefore set by their predictor, and
  they are not runs of record for bars 4–6.
