{
P=/private/tmp/claude-501/-Users-nathan-Source-choptuik-large-d/93c46acf-12fa-4cec-bdfa-fe7074d92047/scratchpad/raw1129/I1129-mac/planted
PY=/Users/nathan/venv-314/bin/python
S1=$P/D1000_kc240_xl_fm0.npz
MOB=/private/tmp/claude-501/-Users-nathan-Source-choptuik-large-d/93c46acf-12fa-4cec-bdfa-fe7074d92047/scratchpad/mob1129
export PYTHONPATH=/private/tmp/claude-501/-Users-nathan-Source-choptuik-large-d/93c46acf-12fa-4cec-bdfa-fe7074d92047/scratchpad/site1129b
cd $P
log() { echo "== $1 $2 $(date -u '+%Y-%m-%d %H:%M:%S')" >> $P/runs.txt; }
one() {
  log $1 start
  nice -n 10 $PY ampl.py run $S1 $MOB 499 $3 $1.npz --hmob=$2 > $1.log 2>&1
  log $1 "rc $? end"
}
py() {
  nm=$1; shift
  log $nm start
  nice -n 10 $PY "$@" > $nm.log 2>&1
  log $nm "rc $? end"
}
pair() {
  A=$1
  one ampl_D1000_a${A}_b106 $A 106
  one ampl_D1000_a${A}_b326 $A 326
  py cmp_D1000_a${A}_b106_b326_K499 ampl.py cmp ampl_D1000_a${A}_b106.npz ampl_D1000_a${A}_b326.npz 106 --K=499 --json=cmp_D1000_a${A}_b106_b326_K499.json
  py cmpc_D1000_a${A}_b106_b326_scale ampl.py cmp ampl_D1000_a${A}_b106.npz ampl_D1000_a${A}_b326.npz 106 --K=499 --mutate=scale --bar=2.3e-25
  py cmpc_D1000_a${A}_b106_b326_scale_km1 ampl.py cmp ampl_D1000_a${A}_b106.npz ampl_D1000_a${A}_b326.npz 106 --K=499 --mutate=scale_km1 --bar=2.3e-25
}
( until grep -q "ampl_D1000_a8_b641 rc" $P/runs.txt; do sleep 20; done
  pair 63 ) &
( until grep -q "ampl_D2000_a8_b106 rc" $P/runs.txt; do sleep 20; done
  pair 511 ) &
wait
exit
}
