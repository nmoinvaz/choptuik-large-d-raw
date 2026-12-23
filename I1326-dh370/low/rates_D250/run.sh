# usage: run.sh LOG cmd args...  (second_rates.py in the worktree, form-S quad-double)
LOG=$1; shift
source ~/Source/venv-1326m/bin/activate; cd ~/Source/choptuik-1326m/hp
export HP_EXACT_RECIP=1 HP_EXACT_DMAT=1 HP_HORIZON_RELAXED=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONUTF8=1
echo "start $(date -u +%T)" > $LOG
nice -n 19 python3 -u second_rates.py "$@" >> $LOG 2>&1
echo "rc=$? $(date -u +%T)" >> $LOG
