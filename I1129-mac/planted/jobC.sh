{
P=/private/tmp/claude-501/-Users-nathan-Source-choptuik-large-d/93c46acf-12fa-4cec-bdfa-fe7074d92047/scratchpad/raw1129/I1129-mac/planted
PY=/Users/nathan/venv-314/bin/python
cd $P
one() { name=$1; shift; echo "== $name start $(date -u '+%Y-%m-%d %H:%M:%S')" >> runs.txt; nice -n 10 $PY "$@" > $name.log 2>&1; echo "== $name rc $? end $(date -u '+%Y-%m-%d %H:%M:%S')" >> runs.txt; }
( one cmpc_D1000_b213_b641_scale ampl.py cmp ampl_D1000_b213.npz ampl_D1000_b641.npz 213 --mutate=scale
  one cmpc_D1000_b213_b641_scale_km1 ampl.py cmp ampl_D1000_b213.npz ampl_D1000_b641.npz 213 --mutate=scale_km1 ) &
( one cmpc_D2000_b213_b326_scale ampl.py cmp ampl_D2000_b213.npz ampl_D2000_b326.npz 213 --mutate=scale
  one cmpc_D2000_b213_b326_scale_km1 ampl.py cmp ampl_D2000_b213.npz ampl_D2000_b326.npz 213 --mutate=scale_km1 ) &
wait
exit
}
