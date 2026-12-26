# I1326-series-low-macm3: solutions 3, 4 and 5 at low D with the center series

macm3, https://github.com/nmoinvaz/choptuik-large-d/issues/1326

Code: solver/inner_conv/series_low.py (walk, table), ladder_newton_n.cpp (build -DFL=4 -DIL=2) and
series_low_fields.py (the field equations on a state) on branch wip/i1326-series-low of choptuik-large-d. states/: one gzipped state a
solve, s<solution>_D<D>_M<M>_J<J>.txt.gz ("M J a", omega, then for each power re and im of the odd harmonics of Y and
Z). walk.jsonl: one record a point. solver.log: the solver's output. logs/: the walks, probes and checks. junk/: probe
solves (mostly M 17) and one-more-step checks; none is a point, and the D 16 probes with a = 0.1 went to a false branch.
The M 17 start states that another agent made (guesses only, 58 MB) are not copied: any state here restarts the walk.

Which states of solution 3 to use: a D counts when its walk.jsonl record has |M_step| and |J_step| below 1e-6. The
accurate state is then the last of the record's "states" (M 41, largest J). A state of a D with no such record is not
checked in J. Lowest D counted: 8.8. The one solution 4 record (D 46, a = 0.07) is not used; that solution was stopped
here.

Field check (series_low_fields.py STATE D): logs/fields_all.log is the 16 states behind the table, all exit 0;
logs/fields_controls.log the runs that must fail. logs/fields_D9.4.log and fields_D8.8*.log are the earlier attempts
with series_state_check.py, which fails at low D because the series of E does not reach the light cone.
