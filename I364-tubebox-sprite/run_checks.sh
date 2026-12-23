#!/bin/bash
# Part 1 table, the models against point runs, the mutations, the M = 1 control, and rho_box over a range of b (K = 3)
cd ~/w364u/solver/proof
RAW=~/rawwt364u/I364-tubebox-sprite
PY="nice -n 10 $HOME/venv/bin/python lemma6_tube_box.py"
run() { name=$1; shift; ( ulimit -v 4500000; $PY "$@" > $RAW/$name.log 2>&1; echo "$name: lemma6_tube_box.py $* exit $?" >> $RAW/exit_codes_checks.txt ); }
run orders_M3_1e-9 orders --M=3 --box=1e-9
run check_M3_1e-9_K2 check --M=3 --box=1e-9 --K=2 --npts=6
run check_M3_1e-7_K3 check --M=3 --box=1e-7 --K=3 --npts=4
run check_M3_1e-9_mut_jet check --M=3 --box=1e-9 --mutate=jet --npts=2
run mut_jet_M3_1e-9 tube --M=3 --box=1e-9 --mutate=jet
run mut_half_M3_1e-9 tube --M=3 --box=1e-9 --mutate=half
run mut_series_M3_1e-9 tube --M=3 --box=1e-9 --mutate=series
run mut_jet_M3_1e-7 tube --M=3 --box=1e-7 --K=3 --mutate=jet
run mut_half_M3_1e-7 tube --M=3 --box=1e-7 --K=3 --mutate=half
run tube_M1_2e-6 tube --M=1 --box=2e-6 --K=3 --vs=b5_path_review_lemmaS.json --json=$RAW/tube_M1_2e-6.json
run mut_jet_M1_2e-6 tube --M=1 --box=2e-6 --K=3 --mutate=jet --vs=b5_path_review_lemmaS.json
run mut_half_M1_2e-6 tube --M=1 --box=2e-6 --K=3 --mutate=half --vs=b5_path_review_lemmaS.json
run tubes_M3 tubes --M=3 --K=3 --boxes=1e-12,1e-10,1e-9,1e-8,1e-7,1e-6 --json=$RAW/tubes_M3_K3.json
run tube_M3_1e-9_sumabs tube --M=3 --box=1e-9 --corners=0
