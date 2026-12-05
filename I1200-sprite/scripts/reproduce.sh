#!/bin/sh
# The commands that produced the results, in the order they were run (from ~/out1200).  A record, not a one-shot: the long steps are
# the run_*.sh scripts (about 5 min per window for planted_g on 3 processes).  Python is ~/venv/bin/python, always with -I.
cd /home/sprite/out1200
PY="/home/sprite/venv/bin/python -I"
# 0. data (raw/.git/info/sparse-checkout lists the folders and files read)
git clone --filter=blob:none --no-checkout --depth 1 https://github.com/nmoinvaz/choptuik-large-d-raw raw
$PY scripts/collect_tilted.py raw results/tilted_all_records.csv
# 1. g(D)
$PY scripts/march_g.py $(cat results/g/state_list.txt) --out results/g/g_above.jsonl --procs 3
$PY scripts/tilt_g.py $(cat results/g/tilted_state_list.txt) --A 1.45e-3 --out results/g/g_below_A1.45e-3.jsonl --procs 2
$PY scripts/tilt_g.py $(cat results/g/tilted_state_list.txt) --A 2.5e-3 --out results/g/g_below_A2.5e-3.jsonl --procs 2
$PY scripts/build_tables.py raw /home/sprite/w1200 results
$PY scripts/crosscheck_g.py
#    controls of the marchers
$PY scripts/march_g.py /home/sprite/w1200/hp/data/lowD_states/lowDhm_x0.000157-0.975_D3.0500_M256.npz --out results/g/control_mutate_dD1e-4_3.05_M256.jsonl --x0 0.01 --x1 0.02 --mutate 1e-4
$PY scripts/tilt_g.py raw/I1153-dh610/pilot/replan_D3.0425_M320.npz --mutate nochart --out results/g/control_tilt_nochart.jsonl
$PY scripts/tilt_g.py raw/I1153-dh610/pilot/replan_D3.0425_M320.npz --mutate shiftD --out results/g/control_tilt_shiftD.jsonl
# 2. #1200 (PROTOCOL.md written first)
scripts/run_planted_g.sh
$PY scripts/part1.py real_g --windows 3.05 --out results/p1/real_g_3.05.json
$PY scripts/part1.py real_g --windows 3.0625,3.075,3.1,3.125 --out results/p1/real_g_rest.json
scripts/run_delta.sh
$PY scripts/part1.py real_g --windows 3.05 --mutate abs --out results/p1/real_g_mut_abs_3.05.json
$PY scripts/part1.py real_g --windows 3.05 --mutate inject --inject_fam KJ  --inject_s 6e-7 --out results/p1/real_g_mut_injectKJ_3.05.json
$PY scripts/part1.py real_g --windows 3.05 --mutate inject --inject_fam K32 --inject_s 2e-6 --out results/p1/real_g_mut_injectK32_3.05.json
$PY scripts/part1.py real_g --windows 3.05 --mutate inject --inject_fam KL  --inject_s 6e-6 --out results/p1/real_g_mut_injectKL_3.05.json
$PY scripts/dc_summary.py > results/p1/dc_summary.txt
$PY scripts/spotcheck.py
# 3. #1201
for m in C R S; do $PY scripts/part2.py real --errmodel $m --out results/p2/real_$m.json; done
scripts/run_planted_p2.sh
for w in 0.05 0.1 0.2 0.4 0.7; do $PY scripts/part2.py extra --window $w --errmodel C --nreal 100 --out results/p2/extra_${w}_C.json; done
for w in 0.05 0.1; do $PY scripts/part2.py withpoint --window $w --errmodel C --nreal 100 --out results/p2/withpoint_${w}_C.json; done
scripts/run_plantedP.sh
$PY scripts/p2_pprofile.py 0.05 C; $PY scripts/p2_pprofile.py 0.05 R; $PY scripts/p2_pprofile.py 0.05 S; $PY scripts/p2_pprofile.py 0.1 C
for m in swap noerr; do $PY scripts/part2.py real --windows 0.05,0.1 --errmodel C --mutate $m --out results/p2/real_C_mut_$m.json; done
# 4. tables and report
$PY scripts/make_tables.py 3.0431231
$PY scripts/p2_summary.py
$PY scripts/key_numbers.py
python3 scripts/make_report.py
