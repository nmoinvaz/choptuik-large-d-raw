{
P=/private/tmp/claude-501/-Users-nathan-Source-choptuik-large-d/93c46acf-12fa-4cec-bdfa-fe7074d92047/scratchpad/raw1129/I1129-mac/planted
PY=/Users/nathan/venv-314/bin/python
S1=$P/D1000_kc240_xl_fm0.npz
MOB=/private/tmp/claude-501/-Users-nathan-Source-choptuik-large-d/93c46acf-12fa-4cec-bdfa-fe7074d92047/scratchpad/mob1129
export PYTHONPATH=/private/tmp/claude-501/-Users-nathan-Source-choptuik-large-d/93c46acf-12fa-4cec-bdfa-fe7074d92047/scratchpad/site1129b
cd $P
until grep -q "cmp_D1000_b213_b641_mutate rc" runs.txt; do sleep 20; done
one() {
  n=$1; shift
  echo "== $n start $(date -u '+%Y-%m-%d %H:%M:%S')" >> $P/runs.txt
  nice -n 10 $PY "$@" > $n.log 2>&1
  echo "== $n rc $? end $(date -u '+%Y-%m-%d %H:%M:%S')" >> $P/runs.txt
}
one r0_D1000_mutate_u r0_forcing.py ampl_D1000_b641.npz $S1 $MOB cmp_D1000_b213_b641.json --mutate=u
one r0_D1000 r0_forcing.py ampl_D1000_b641.npz $S1 $MOB cmp_D1000_b213_b641.json --out=r0_D1000.json
exit
}
