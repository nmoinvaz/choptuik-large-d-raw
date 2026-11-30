{
P=/private/tmp/claude-501/-Users-nathan-Source-choptuik-large-d/93c46acf-12fa-4cec-bdfa-fe7074d92047/scratchpad/raw1129/I1129-mac/planted
PY=/Users/nathan/venv-314/bin/python
S1=$P/D1000_kc240_xl_fm0.npz
S2=/private/tmp/claude-501/-Users-nathan-Source-choptuik-large-d/93c46acf-12fa-4cec-bdfa-fe7074d92047/scratchpad/states/I1098-mac-a_ladder_records_D2000_release_ls_h25_D2000.0000.npz
MOB=/private/tmp/claude-501/-Users-nathan-Source-choptuik-large-d/93c46acf-12fa-4cec-bdfa-fe7074d92047/scratchpad/mob1129
export PYTHONPATH=/private/tmp/claude-501/-Users-nathan-Source-choptuik-large-d/93c46acf-12fa-4cec-bdfa-fe7074d92047/scratchpad/site1129b
cd $P
one() {
  echo "== $1 start $(date -u '+%Y-%m-%d %H:%M:%S')" >> $P/runs.txt
  nice -n 10 $PY ampl.py run $2 $MOB $3 $4 $1.npz --hmob=1 > $1.log 2>&1
  echo "== $1 rc $? end $(date -u '+%Y-%m-%d %H:%M:%S')" >> $P/runs.txt
}
( one ampl_D1000_b213 $S1 699 213; one ampl_D2000_b213 $S2 999 213 ) &
( one ampl_D1000_b641 $S1 699 641; one ampl_D2000_b326 $S2 999 326 ) &
wait
exit
}
