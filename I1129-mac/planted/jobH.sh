#!/bin/bash
{
cd "$(dirname "$0")"
PY=/Users/nathan/venv-314/bin/python
export PYTHONPATH=/private/tmp/claude-501/-Users-nathan-Source-choptuik-large-d/93c46acf-12fa-4cec-bdfa-fe7074d92047/scratchpad/site1129b
ST=/private/tmp/claude-501/-Users-nathan-Source-choptuik-large-d/93c46acf-12fa-4cec-bdfa-fe7074d92047/scratchpad/states
R() { tag=$1; shift; echo "== $tag start $(date -u '+%Y-%m-%d %H:%M:%S')" >> runs_i.txt; nice -n 10 $PY ks_band.py "$@" --json=$tag.json > $tag.log 2>&1; echo "== $tag rc $? end $(date -u '+%Y-%m-%d %H:%M:%S')" >> runs_i.txt; }
n=0; until grep -q "jobS A done" runs_i.txt || [ $n -ge 1440 ]; do sleep 10; n=$((n+1)); done
R ksband_D1000_fm0_qd D1000_kc240_xl_fm0.npz 4 2 --mob=8 --ks=499,1517
R ksband_D2000_qd $ST/I1098-mac-a_ladder_records_D2000_release_ls_h25_D2000.0000.npz 4 2
R ksband_D20000_h13_qd $ST/I1098-mm5_ladder_D20000_tail_h13_M48.npz 4 2
R ksband_D20000_h13_dd $ST/I1098-mm5_ladder_D20000_tail_h13_M48.npz 2 2
echo "== jobH done $(date -u '+%Y-%m-%d %H:%M:%S')" >> runs_i.txt
exit
}
