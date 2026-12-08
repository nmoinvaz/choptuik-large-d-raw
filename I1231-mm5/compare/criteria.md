# I1231-mm5/compare: criteria for grading the #1231 lifts against hp/data/delta_all.csv

Written 2026-12-08 20:33 UTC, before any lifted value is differenced against the table. Order of t5 (2026-12-08):
OK within the table row's err, WATCH within 3x, BAD beyond, and a control that must fire.

## What was read before this was written

Flags only, no Delta compared: which (D, M) have a record, `converged`, |F|, the pass, the source.
The table's column layout and, for D < 4, each row's M, kind, err and err_kind (never its Delta).
My own D 3.05 record (M 512) was shown in the log, so I have seen that lifted Delta once. It is not hidden from the grader.

## Inputs

| input | where | pinned at |
|---|---|---|
| table | `hp/data/delta_all.csv` of the code repository | origin/main b160eb04; the file's last commit is 2ec3320e |
| lifts | raw `I1231-dh170`, `-dh370`, `-macm3`, `-mm5` on origin/main of choptuik-large-d-raw | folder commits f45c59530, f7453bceb, 61a181900, 051a1f58d (raw head 9ed273b52) |
| the three lifts still running on this machine (D 3.04355, 3.04375, 3.044375) | not read here | they have no final record; D 3.04355 has a pass-1 record in the live folder, not on origin/main |

The grader prints the sha256 of the table and of every file it reads.

## The value that is graded

1. The lifted value at one (D, M) is the last record of `out/lift_D<D>_points.jsonl` with that M and `converged: true`.
   The points file is the source, not `lift_D<D>.jsonl`: the lift's own record is written after the timing step, which
   the lifts that died at the state-name bug never reached.
2. A lift needs its pass 2 (source "pass 2 (re-planned)") for that (D, M). A record from pass 1 alone is `provisional`:
   listed, differenced, not counted in the totals.
3. Delta = `Delta` + `Delta_lo`, summed in decimal at 60 digits. The table's Delta is read as its full decimal string
   (34 digits), never through a float.
4. The top converged M of a D is the highest M with a graded record. A (D, M) with `converged: false` is listed with its
   |F| and is never graded.
5. The three floor-stalled records are marked `floor`: pass 2 not converged, |F| 1.2e-28 to 2.1e-28, namely dh370
   D 3.0875 and D 3.08125 at M 384 and D 3.1 at M 512. For those three the last record of the highest M is graded in
   its own class, `floor`, and the next lower converged M of the same D is also given (graded as an ordinary row where
   it exists). They are never added to the OK/WATCH/BAD totals.

## The grade

r = |Delta_lift(top converged M) - Delta_table| / err_table, with err_table from the table row of that D.

| r | verdict |
|---|---|
| r <= 1 | OK |
| 1 < r <= 3 | WATCH |
| r > 3 | BAD |

A row whose err_table is 0 or empty is UNGRADED and is named. The table row must have the same D to 1e-12 and kind
`dd`. A D that has no table row, or a table row of another kind, is named and not graded.

The change between successive M is Delta(M_i) - Delta(M_(i-1)), signed. The first step of a ladder is taken from the
table row when the table's M equals the ladder's start M, which `source`/`start_M` shows. Where it does not, the first
step is left empty and the mismatch is named.

The estimator the issue gives for a new error bar is |Delta(M_top) - Delta(M_next lower)| of the same ladder. It is
reported as `err_new`, with the ratio err_table / err_new. It is an estimator, not a bound.

## Controls (each must be able to fail, and each is run by the grader on every call)

| control | what it does | passes when |
|---|---|---|
| C1 shift | table Delta moved by 10 x err_table away from the lifted value | every graded row is BAD |
| C2 self | table Delta replaced by the lifted value | every graded row is OK |
| C3 err | err_table scaled by 100 | the OK/WATCH/BAD counts differ from the real ones |
| C4 floor | the grader is run with `--mutate=nofloor`, which counts the three floor rows in the totals | its totals differ from the real ones |

A control that does not behave this way exits the grader with rc 2 and nothing is quoted. `--mutate=nofloor` and
`--mutate=err100` are the runnable mutations.

## Prediction (before the numbers)

The table's err is the change from the next lower M. For a geometric decay of the error with M, a lift to a higher M
differs from the lower one by less than that err, so r < 1. I expect every ordinary row OK, and r mostly well below 1
at the long steps (M 384 to 512). The likeliest WATCH or BAD are the M 80 rows (D 3.72 to 3.8, err from neighbours,
not from a change in M) and any ladder whose lifted M is only one step above its table M. Rows where the next M did not
converge keep the lower lift as their top.

## Stop rules

- Any BAD row (floor class included) stops step 3 (how the lift values would enter the table) until the cause is known.
  The cause is looked for inside this step, in the records and logs.
- A control that fails stops everything and is reported.
- Nothing here changes the table, the code repository, or another machine's folder. Output goes to
  `I1231-mm5/compare/` of the raw repository, committed from `~/Source/raw-i1177-pub`, never from the live clone.

## Amendment 1 (before the grader was first run; nothing differenced yet)

C3 as written (err x 100 changes the counts) cannot fire if every row is already OK. It is replaced by two controls
that fire whatever the real counts are:

| control | what it does | passes when |
|---|---|---|
| C3a err small | err_table x 1e-9 | every graded row is BAD |
| C3b err large | err_table x 1e9 | every graded row is OK |

C1, C2 and C4 stand. The runnable mutation for C3 is `--mutate=err1e9` (it grades with err x 1e9 and must therefore
fail C3a). Rows whose lifted and table Delta are equal to 60 digits are named; they would be OK under C3a.
