#!/bin/bash
# Every documented command at the final code state, with exit code and time. Controls (--mutate=...) are expected to exit 1 (tail --mutate=shift: 0, inert).
# Not repeated here (they take 2-3 min each on 4 processes and were run once each; their logs are hier_{A,B}_b*_*.log, a rerun of set A is hier_C_*): the K = 40 hierarchy runs, see run_K40.sh.
cd CHECKOUT/solver/harmony/magnetism; source VENV/bin/activate
O=SPRITE_OUT; Z=$O/zeros_N400.json; Z1=$O/zeros_N130.json
DS=3,4,5,6,7,8,9,10,11,12,20,50,100
run() { name=$1; exp=$2; shift 2; t0=$(date +%s); nice -n 10 python3 -I "$@" > $O/final_$name.txt 2>&1; e=$?; t1=$(date +%s); echo "[$name] exit $e (expected $exp) $((t1-t0)) s : $*"; }
run symbolic 0 wavemap_symbolic.py
for m in eqn lam src lin; do run symbolic_mutate_$m 1 wavemap_symbolic.py --mutate=$m; done
run spec_A 0 wavemap_spectrum.py run --ds $DS --dps 40 --N 150 --zm 0.5 --procs 4 --out $O/final_spec_A.json
run spec_B 0 wavemap_spectrum.py run --ds $DS --dps 80 --N 260 --zm 0.4 --procs 4 --out $O/final_spec_B.json
run spec_compare 0 wavemap_spectrum.py compare $O/final_spec_A.json $O/final_spec_B.json
run spec_mutate_coef 1 wavemap_spectrum.py run --ds 3,6,20,100 --dps 40 --N 150 --zm 0.5 --procs 4 --mutate=coef
run crosscheck 0 wavemap_spectrum.py crosscheck --ds 3,4,6 --dps 40 --n 140 --ref $O/final_spec_A.json --nroots 2
run crosscheck_mutate_coef 1 wavemap_spectrum.py crosscheck --ds 3 --dps 40 --n 140 --ref $O/final_spec_A.json --nroots 2 --mutate=coef
run winding 0 wavemap_spectrum.py winding --ds 3,6,12,100 --dps 30 --N 120 --zm 0.5 --m 120
run winding_mutate_coef 0 wavemap_spectrum.py winding --ds 6 --dps 30 --N 120 --zm 0.5 --m 120 --mutate=coef
run spec_csv 0 wavemap_spectrum.py csv $O/final_spec_A.json $O/final_spec_B.json --out $O/final_wavemap_spectrum.csv
run order0_N130 0 wavemap_hierarchy.py order0 --dps 450 --Nlam 130 --out $O/final_zeros_N130.json
run order0_mutate_coef 1 wavemap_hierarchy.py order0 --dps 450 --Nlam 130 --mutate=coef
run order0_N400 0 wavemap_hierarchy.py order0 --dps 1200 --Nlam 400 --out $O/final_zeros_N400.json
run planted 0 wavemap_hierarchy.py planted --K 9 --N 100 --dps 400
for m in weight coef drop eps b1; do run planted_mutate_$m 1 wavemap_hierarchy.py planted --K 9 --N 100 --dps 400 --mutate=$m; done
run gauge 0 wavemap_hierarchy.py gauge --K 9 --N 100 --dps 400
for m in weight coef eps b1; do run gauge_mutate_$m 1 wavemap_hierarchy.py gauge --K 9 --N 100 --dps 400 --mutate=$m; done
run gauge_mutate_drop 0 wavemap_hierarchy.py gauge --K 9 --N 100 --dps 400 --mutate=drop
for f in delta eps; do
  run residual_$f 0 wavemap_hierarchy.py residual --form $f --zeros $Z --branch 1 --K 9 --N 100 --dps 400
  for m in weight coef drop eps b1; do run residual_${f}_mutate_$m 1 wavemap_hierarchy.py residual --form $f --zeros $Z --branch 1 --K 9 --N 100 --dps 400 --mutate=$m; done
done
run diverge 0 wavemap_hierarchy.py diverge --form eps --zeros $Z --branch 1 --dps 1200
run diverge_mutate_weight 1 wavemap_hierarchy.py diverge --form eps --zeros $Z --branch 1 --dps 1200 --mutate=weight
for b in 1 2 3 4; do run convert_b$b 0 wavemap_hierarchy.py convert --delta $O/hier_B_b${b}_delta.json --eps $O/hier_B_b${b}_eps.json; done
run closed 0 wavemap_closed.py --check=$O/hier_B_b4_delta.json
for m in weight coef; do run closed_mutate_$m 1 wavemap_closed.py --mutate=$m; done
CMP="--specA $O/spec_A.json --specB $O/spec_B.json --hierA $O/hier_A_b{b}_{f}.json --hierB $O/hier_B_b{b}_{f}.json"
run compare 0 wavemap_compare.py $CMP
for m in lam1 lam2; do run compare_mutate_$m 1 wavemap_compare.py $CMP --mutate=$m; done
run compare_mutate_coef 1 wavemap_compare.py --specA $O/spec_A.json --specB $O/spec_B.json --hierA "$O/hmut_A_b{b}_{f}.json" --hierB "$O/hmut_B_b{b}_{f}.json" --branches 1
CMPN="--specA $O/specneg_A.json --specB $O/specneg_B.json --hierA $O/hier_A_b{b}_{f}.json --hierB $O/hier_B_b{b}_{f}.json"
run compare_negd 0 wavemap_compare.py $CMPN
run compare_negd_mutate_lam1 1 wavemap_compare.py $CMPN --mutate=lam1
run tail_planted 0 wavemap_tail.py planted
for m in noextrap alpha; do run tail_planted_mutate_$m 1 wavemap_tail.py planted --mutate=$m; done
run tail_planted_mutate_shift 0 wavemap_tail.py planted --mutate=shift
run tail_series 0 wavemap_tail.py series $O/hier_B_b1_eps.json $O/hier_B_b1_delta.json $O/hier_B_b2_eps.json $O/hier_B_b2_delta.json $O/hier_B_b3_eps.json $O/hier_B_b3_delta.json $O/hier_B_b4_eps.json $O/hier_B_b4_delta.json
run tail_collision_delta 0 wavemap_tail.py collision $O/hier_B_b3_delta.json $O/hier_B_b4_delta.json
run spec_neg_fine 1 wavemap_spectrum.py run --ds -5.5,-5.49,-5.48,-5.47,-5.46,-5.45,-5.44,-5.43 --dps 40 --N 150 --zm 0.5 --procs 4 --lo -4.62 --hi -4.38 --step 0.0004
run hier_csv 0 wavemap_hierarchy.py csv --in $O/hier_B_b1_eps.json --in $O/hier_B_b1_delta.json --in $O/hier_B_b2_eps.json --in $O/hier_B_b2_delta.json --in $O/hier_B_b3_eps.json --in $O/hier_B_b3_delta.json --in $O/hier_B_b4_eps.json --in $O/hier_B_b4_delta.json --in $O/hier_B_bgauge_eps.json --in $O/hier_B_bgauge_delta.json --out $O/final_wavemap_hierarchy_lambda_k.csv
echo DONE
