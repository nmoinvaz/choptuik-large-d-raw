# RESUME #1326s5low (dh610-fedora, 26 Dec 2026)

State: solution 5 has 29 center-series rows, D 39.6 to 9.5. t5 holds D 9.5 (end row, quintic miss 3.9e-6, a second solver computes it; do not ask for its value). Nothing is running. No series solve below D 9.5 until t5 hands out the next task (solution 5 below D 9.5 with the faster solver).

Paths
- worktree `~/Source/choptuik-1326s5low`, branch `wip/i1326-s5-low` (code tip ffe12a95e, report commit f44c467c7 on top: t5 drops it)
- out dir `~/Source/out-1326s5low` (walk dirs walk walk49 walk14 walk17 walk12 walk18 walk19 walk20 walk21 walk125, bin/ladder_newton_e, forecast.md, REPORT.md, j_rate.log)
- raw push: `bash ~/Source/out-1326s5low/pushraw.sh "title"` (clone `~/Source/raw-1326s5low-push`, folder I1326-s5low-dh610; guard keeps INDEX.md diff at 4 lines or fewer; last push c432ed4a)
- venv `~/Source/venv-1326n/bin/python`

Table (from solver/inner_conv; walk21 before walk125)
  O=~/Source/out-1326s5low; A="$O/walk $O/walk49 $O/walk14 $O/walk17 $O/walk12 $O/walk18 $O/walk19 $O/walk21 $O/walk125 --main=../../hp/data/solutions_all_D.csv"
  python series_low.py table $A --write=../../hp/data/points_series_s5low.csv --rows=data/nodes_five.csv   (exit 1: four known failures)
J step rate: `python j_rate.py $O/walk ... $O/walk20 $O/walk21 $O/walk125` (e-fold J 46 at D 11, 63/60 at D 10.5, 73 at D 10; +12 per 0.5 D)

Next-D recipe (series_low.py walk): D 9.0 would need M 65, J about 3800 to 4400 (J step -3.2e-7 over 470 at D 9.5, e-fold about 85); memory about 3 GB per solve at 4 threads (not the M^2 J model, which over-predicts 4x); per step 400 to 700 s at M 65 J 3100 to 3570.
Rules: no subagents, no rm, no issue comments, never push to main, hc replies to nathans-macbook-air-m5-3/t5, commit titles <= 72 chars, no attribution trailer, start a unit for any long solve and wait with wait-arriba.
