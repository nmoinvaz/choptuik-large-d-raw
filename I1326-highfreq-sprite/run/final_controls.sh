#!/bin/bash
# every control of notes/HIGH_FREQUENCY.md section 5, once; one line each: exit code and the decisive line
cd ~/w1326hf/solver/inner_stokes; R=~/out1326hf/raw/I1326-highfreq-sprite; PC=~/out1326hf/pc; PY=~/venv/bin/python
run() { local label=$1; shift; out=$("$@" 2>&1); rc=$?; echo "[$rc] $label :: $(echo "$out" | tail -1 | cut -c1-170)"; }
run "gap_count.py selftest" $PY gap_count.py selftest
run "gap_count.py selftest --mutate=corners" $PY gap_count.py selftest --mutate=corners
run "hf_points.py selftest" $PY hf_points.py selftest --seed=$R/seed3/g_grid.jsonl
run "hf_points.py selftest --mutate=predictor" $PY hf_points.py selftest --seed=$R/seed3/g_grid.jsonl --mutate=predictor
for pt in 0.750000_2.050000 1.250000_1.950000; do
  for t in r06 r09 phi2 phi3 rho10 rate1e9 rho08p256 ; do [ -f $PC/${t}_$pt.json ] && run "path_check compare $t $pt" $PY path_check.py compare $PC/std_$pt.json $PC/${t}_$pt.json; done
  run "path_check compare ccw $pt --differ=1e-3" $PY path_check.py compare $PC/std_$pt.json $PC/ccw_$pt.json --differ=1e-3
  run "path_check compare r06 $pt --mutate=shift" $PY path_check.py compare $PC/std_$pt.json $PC/r06_$pt.json --mutate=shift
done
run "path_check compare rho08 (128 bits) 0.75,2.05 (expected FAIL: precision)" $PY path_check.py compare $PC/std_0.750000_2.050000.json $PC/rho08_0.750000_2.050000.json
run "path_check compare rho07p512" $PY path_check.py compare $PC/std_0.750000_2.050000.json $PC/rho07p512_0.750000_2.050000.json
run "gap_count.py cells --dir=D (areas 7, 8, 9)" $PY gap_count.py cells --dir=$R --csv=data/gap_count_cells.csv
run "gap_count.py cells --dir=D --mutate=sheet" $PY gap_count.py cells --dir=$R --mutate=sheet
run "gap_count.py plant --dir=D --gaps=7,8,9" $PY gap_count.py plant --dir=$R --gaps=7,8,9
run "gap_count.py plant --dir=D --gaps=7,8,9 --mutate=noplant" $PY gap_count.py plant --dir=$R --gaps=7,8,9 --mutate=noplant
run "gap_count.py noise --dir=D" $PY gap_count.py noise --dir=$R
run "gap_count.py noise --dir=D --mutate=noise" $PY gap_count.py noise --dir=$R --mutate=noise
G=(--grid=$R/series/g_grid.jsonl --grid=$R/chainA/g_grid.jsonl --grid=$R/chainU/g_grid.jsonl --grid=$R/gap7/g_grid.jsonl)
rm -f data/hf_series.csv
for w in 0.5 1.0 2.0 2.55 3.0 3.05 3.55 4.0; do run "hf_series.py series --w=$w" $PY hf_series.py series $G --w=$w --amax=1.6 --csv=data/hf_series.csv; done
run "hf_series.py series --w=2.0 --mutate=bound" $PY hf_series.py series $G --w=2.0 --amax=1.6 --mutate=bound
