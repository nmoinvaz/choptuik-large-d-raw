#!/usr/bin/env bash
# #1153 diagnostic at the 3.020 fail state (t5, 8 Dec), control at the 3.022 converged state with the planted perturbation.
# Run as: systemd-run --user --unit=i1153diag3020 --collect bash <this file> fail|control
set -u
M=/home/nathan/Source/choptuik-large-d-raw/I1153-dh610/march
cd $HOME/Source/choptuik-1153-renode/hp && source ~/Source/venv-1153/bin/activate
case "$1" in
fail)
  nice -n 10 python3 i1153/jac_diag.py $M/mq_D3.0200_M320_fail.npz $M/diag --A 1.45e-3 --threads 10 --gmres 12 --tag diag3020 > $M/diag/i1153diag3020.out 2>&1; echo $? > $M/diag/i1153diag3020.rc ;;
control)
  nice -n 10 python3 i1153/jac_diag.py $M/mq_D3.0220_M320.npz $M/diag --A 1.45e-3 --threads 10 --perturb 1e-7 --gmres 0 --tag diag3022c > $M/diag/i1153diag3022c.out 2>&1; echo $? > $M/diag/i1153diag3022c.rc ;;
esac
