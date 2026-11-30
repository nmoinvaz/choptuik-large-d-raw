#!/bin/bash
# #1129 slot 2 after k0_data: D 4000 a = 4 series (step 1's second D), its evaluations and plant, then the D 2000
# a = 4 213-bit series (jobA4b's run). Plan: ../README.md, "Step 1's second D: D 4000".
{
cd "$(dirname "$0")"
PY=/Users/nathan/venv-314/bin/python
S=/private/tmp/claude-501/-Users-nathan-Source-choptuik-large-d/93c46acf-12fa-4cec-bdfa-fe7074d92047/scratchpad
MOB=$S/mob1129
ST=$S/states
S2=$ST/I1098-mac-a_ladder_records_D2000_release_ls_h25_D2000.0000.npz
S4=$ST/I1098-mac-a_ladder_records_D4000_release_ls_h23_D4000.0000.npz
R() { tag=$1; shift; echo "== $tag start $(date -u '+%Y-%m-%d %H:%M:%S')" >> runs_i.txt; nice -n 10 $PY ampl.py run "${@:1:4}" $tag.npz "${@:5}" > $tag.log 2>&1; echo "== $tag rc $? end $(date -u '+%Y-%m-%d %H:%M:%S')" >> runs_i.txt; }
n=0; until grep -q "k0_data_D1000 rc" runs_i.txt || [ $n -ge 2880 ]; do sleep 15; n=$((n+1)); done
R ampl_D4000_a4_b326_K2800 $S4 $MOB 2800 326 --hmob=4
./evalA.sh D4000_a4 ampl_D4000_a4_b326_K2800.npz 1999
t=band1_D4000_a4_zJ0.667_plant2300; echo "== $t start $(date -u '+%Y-%m-%d %H:%M:%S')" >> runs_i.txt
nice -n 15 $PY band1_join.py ampl_D4000_a4_b326_K2800.npz --N=1999 --zJ=0.6666666666666667 --plant=2300 --json=$t.json > $t.log 2>&1
echo "== $t rc $? end $(date -u '+%Y-%m-%d %H:%M:%S')" >> runs_i.txt
R ampl_D2000_a4_b213_K1350 $S2 $MOB 1350 213 --hmob=4
echo "== jobF done $(date -u '+%Y-%m-%d %H:%M:%S')" >> runs_i.txt
exit
}
