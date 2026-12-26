# I1326-1326s6: the sixth echoing solution over D, states, logs and records (#1326)

Machine: win2 (desktop-pc)

https://github.com/nmoinvaz/choptuik-large-d/issues/1326

Code: choptuik-large-d branch wip/i1326-s6-all: hp/sixth_walk.py (32 points), hp/sixth_grid.py (finer grids),
hp/fourth_solution_low.py with --solution=6 (the table). Seeds are from the folders I1326-ladder, I1326-win2-ladder and
I1326-owntails-fleet.

s/<run>/D<D>.npz are states (load_o of hp/octo_corrector.py) with <state>.jsonl records, s/<run>/walk.jsonl one row per D,
logs/ the output of each run, forecast.md the forecasts written before the runs.

prior/ holds copies of two D 50 states from I1326-win2-ladder/grid (48 and 64 points), used by the table as a grid check only.

node08/ is D 63 on 48 points with a seventh node at x = 0.8, a test of the last node's effect on Delta.
prior/ also holds the states of D 74 on 48 and 32 points with 11 free harmonics (I1326-win2-ladder) and of D 46
(I1326-owntails-fleet/dh170/s6_48), checks only.
s/ties/ holds the solves with 11 free harmonics. check/ holds states that give no row: pilots, the node test copies, a
second chain's D 40 (ties260) and an unfinished 48-point D 40 whose tails are tied wrongly (full40).
