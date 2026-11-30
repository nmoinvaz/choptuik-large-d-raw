{
P=/private/tmp/claude-501/-Users-nathan-Source-choptuik-large-d/93c46acf-12fa-4cec-bdfa-fe7074d92047/scratchpad/raw1129/I1129-mac/planted
PY=/Users/nathan/venv-314/bin/python
S1=$P/D1000_kc240_xl_fm0.npz
MOB=$P/mobw
export PYTHONPATH=/private/tmp/claude-501/-Users-nathan-Source-choptuik-large-d/93c46acf-12fa-4cec-bdfa-fe7074d92047/scratchpad/site1129b
cd $P
log() { echo "== $1 $2 $(date -u '+%Y-%m-%d %H:%M:%S')" >> $P/runs.txt; }
one() {
  log $1 start
  nice -n 10 $PY ampl.py run $S1 $MOB 499 $2 $1.npz --hmob=inf > $1.log 2>&1
  log $1 "rc $? end"
}
py() {
  nm=$1; shift
  log $nm start
  nice -n 10 $PY "$@" > $nm.log 2>&1
  log $nm "rc $? end"
}
until grep -q "check_w rc" $P/runs_w.txt 2>/dev/null; do sleep 20; done
grep -q "check_w rc 0" $P/runs_w.txt || { log jobW "stopped: check_w did not pass"; exit; }
until grep -q "cmpc_D1000_a63_b106_b326_scale_km1 rc" $P/runs.txt; do sleep 20; done
one ampl_D1000_w_b106 106
one ampl_D1000_w_b326 326
py cmp_D1000_w_b106_b326_K499 ampl.py cmp ampl_D1000_w_b106.npz ampl_D1000_w_b326.npz 106 --K=499 --json=cmp_D1000_w_b106_b326_K499.json
py cmpc_D1000_w_b106_b326_scale ampl.py cmp ampl_D1000_w_b106.npz ampl_D1000_w_b326.npz 106 --K=499 --mutate=scale --bar=2.3e-25
py cmpc_D1000_w_b106_b326_scale_km1 ampl.py cmp ampl_D1000_w_b106.npz ampl_D1000_w_b326.npz 106 --K=499 --mutate=scale_km1 --bar=2.3e-25
exit
}
