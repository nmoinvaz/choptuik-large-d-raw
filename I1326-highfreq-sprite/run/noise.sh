#!/bin/bash
# usage: noise.sh N   (re-tunes the 5 noise points of gap N at 192 bits, order 30, local tolerance 1e-30)
cd ~/w1326hf/solver/inner_stokes; R=~/out1326hf/raw/I1326-highfreq-sprite; N=$1
export OPENBLAS_NUM_THREADS=1 PYTHONUNBUFFERED=1
mkdir -p $R/gap$N/noise
~/venv/bin/python gap_count.py noise --dir=$R --list | grep -E "^$N " | while read g A w rec; do
  nice -n 10 ~/venv/bin/python third_zero.py tune --A=$A --w=$w --from=$rec --out=$R/gap$N/noise/n_${A}_${w}.json --log=$R/gap$N/noise/n_${A}_${w}.log --M=3 --rho=0.12 --prec=192 --num_n=30 --num_tol=1e-30 --h_lin=1e30 --num_rate=1e12 > /dev/null 2>&1
  echo "$N $A $w exit $?"
done
