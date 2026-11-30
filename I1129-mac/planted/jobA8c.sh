{
P=/private/tmp/claude-501/-Users-nathan-Source-choptuik-large-d/93c46acf-12fa-4cec-bdfa-fe7074d92047/scratchpad/raw1129/I1129-mac/planted
PY=/Users/nathan/venv-314/bin/python
S1=$P/D1000_kc240_xl_fm0.npz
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
py() {
  log $1 start
  shift_name=$1; shift
  nice -n 10 $PY "$@" > $shift_name.log 2>&1
  log $shift_name "rc $? end"
}
( py cmpc_D1000_a8_b106_b326_scale_km1 ampl.py cmp ampl_D1000_a8_b106.npz ampl_D1000_a8_b326.npz 106 --K=499 --mutate=scale_km1
  py model_rec model_rec.py --out=model_rec.json
  py model_rec_mut_nu model_rec.py --mutate=nu
  one ampl_D2000_a8_b326 $S2 999 326
  one ampl_D2000_a8_b106 $S2 999 106 ) &
( until grep -q "ampl_D2000_a8_b213 rc" $P/runs.txt; do sleep 20; done
  one ampl_D1000_a8_b641 $S1 499 641 ) &
wait
exit
}
