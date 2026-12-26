#!/bin/bash
# runs every control of this task in turn; each line: exit code, expected, command; output tails in ctl_out/
cd ~/wballclose/solver/inner_conv; C=$HOME/in361b/centre_36_m131.json; O=$HOME/outballclose; mkdir -p $O/ctl_out; export OMP_NUM_THREADS=1
PAR="--q=0.8 --abs=1.37e-20 --tailmult=2e4 --kappa=1e-4 --JM=128 --sigmas=0.05 --h2env=147:1:0.2231 --h3=extend"
i=0
run() { want=$1; shift; i=$((i+1)); nice -n 10 "$@" > $O/ctl_out/$i.log 2>&1; rc=$?; echo "$(date -u +%H:%M) exit $rc (want $want): ${*:3} :: $(tail -n 1 $O/ctl_out/$i.log | cut -c1-150)" >> $O/controls.log; }
: > $O/controls.log
PY=~/venv/bin/python
run 0 $PY mode_cut_ball.py planted --L=24 --J=12 --beta=0.02 --K=64 --m=24 --expect=close --dir=/tmp/pl_a --csv=data/mode_cut_ball2.csv --label=planted_L24_J12_beta0.02
run 0 $PY mode_cut_ball.py planted --L=24 --J=12 --beta=3.0 --K=64 --m=24 --expect=close --dir=/tmp/pl_b --csv=data/mode_cut_ball2.csv --label=planted_L24_J12_beta3.0
run 0 $PY mode_cut_ball.py planted --L=24 --J=12 --beta=300.0 --K=64 --m=24 --expect=refuse --dir=/tmp/pl_c --csv=data/mode_cut_ball2.csv --label=planted_L24_J12_beta300.0
run 0 $PY mode_cut_ball.py planted --L=24 --J=12 --beta=3.0 --K=64 --m=24 --domega=1e-3 --expect=close --dir=/tmp/pl_d --csv=data/mode_cut_ball2.csv --label=planted_L24_J12_beta3.0_domega1e-3
run 1 $PY mode_cut_ball.py planted --L=24 --J=12 --beta=3.0 --K=64 --m=24 --domega=1e-3 --expect=close --dir=/tmp/pl_e --mutate=noomega
run 0 $PY mode_cut_ball.py slackcheck $C --JM=40 $PAR
run 1 $PY mode_cut_ball.py slackcheck $C --JM=40 $PAR --mutate=oldslack
run 0 $PY mode_cut_ball.py majcheck $C $PAR
run 1 $PY mode_cut_ball.py majcheck $C $PAR --mutate=maj_half
run 0 $PY mode_cut.py h2x $C --abs=1.37e-20 --Js=100,110,120 --xs=1.23,1.25 --q=0.8
run 1 $PY mode_cut.py h2x $C --abs=1.37e-20 --Js=100,110 --xs=1.23 --q=0.8 --mutate=nogain
run 0 $PY mode_cut.py h1const $C $PAR --NUc=90 --csv=data/mode_cut_h1.csv
run 1 $PY mode_cut.py h1const $C $PAR --NUc=90 --mutate=h1small
run 0 $PY mode_cut_ball.py provcontrols $C --cache=$O/small/c8.npz --oldcache=$O/float/base.npz --work=$O/small/prov2
run 0 $PY mode_cut.py h2xcheck $C --abs=1.37e-20 --q=0.8 --Jmax=200
run 1 $PY mode_cut.py h2xcheck $C --abs=1.37e-20 --q=0.8 --Jmax=200 --mutate=shrink
run 0 $PY mode_cut_ball.py controls $C --work=$O/ctl_work
echo done >> $O/controls.log
