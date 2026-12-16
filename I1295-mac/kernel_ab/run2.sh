#!/bin/bash
# the 12-10 kernel (venv-1239s: multidouble 7.3.0, multishoot 7.2.0, multisolver 0.6.0) and main's (venv-fft, FFT off), alternated, step_timing_check at M 80, 4 threads
cd ~/Source/choptuik-large-d/hp || exit 9
unset HP_FFT_DMAT
for k in old fft old; do
  case $k in old) P=~/Source/venv-1239s/bin/python;; fft) P=~/Source/venv-fft/bin/python;; esac
  echo "=== $k $(date -u '+%H:%M:%S') load $(sysctl -n vm.loadavg)"
  nice -n 10 $P step_timing_check.py --reps=3 --threads=4 2>&1 | tail -25
  echo "rc $?"
done
echo "=== end $(date -u '+%H:%M:%S')"
