# I1326-s5low-dh610: solution 5 from D 60 down with the center series (#1326)

Machine dh610-fedora. Task from t5 (hc), branch wip/i1326-s5-low of choptuik-large-d. Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1326

- forecast.md: forecasts and their scores
- step2/D*: M and J steps at D 60.7771, 50 and 46 (chain.py, chain2.py; chain.jsonl, solver.log, the M 41 J 170 states)
- walk/: series_low.py walk of solution 5 (walk.jsonl, walk.log, solver.log, states/)
- build: ladder_newton_n.cpp of e6704cab8 (wip/i1326-newton-stop), -DFL=5 -DIL=3 (ladder_newton_il3), -DFL=6 -DIL=4; before 02:04 UTC 26 Dec of the series-low branch's version
