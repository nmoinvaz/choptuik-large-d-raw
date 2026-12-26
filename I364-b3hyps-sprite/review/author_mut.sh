#!/usr/bin/env bash
cd ~/whypsrev/solver/proof
rm -f ~/outhypsrev/author_mut.txt
for a in "sym --mutate=noreflect" "sym --mutate=sign" "sym --mutate=entry" "sigma --mutate=entry" "sigma --mutate=tail" "ell --mutate=rho" "delta --mutate=dphi" "delta --mutate=kphi" "s1 --mutate=stiff" "s1 --mutate=ball"; do
  ( ulimit -v 3500000; nice -n 10 ~/venv/bin/python b3_hyps_check.py $a > /dev/null 2>&1; echo "$a exit $?" >> ~/outhypsrev/author_mut.txt )
done
