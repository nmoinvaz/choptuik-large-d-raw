#!/bin/bash
# long-pair row's engagement probe: the new kernel again at ks 20600, with eu-stack of every thread each 15 s
# (the logic of t56's stack_sampler.sh), to see whether any frame of multidouble::series::ntt runs. The row's
# 0 differing entries cannot fail if the NTT never runs on it.
set -u
R=$HOME/Source/i1119
OUT=$R/raw/long/probe
mkdir -p $OUT
cd $R/hp_pr/hp || exit 1
env HP_HORIZON_RELAXED=1 PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=$R/site_pr \
  nice -n 10 $HOME/Source/i1122/venv/bin/python $R/long/ks_resid.py \
  $R/state/release_ls_h23_D20000.0000.npz 20600 --threads=4 --parts=8 --out=$OUT/new \
  > $OUT/new.ks20600.log 2>&1 &
pid=$!
echo "probe start $(date -u +%T) pid $pid" >> $OUT/status
i=0
while kill -0 $pid 2>/dev/null; do
  { echo "## $i $(date -u +%T)"; eu-stack -p $pid 2>/dev/null | c++filt; } >> $OUT/new.stacks
  i=$((i + 1))
  sleep 15
done
echo "probe done $(date -u +%T) samples $i" >> $OUT/status
