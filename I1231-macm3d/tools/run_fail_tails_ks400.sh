#!/bin/bash
# fail_tails on the six M 192 checkpoints as saved by the stopped ks 400 lifts
R=~/Source/choptuik-large-d-raw-i1153/I1231-macm3d
source ~/Source/venv-macm3-i1153b/bin/activate
FT=~/Source/choptuik-i1231m3c/hp/i1231/fail_tails.py
S=~/Source/choptuik-i1153m3/hp/data/lowD_states
cd $R
for D in 3.7200 3.7400 3.7500 3.7600 3.7800 3.8000; do
  s=$(date +%s)
  perl -e "alarm 900; exec @ARGV" nice -n 10 caffeinate -is python -I $FT $S/lift1231_p1_D${D}_M192_ckpt.npz --threads=6 --out=$R/fail_tails_ks400.jsonl
  echo "   [D $D exit $?, $(( $(date +%s) - s )) s]"
done
