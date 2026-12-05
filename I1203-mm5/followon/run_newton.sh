#!/bin/bash
# The Newton test at D 3.05, M' 128 (criteria_followon.md): Newton on the matched plan, then D_m at the stored root's last bracket point
# lam_b on the new state (DT threads, default 4) and on the stored state (DT threads, the determinism control). The caller caps it: timeout 1800.
# Argument: OUT_DIR (a task folder of the raw-data repository). Env THREADS (default 6) is the Newton's.
O=$1
THREADS=${THREADS:-6}
DT=${DT:-4}
P=~/venv-i1157/bin/python
STATE=~/Source/choptuik-large-d-raw/I1203-mm5/pilot/states/tmap_tmap_lowDhm_x0.000157-0.975_D3.0500_M384_L0.4_M160_s1.9635_L0.4_M128_s1.9635.npz
LB=6.125170139637507
NEW=$O/states/$(basename $STATE .npz)_matchednewton.npz
cd ~/Source/choptuik-i1203/hp
echo "start $(date -u '+%Y-%m-%d %H:%M:%S') UTC"
mkdir -p $O
trap 'echo "TERM: cap reached $(date -u +%H:%M:%S)"; kill $(jobs -p) 2>/dev/null; exit 124' TERM
nice -n 10 $P -u mode_matched.py det $O/det_old.jsonl $STATE $LB --match=valley --threads=$DT --hmax=0.05 > $O/det_old.log 2>&1 &
p2=$!
nice -n 10 $P -u ~/Source/choptuik-large-d-raw/I1203-mm5/followon/newton_matched.py $STATE $O --threads=$THREADS --hmax=0.05 &
pn=$!
wait $pn; rc=$?
echo "newton rc $rc $(date -u '+%Y-%m-%d %H:%M:%S') UTC"
[ -f $NEW ] || { echo "job rc 9: no new state"; exit 9; }
nice -n 10 $P -u mode_matched.py det $O/det_new.jsonl $NEW $LB --match=valley --threads=$DT --hmax=0.05 > $O/det_new.log 2>&1 &
p1=$!
wait $p1; r1=$?
wait $p2; r2=$?
echo "job rc $rc det_new $r1 det_old $r2 $(date -u '+%Y-%m-%d %H:%M:%S') UTC"
