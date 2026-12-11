#!/bin/bash
# final-code runs for the report; logs in runs/ (each log ends with "exit N")
source ~/venv/bin/activate
cd ~/wac21
OUT=~/outac21/runs
CODE=solver/proof/implosion_r_enclose.py
run() { name=$1; shift; ( nice -n 10 python3 $CODE "$@" > $OUT/$name.log 2>&1; echo "exit $?" >> $OUT/$name.log ) ; }
# stage 1: centre (needed by the rest)
run center_main center --out $OUT/centre_final.json
# stage 2: 4 in parallel
run enclose_main enclose --center $OUT/centre_final.json --out $OUT/enclose_main.json &
run plant_1790 enclose --center $OUT/centre_final.json --plant 1.0790 --displace 3e-11 --box 1e-10 --rounds 8 &
run plant_1800 enclose --center $OUT/centre_final.json --plant 1.0800 --displace -3e-11 --box 1e-10 --rounds 8 &
run displace_plus enclose --center $OUT/centre_final.json --displace 3e-11 --box 1e-10 --rounds 8 &
wait
run displace_minus enclose --center $OUT/centre_final.json --displace -3e-11 --box 1e-10 --rounds 8 &
run mut_ode_c2_failfast enclose --center $OUT/centre_final.json --mutate ode_c2 --expect-fail &
run center_ode_c2 center --mutate ode_c2 --iters 8 --out $OUT/centre_ode_c2.json &
run selftest_final selftest &
wait
run enclose_ode_c2_own enclose --mutate ode_c2 --center $OUT/centre_ode_c2.json --box 1e-22 --rounds 8 &
run center_match_p center --mutate match_p --iters 8 --out $OUT/centre_match_p.json &
run center_side_minus center --mutate side_minus --iters 8 --out $OUT/centre_side_minus.json &
wait
run enclose_match_p_own enclose --mutate match_p --center $OUT/centre_match_p.json --box 1e-22 --rounds 8 &
run enclose_side_minus_own enclose --mutate side_minus --center $OUT/centre_side_minus.json --box 1e-22 --rounds 8 &
wait
echo ALLDONE > $OUT/final_runs.done
