#!/bin/bash
# the march driver's ladder 3.028 .. 3.020 cannot finish inside the budget (a D takes about 1.5 h): when D 3.026 is done, replace
# the driver by one whose ladder ends at 3.024, so that 3.024 is the last D (tol 1e-28, then the replan). A finished D is skipped.
# Stops the old unit within seconds of the done file, while the driver is still in the next D's build (the build writes its npz last).
M=$HOME/Source/choptuik-large-d-raw/I1153-dh610/march
R=$HOME/Source/choptuik-large-d-raw/I1153-dh610
HP=$HOME/Source/choptuik-1153-renode/hp
until [ -f $M/mq_done_D3.026.txt ] || [ -f $M/march_stopped.txt ]; do sleep 2; done
[ -f $M/march_stopped.txt ] && exit 1
systemctl --user stop i1153mq-m320.service
echo "old unit stopped $(date -u '+%Y-%m-%d %H:%M:%S') UTC" >> $M/swap_mq.log
systemd-run --user --unit=i1153mq2-m320 --collect -p RuntimeMaxSec=14400 bash -lc "cd $HP && source ~/Source/venv-1153/bin/activate && nice -n 10 python3 i1153/march_rn.py $M $R/renode/rnpr_D3.0310_M320.npz $R/pilot/p5y_D3.0300_M320.npz $R/pilot/p5x_D3.0325_M320.npz 3.028 3.026 3.024 --tag mq --threads 10 >> $M/i1153mq2.out 2>&1; echo \$? > $M/i1153mq2.rc"
echo "new unit started $(date -u '+%Y-%m-%d %H:%M:%S') UTC" >> $M/swap_mq.log
