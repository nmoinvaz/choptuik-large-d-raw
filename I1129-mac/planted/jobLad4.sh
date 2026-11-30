#!/bin/bash
{
cd "$(dirname "$0")"
P=$(pwd)
PY=/Users/nathan/venv-314/bin/python
S=/private/tmp/claude-501/-Users-nathan-Source-choptuik-large-d/93c46acf-12fa-4cec-bdfa-fe7074d92047/scratchpad
HP=/Users/nathan/Source/choptuik-1129/hp
MOB=$S/mob1129
ST=$S/states
S2=$ST/I1098-mac-a_ladder_records_D2000_release_ls_h25_D2000.0000.npz
R() { tag=$1; shift; echo "== $tag start $(date -u '+%Y-%m-%d %H:%M:%S')" >> runs_i.txt; nice -n 10 $PY ampl.py run "${@:1:4}" $tag.npz "${@:5}" > $tag.log 2>&1; echo "== $tag rc $? end $(date -u '+%Y-%m-%d %H:%M:%S')" >> runs_i.txt; }
F() { tag=$1; shift; echo "== $tag start $(date -u '+%Y-%m-%d %H:%M:%S')" >> runs_step2.txt; (cd $HP && PYTHONPATH=$S/site1129b nice -n 10 $PY factored_solve.py "$@" --node 0 --ks 160 --a 1 --budget 1e-25 --threads 2 --out $P/step2 --tag $tag) > step2/$tag.log 2>&1; echo "== $tag rc $? end $(date -u '+%Y-%m-%d %H:%M:%S')" >> runs_step2.txt; }
n=0; while kill -0 60232 2>/dev/null && [ $n -lt 1440 ]; do sleep 15; n=$((n+1)); done
if [ -f ./--hmob=8.npz ] && grep -q "series" ampl_D1000_ladder_a8_b326_K700.log; then
  mv -- ./--hmob=8.npz ampl_D1000_ladder_a8_b326_K700.npz
  echo "== ampl_D1000_ladder_a8_b326_K700 ended $(date -u '+%Y-%m-%d %H:%M:%S') (pid 60232, after jobLad stopped; its rc is not known here: the log has its series line and '--hmob=8.npz' was renamed to ampl_D1000_ladder_a8_b326_K700.npz)" >> runs_i.txt
else
  echo "== ampl_D1000_ladder_a8_b326_K700 ended $(date -u '+%Y-%m-%d %H:%M:%S') without its output (pid 60232)" >> runs_i.txt
fi
R ampl_D1000_ladder_a4_b326_K700 $ST/D1000.npz $MOB 700 326 --hmob=4
n=0; while [ ! -f step1_D1000_posted ] && [ $n -lt 1440 ]; do sleep 15; n=$((n+1)); done
if [ -f step1_D1000_posted ]; then
  F D1000_zJ0.667_kc240 $P/start/D1000_zJ0.667.npz --kc 240
  F D1000_zJ0.5_kc240_ctl $P/start/D1000_zJ0.5.npz --kc 240
  F D1000_zJ0.667_kc280 $P/start/D1000_zJ0.667.npz --kc 280
  F D1000_zJ0.667_kc240_flux $P/start/D1000_zJ0.667.npz --kc 240 --mutate=flux
  echo "== step2 D1000 done $(date -u '+%Y-%m-%d %H:%M:%S') (jobLad4)" >> runs_step2.txt
else
  echo "== step2 D1000 not started: no step-1 post flag after 6 h $(date -u '+%Y-%m-%d %H:%M:%S') (jobLad4)" >> runs_step2.txt
fi
R ampl_D2000_a4_b326_K1350 $S2 $MOB 1350 326 --hmob=4
echo "== jobC done $(date -u '+%Y-%m-%d %H:%M:%S') (jobLad4)" >> runs_i.txt
exit
}
