#!/bin/bash
# Is HP_COLS_FORM read? A step of the L build with HP_COLS_FORM=$1 runs for 150 s, then 5 s of stack samples show whether
# the lean Taylor-sum functions (taylor_coeffs_lean, taylor_coeffs_tilted_lean) or the stored/field-wide ones run. Not a bench run.
F=$HOME/Source/choptuik-large-d-raw/I1297-macm3/bench
Z=$HOME/Source/scratch-1295/inputs/nh30975h22w_D3.009750_M320.npz
form=$1
tag=${form:-default}
cd $HOME/Source/ab-lean/hp || exit 9
unset HP_COLS_FORM
[ -n "$form" ] && export HP_COLS_FORM=$form
echo "$(date -u '+%Y-%m-%d %H:%M:%S') precheck $tag start" >> $F/precheck.log
caffeinate -is nice -n 10 perl -e 'alarm 400; exec @ARGV' $HOME/Source/venv-ab-lean/bin/python i1295/bench_step.py step $F/precheck_$tag $Z --threads 6 --match out --plan stored > $F/precheck_$tag.log 2>&1 &
sleep 150
pid=$(pgrep -f "bench_ste[p].py step $F/precheck_$tag " | while read q; do ps -o comm= -p $q | grep -q "Python$" && echo $q; done | tail -n 1)
echo "$(date -u '+%Y-%m-%d %H:%M:%S') sampling pid $pid" >> $F/precheck.log
/usr/bin/sample $pid 5 -file $F/sample_precheck_$tag.txt > /dev/null 2>&1
pkill -f "bench_ste[p].py step $F/precheck_$tag "
sleep 3
echo "$(date -u '+%Y-%m-%d %H:%M:%S') precheck $tag killed" >> $F/precheck.log
for pat in taylor_coeffs_tilted_lean taylor_coeffs_lean taylor_coeffs_tilted_cols taylor_coeffs_cols taylor_coeffs_tilted taylor_coeffs_fields; do
  echo "$tag $pat: $(grep -c "[0-9]${pat}[A-Z]" $F/sample_precheck_$tag.txt) lines" >> $F/precheck.log
done
