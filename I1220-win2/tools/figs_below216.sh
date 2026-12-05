#!/bin/bash
# #1220 table branch: the figures that read the Delta tables, from one tree, into one folder, for an old/new byte comparison.
# usage: figs_below216.sh TREE OUTDIR   (TREE: a checkout or an archive of the repository; RAW: the pinned raw tree below)
{
T=$1; O=$2
RAW=C:/Users/nathan/Source/raw-pinned-i1177
PY=C:/Users/nathan/Source/venv-i1167fa/Scripts/python.exe
export PYTHONUTF8=1 PYTHONDONTWRITEBYTECODE=1
mkdir -p $O
cd $T/hp || exit 1
for s in plot_big_picture plot_conditioning plot_echo_harmonics plot_fit_steps; do
  nice -n 10 $PY $s.py $RAW -o $O > $O/$s.log 2>&1; echo "$s rc $?"
done
nice -n 10 $PY plot_error_methods.py -o $O > $O/plot_error_methods.log 2>&1; echo "plot_error_methods rc $?"
nice -n 10 $PY plot_wave_family.py $RAW -o $O > $O/plot_wave_family.log 2>&1; echo "plot_wave_family rc $?"
nice -n 10 $PY plot_solver_limits.py $RAW -o $O/solver_limits.svg > $O/plot_solver_limits.log 2>&1; echo "plot_solver_limits rc $?"
}
