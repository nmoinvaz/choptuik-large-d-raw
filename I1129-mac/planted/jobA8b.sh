{
P=/private/tmp/claude-501/-Users-nathan-Source-choptuik-large-d/93c46acf-12fa-4cec-bdfa-fe7074d92047/scratchpad/raw1129/I1129-mac/planted
PY=/Users/nathan/venv-314/bin/python
S2=/private/tmp/claude-501/-Users-nathan-Source-choptuik-large-d/93c46acf-12fa-4cec-bdfa-fe7074d92047/scratchpad/states/I1098-mac-a_ladder_records_D2000_release_ls_h25_D2000.0000.npz
MOB=/private/tmp/claude-501/-Users-nathan-Source-choptuik-large-d/93c46acf-12fa-4cec-bdfa-fe7074d92047/scratchpad/mob1129
export PYTHONPATH=/private/tmp/claude-501/-Users-nathan-Source-choptuik-large-d/93c46acf-12fa-4cec-bdfa-fe7074d92047/scratchpad/site1129b
cd $P
log() { echo "== $1 $2 $(date -u '+%Y-%m-%d %H:%M:%S')" >> $P/runs.txt; }
one() {
  log $1 start
  nice -n 10 $PY ampl.py run $2 $MOB $3 $4 $1.npz --hmob=8 > $1.log 2>&1
  log $1 "rc $? end"
}
cmpj() {
  log $1 start
  nice -n 10 $PY ampl.py cmp $2 $3 $4 --K=$5 --json=$1.json $6 > $1.log 2>&1
  log $1 "rc $? end"
}
( one ampl_D2000_a8_b213 $S2 999 213 ) &
( cmpj cmp_D1000_a8_b106_b326_K499 ampl_D1000_a8_b106.npz ampl_D1000_a8_b326.npz 106 499
  cmpj cmpc_D1000_a8_b106_b326_scale ampl_D1000_a8_b106.npz ampl_D1000_a8_b326.npz 106 499 --mutate=scale
  log model_rec_quick start; nice -n 10 $PY model_rec.py --quick > model_rec_quick.log 2>&1; log model_rec_quick "rc $? end"
) &
wait
exit
}
