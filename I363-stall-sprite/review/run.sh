#!/bin/bash
# rv363/run.sh: every check and control of complex_amp_jac.py, each in its own process; rc.txt has one line per run
cd ~/rv363e/solver/inner_stokes; O=~/rv363out; R=$HOME/rv363raw/I363-r12-sprite; export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PY=$HOME/venv/bin/python O R
one() { n=$1; shift; s=$(date +%s); timeout 2400 nice -n 5 $PY "$@" > $O/$n.log 2>&1; echo "$n rc $? $(( $(date +%s) - s )) s" >> $O/rc.txt; }
export -f one
printf '%s\n' "mp complex_amp_mp.py compare $R 0 --dps=30 --order=30" "loop0 complex_amp_jac.py loop 0 $O/loop_path0.jsonl --raw=$R --arcfrac=0.8 --rad=0.35 --N=16" \
 "loop1 complex_amp_jac.py loop 1 $O/loop_path1.jsonl --raw=$R" "contour complex_amp_jac.py contour --raw=$R" "fraction complex_amp_jac.py fraction --raw=$R" \
 "noise complex_amp_jac.py noise --raw=$R" "rho complex_amp_jac.py rho --raw=$R" "check complex_amp_jac.py check --raw=$R" \
 "mut_dC complex_amp_jac.py check --mutate=dC --raw=$R" "mut_dgrav complex_amp_jac.py check --mutate=dgrav --raw=$R" "mut_demix complex_amp_jac.py check --mutate=demix --raw=$R" \
 "mut_norm complex_amp_jac.py check --mutate=norm --raw=$R" "mut_series complex_amp_jac.py check --mutate=series --raw=$R" \
 "loopreg complex_amp_jac.py loop reg $O/loop_regular.jsonl --raw=$R --rad=0.3 --N=16" "ploop01 complex_amp_jac.py ploop 0.1" "ploop06 complex_amp_jac.py ploop 0.6" "ploop_mut complex_amp_jac.py ploop 0.1 --mutate_inside" \
 | xargs -P 8 -I{} bash -c 'one {}'
echo "all done $(date -u +%H:%M)" >> $O/rc.txt
