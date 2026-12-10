#!/bin/bash
# the control (must pass), then the 29 states, one process each under a 900 s limit (the order's stop rule), appending to one jsonl
R=~/Source/choptuik-large-d-raw-i1153/I1231-macm3c
source ~/Source/venv-macm3-i1153b/bin/activate
FT=~/Source/choptuik-i1231m3c/hp/i1231/fail_tails.py
cd ~/Source/raw-i1231c-in
CT=I1231-dh170b/states/lift1231_D5.0000_M96.npz
echo "== control, as it is (must read none)"
nice -n 10 caffeinate -is python -I $FT $CT --threads=6 --out=$R/control.jsonl
echo "== control, --ks=60 (must read horizon)"
nice -n 10 caffeinate -is python -I $FT $CT --ks=60 --threads=6 --out=$R/control_ks60.jsonl
if ! grep -q '"reading": "none"' $R/control.jsonl || ! grep -q '"reading": "horizon"' $R/control_ks60.jsonl; then
  echo "CONTROL FAILED: stop"; echo stopped > $R/run.state; exit 2
fi
echo "== states"
tail -n +2 $R/states_list.txt | while read p; do
  s=$(date +%s)
  perl -e "alarm 900; exec @ARGV" nice -n 10 caffeinate -is python -I $FT $p --threads=6 --out=$R/fail_tails.jsonl
  rc=$?
  [ $rc -eq 142 ] && echo "SKIPPED (over 15 min): $p"
  echo "   [$p exit $rc, $(( $(date +%s) - s )) s]"
done
echo done > $R/run.state
