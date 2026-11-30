{
P=/private/tmp/claude-501/-Users-nathan-Source-choptuik-large-d/93c46acf-12fa-4cec-bdfa-fe7074d92047/scratchpad/raw1129/I1129-mac/planted
PY=/Users/nathan/venv-314/bin/python
cd $P
until grep -q "ampl_D2000_b326 rc" runs.txt; do sleep 30; done
one() {
  n=$1; shift
  echo "== $n start $(date -u '+%Y-%m-%d %H:%M:%S')" >> $P/runs.txt
  nice -n 10 $PY "$@" > $n.log 2>&1
  echo "== $n rc $? end $(date -u '+%Y-%m-%d %H:%M:%S')" >> $P/runs.txt
}
one cmp_D2000_b213_b326 ampl.py cmp ampl_D2000_b213.npz ampl_D2000_b326.npz 213 --json=cmp_D2000_b213_b326.json
one cmp_D2000_b213_b326_mutate ampl.py cmp ampl_D2000_b213.npz ampl_D2000_b326.npz 213 --mutate=scale
exit
}
