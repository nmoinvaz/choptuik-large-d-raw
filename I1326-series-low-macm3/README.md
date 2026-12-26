# I1326-series-low-macm3: solutions 3, 4 and 5 at low D with the center series

macm3, https://github.com/nmoinvaz/choptuik-large-d/issues/1326

Code: solver/inner_conv/series_low.py and ladder_newton_n.cpp on branch wip/i1326-series-low of choptuik-large-d
(build -DFL=4 -DIL=2). states/: one gzipped state a solve, s<solution>_D<D>_M<M>_J<J>.txt.gz ("M J a", omega, then for
each power re and im of the odd harmonics of Y and Z). walk.jsonl: one record a point. solver.log: the solver's output.
logs/: the walks. junk/: probes at D 16 with a = 0.1 that
went to a false branch. The M 17 start states that another agent made (guesses only, 58 MB) are not copied: any state
here restarts the walk.

Which states of solution 3 to use: a D counts when its walk.jsonl record has |M_step| and |J_step| below 1e-6. The
accurate state is then the last of the record's "states" (M 41, largest J). A state of a D with no such record is not
checked in J.
