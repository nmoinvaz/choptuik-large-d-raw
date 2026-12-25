#!/bin/bash
# bench_g2.sh NAME D STATES DEG KS KC HARMS [states|states_s]: the held jump, then release_ls of p1's harmonics one after the other, timed, 4 P cores
cd ~/Source/choptuik-1328d/hp; export BENCH_OUT=~/Source/out-1328d/bench/$1; O=$BENCH_OUT; mkdir -p $O; D=$2; F=$(printf %.4f $D)
export RAYON_NUM_THREADS=4 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
run() { nice -n 10 taskset -c 0,2,4,6 ~/Source/venv-1326n/bin/python -u ~/Source/out-1328d/scratch/bench_gg.py ~/Source/choptuik-1328d/hp "$@" --threads 4 --allow_unraw; r=$?; echo "rc $r of $1 $(date -u +%T)"; return $r; }
{ bash ~/Source/out-1328d/scratch/bench_env.sh
{ [ -s $O/jump_s_D$F.npz ] || run jump $O --D $D --${8:-states} "$3" --deg $4 --held 1 --mob 8 --ks $5 --kc $6 --delta fit --tol 1e-300 --it_max 12 --ham 0 --disc 0; } &&
run release_ls $O/jump_s_D$F.npz $O --harm $7 --kmax ${7##*,} --ddelta 1e-18
bash ~/Source/out-1328d/scratch/bench_env.sh; echo end; } >> $O/run.log 2>&1
