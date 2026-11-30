{
P=/private/tmp/claude-501/-Users-nathan-Source-choptuik-large-d/93c46acf-12fa-4cec-bdfa-fe7074d92047/scratchpad/raw1129/I1129-mac/planted
PY=/Users/nathan/venv-314/bin/python
S1=$P/D1000_kc240_xl_fm0.npz
MOB=/private/tmp/claude-501/-Users-nathan-Source-choptuik-large-d/93c46acf-12fa-4cec-bdfa-fe7074d92047/scratchpad/mob1129
export PYTHONPATH=/private/tmp/claude-501/-Users-nathan-Source-choptuik-large-d/93c46acf-12fa-4cec-bdfa-fe7074d92047/scratchpad/site1129b
cd $P
one() {
  echo "== $1 start $(date -u '+%Y-%m-%d %H:%M:%S')" >> $P/runs.txt
  nice -n 10 $PY ampl.py run $2 $MOB $3 $4 $1.npz --hmob=8 > $1.log 2>&1
  echo "== $1 rc $? end $(date -u '+%Y-%m-%d %H:%M:%S')" >> $P/runs.txt
}
( one ampl_D1000_a8_b106 $S1 519 106 ) &
( one ampl_D1000_a8_b326 $S1 519 326 ) &
wait
exit
}
