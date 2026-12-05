#!/bin/bash
# planted_k22.py plants-check on the stored records: plain (exit 0) and --mutate=repro (exit 1)
W=$HOME/Source/choptuik-1191/solver/inner_amp
O=$HOME/Source/i1191-dh370-work/k22
PY=$HOME/Source/venv-1169/bin/python
for m in plain repro; do
  d=$O/$m; mkdir -p $d/data
  for f in planted_checks_k22.json planted_results_k22.jsonl; do cp -p $W/$f $d/data/; done
  arg=; [ $m = repro ] && arg=--mutate=repro
  (cd $W && nice -n 10 $PY planted_k22.py plants-check --data $d/data $arg > $d/pc.out 2>&1; echo "exit $?" >> $d/pc.out)
  cmp $d/data/planted_checks_k22.json $W/planted_checks_k22.json && echo "$m: checks file unchanged" >> $d/pc.out
done
