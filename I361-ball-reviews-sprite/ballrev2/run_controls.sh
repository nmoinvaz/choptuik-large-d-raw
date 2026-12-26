#!/bin/zsh
# every control of review_ball_close.py: command, exit code, decisive line
cd ~/wballrev2/solver/inner_conv; C=$HOME/in361b/centre_36_m131.json; W=$HOME/outballrev2/work; L=$HOME/outballrev2/controls.log; export OMP_NUM_THREADS=1
run() { name=$1; shift; nice -n 10 ~/venv/bin/python review_ball_close.py "$@" > $W/ctl_$name.log 2>&1; e=$?; echo "$name | exit $e | $(tail -1 $W/ctl_$name.log | cut -c1-160)" >> $L; }
: > $L
run tailw tailw $C
run tailw_mut tailw $C --mutate=keepweight
run h2x h2x $C $W/fields_JE300.json --abs=1.37e-20 --x=1.25 --J=110
run h2x_nogain h2x $C $W/fields_JE300.json --abs=1.37e-20 --x=1.25 --J=110 --mutate=nogain
run h2x_smalls h2x $C $W/fields_JE300.json --abs=1.37e-20 --x=1.25 --J=110 --mutate=smalls
run h2x_x13 h2x $C $W/fields_JE300.json --abs=1.37e-20 --x=1.3 --J=110
run lemmaE lemmaE $C $W/fields_JE300.json
run lemmaE_mut lemmaE $C $W/fields_JE300.json --mutate=halveext
run omega20 omega $C $W/prof_J20.npz --J=20 --N=41 --K=200
run omega20_tiny omega $C $W/prof_J20.npz --J=20 --N=41 --K=200 --mutate=tiny
run dplant_y dplant $C --domega=0 --j0s=0,8 --random=0
run dplant_y_shrink dplant $C --domega=0 --j0s=0,8 --random=0 --mutate=shrink
run dplant_w dplant $C --j0s=0 --random=0 --domega=1e-6 --offdiag=1
run dplant_w_noomega dplant $C --j0s=0 --random=0 --domega=1e-6 --offdiag=1 --mutate=noomega
run flatrun flatrun $C $HOME/outballrev2/flat
run flatrun_keep flatrun $C $HOME/outballrev2/flat_keep --mutate=keepweight
run trunc trunc $C $W/fields_M215.json
run trunc_big trunc $C $W/fields_M215.json --mutate=big
echo done >> $L
