#!/bin/zsh
# Runs every control of the sonic scan against the stored raw outputs; prints "$ command", its output and its exit code.
source ~/venv/bin/activate
cd ~/wac30/solver/harmony/larson_penston
R=~/outac30/raw
C="python3 sonic_scan_controls.py --csv $HOME/outac30/sonic_scan_controls.csv"
run() { echo "\$ $*"; "$@"; echo "exit $?"; echo; }
LP=2.341117280580046198337387733076470394181338481704335123
HA=0.73907275734887182806408141883656333460782795
LP56=$(python3 -c "import mpmath as mp; mp.mp.dps=60; print(mp.mpf('$LP')*mp.mpf('0.75'))")
LP14=$(python3 -c "import mpmath as mp; mp.mp.dps=60; print(mp.mpf('$LP')*mp.mpf('1.4'))")
echo "== C6 series (scan's LP series against lp_core)"
run ${=C} series
echo "== C1 homogeneous solution, gamma = 1 (resonant H root, found by the res stage at t = 0)"
run ${=C} check C1_homogeneous_g1_ys3 $R/r1d/res_a.jsonl --target 3 --tol 1e-20 --root H --tmax 1e-20
echo "== C2 stored Larson-Penston, gamma = 1"
run ${=C} check C2_LP_g1 $R/s1g/roots_0.jsonl $R/s1g/roots_1.jsonl $R/s1g/roots_2.jsonl $R/s1g/roots_3.jsonl --target $LP --tol 1e-20 --root O
echo "== C3 stored Hunter A, gamma = 1"
run ${=C} check C3_HunterA_g1 $R/s1e/roots_0.jsonl --target $HA --tol 1e-18 --root H
echo "== C4 planted: pressure coefficient pS (the equation changes, the homogeneous solution moves to 3 sqrt(pS))"
run ${=C} check C4a_plant_pS0.5625_ys2.25 $R/rp1/res.jsonl --target 2.25 --tol 1e-20 --root H --tmax 1e-20
run ${=C} check C4c_plant_pS1.96_ys4.2 $R/rp2/res.jsonl --target 4.2 --tol 1e-20 --root H --tmax 1e-20
echo "== C4 moved Larson-Penston (scaled by sqrt(pS): read off the data first, then checked against two-sided shooting)"
run ${=C} check C4b_movedLP_pS0.5625_scaled $R/p1/roots_0.jsonl $R/p1/roots_1.jsonl --target $LP56 --tol 1e-18 --root O
run ${=C} check C4d_movedLP_pS1.96_scaled $R/p2/roots_0.jsonl $R/p2/roots_1.jsonl --target $LP14 --tol 1e-18 --root O
echo "== C5 gamma = 1.25: Larson-Penston (stored 25 digits) and the homogeneous solution (a tangent zero)"
run ${=C} check C5a_LP_g1.25 $R/g125/deepB_0.jsonl $R/g125/deepB_1.jsonl $R/g125/deepB_2.jsonl --target 2.951973706507359257203353 --tol 1e-15 --root O
run ${=C} check C5c_homogeneous_g1.25_at1e-20 $R/g125/deepHP.jsonl --target fried:1.25:1 --tol 1e-20 --root H --classes TANGENT,ZERO
run ${=C} check C5c_homogeneous_g1.25_at1e-17 $R/g125/deepHP.jsonl --target fried:1.25:1 --tol 1e-17 --root H --classes TANGENT,ZERO
echo "== mutation controls: each claim must FAIL on the mutated run"
run ${=C} check M1_slope_d1=1e-3_homog_g1 $R/m1/res.jsonl --target 3 --tol 1e-20 --root H --tmax 1e-20 --expect fail
run ${=C} check M2_pS=1+1e-6_homog_g1 $R/m2/res.jsonl --target 3 --tol 1e-20 --root H --tmax 1e-20 --expect fail
run ${=C} check M3_O_root_only_homog_g1 $R/m3/res.jsonl --target 3 --tol 1e-20 --root any --tmax 1e-20 --expect fail
echo "== M4 grid spacing and M5 breakdown sign (offline, from the gamma = 1 scan)"
run python3 sonic_scan_offline.py $R/s1d/points_all.jsonl --targets 'H:0.739072757348871828,O:2.3411172805800462,H:1.10244220100349,H:0.971333952344967,H:1.00896690563465' --csv $HOME/outac30/sonic_scan_offline.csv
echo "== independent float64 check of the regular solutions (gamma = 1)"
run python3 sonic_scan_xcheck.py --csv $HOME/outac30/sonic_scan_xcheck.csv $R/s1e/roots_0.jsonl $R/s1e/roots_2.jsonl $R/s1g/roots_0.jsonl $R/s1g/roots_1.jsonl $R/s1g/roots_2.jsonl $R/s1g/roots_3.jsonl $R/c1/roots_0.jsonl $R/c1/roots_1.jsonl
echo "== independent two-sided shooting (yahil_shoot.py Newton, 256 bits, order 48) at the scan's solutions"
run ${=C} shoot --name C4b_shoot_pS0.5625 --pS 0.5625 --ws 0.42714647757938692825626847165933681824 --R0 0.8329080524692469480782274972 --ys 1.75583796043503464875304079982680794034 --root O --Lref -0.5698 --tol 1e-18
run ${=C} shoot --name C4d_shoot_pS1.96 --pS 1.96 --ws 0.42714647757938692825626847173751477453 --R0 0.8329080524692469480782276545 --ys 3.27756419281206467767234282574350268522 --tol 1e-18
run ${=C} shoot --name C5b_shoot_g1.25_O_ys8.836_tol1e-18 --gamma 1.25 --pS 1 --ws 0.1077097647804287789945655 --R0 0.00918854098552777043353 --ys 8.836280761708891975551055 --ym 4.0 --ya 1.5 --ds 0.5 --root O --Lref -0.41694 --tol 1e-18
run ${=C} shoot --name C5b_shoot_g1.25_O_ys8.836_tol1e-12 --gamma 1.25 --pS 1 --ws 0.1077097647804287789945655 --R0 0.00918854098552777043353 --ys 8.836280761708891975551055 --ym 4.0 --ya 1.5 --ds 0.5 --root O --Lref -0.41694 --tol 1e-12
