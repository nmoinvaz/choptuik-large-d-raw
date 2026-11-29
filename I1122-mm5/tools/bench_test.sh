#!/bin/bash
{
R=$HOME/Source/i1122
export HP_DIR=$R/hp_A/hp OPENBLAS_NUM_THREADS=1 HP_EXACT_RECIP=1 HP_EXACT_DMAT=1 HP_HORIZON_RELAXED=1
cd $R/hp_A/hp
PYTHONPATH=$HOME/Source/fastmul7-site nice -n 10 $HOME/venv-314/bin/python $R/bench_s.py $R/bench_test.jsonl $HOME/Source/choptuik-large-d-raw/I1098-mm5/ladder/D1291/tail/release_ls_h31_D1291.0000.npz --variant base --threads 4 --reps 1 --what qdc,ddc > $R/bench_test.log 2>&1
echo "exit $?" >> $R/bench_test.log
exit
}
