#!/bin/zsh
cd ~/w366r/solver/proof
P=~/venv/bin/python
out=~/out366r/chk/final
mkdir -p $out
run() { name=$1; shift; nice -n 10 $P b5_flow_check.py "$@" --out=$out/$name.json > $out/$name.log 2>&1; echo "$name exit $?" >> $out/exits.txt; }
rm -f $out/exits.txt
run u0085 &
run u0085_fastsign --mutate=fastsign --nohalf &
run u0085_noforce --mutate=noforce --nohalf &
run u0085_hole --mutate=hole --nohalf &
wait
run u0085_dropP --mutate=dropP --nohalf &
run u0081 --ustar=0.0081 --flow=b5_flow_u0.0081.json --jump=b5_jump_flow.json --b5=b5_bounds_k0.3_Z0.0085.json &
wait
