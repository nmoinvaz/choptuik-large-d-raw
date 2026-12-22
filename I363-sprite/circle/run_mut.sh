#!/bin/bash
cd ~/w363c/solver/inner_stokes
for m in conj abs norm hshift; do
  nice -n 10 ~/venv/bin/python -u complex_amp.py --M=3 --mutate=$m check > ~/out363c/check_M3_mut_$m.log 2>&1
  echo "exit $?" >> ~/out363c/check_M3_mut_$m.log
done
