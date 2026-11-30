#!/bin/bash
{
cd "$(dirname "$0")"
PY=/Users/nathan/venv-314/bin/python
MOB=/private/tmp/claude-501/-Users-nathan-Source-choptuik-large-d/93c46acf-12fa-4cec-bdfa-fe7074d92047/scratchpad/mob1129
ST=/private/tmp/claude-501/-Users-nathan-Source-choptuik-large-d/93c46acf-12fa-4cec-bdfa-fe7074d92047/scratchpad/states
S2=$ST/I1098-mac-a_ladder_records_D2000_release_ls_h25_D2000.0000.npz
R() { tag=$1; shift; echo "== $tag start $(date -u '+%Y-%m-%d %H:%M:%S')" >> runs_i.txt; nice -n 10 $PY ampl.py run "${@:1:4}" $tag.npz "${@:5}" > $tag.log 2>&1; echo "== $tag rc $? end $(date -u '+%Y-%m-%d %H:%M:%S')" >> runs_i.txt; }
B() { tag=$1; shift; echo "== $tag start $(date -u '+%Y-%m-%d %H:%M:%S')" >> runs_i.txt; nice -n 10 $PY band1_join.py "$@" --json=$tag.json > $tag.log 2>&1; echo "== $tag rc $? end $(date -u '+%Y-%m-%d %H:%M:%S')" >> runs_i.txt; }
B band1_D1000_ladder_zJ0.667 ampl_D1000_ladder_b641.npz --N=499
B band1_D1000_ladder_zJ0.667_plant600 ampl_D1000_ladder_b641.npz --N=499 --plant=600
B band1_D1000_ladder_zJ0.5_ctl ampl_D1000_ladder_b641.npz --N=499 --zJ=0.5
n=0; while kill -0 60232 2>/dev/null && [ $n -lt 1440 ]; do sleep 15; n=$((n+1)); done
if [ -f ./--hmob=8.npz ] && grep -q "series" ampl_D1000_ladder_a8_b326_K700.log; then
  mv -- ./--hmob=8.npz ampl_D1000_ladder_a8_b326_K700.npz
  echo "== ampl_D1000_ladder_a8_b326_K700 ended $(date -u '+%Y-%m-%d %H:%M:%S') (pid 60232, after jobLad stopped; its rc is not known here: the log has its series line and '--hmob=8.npz' was renamed to ampl_D1000_ladder_a8_b326_K700.npz)" >> runs_i.txt
else
  echo "== ampl_D1000_ladder_a8_b326_K700 ended $(date -u '+%Y-%m-%d %H:%M:%S') without its output (pid 60232)" >> runs_i.txt
fi
R ampl_D2000_a8_b213_K1300 $S2 $MOB 1300 213 --hmob=8
echo "== jobC done $(date -u '+%Y-%m-%d %H:%M:%S') (jobLad2)" >> runs_i.txt
exit
}
