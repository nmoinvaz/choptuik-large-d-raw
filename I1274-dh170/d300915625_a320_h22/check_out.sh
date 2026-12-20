#!/bin/bash
# t5's m495: the stored check with --match out (the solver's own evaluation), 2 threads, nice 19, beside the main run
F=$HOME/Source/choptuik-large-d-raw/I1274-dh170/d300915625_a320_h22
Z=$HOME/Source/i1274-scratch/in_W56_a320.npz
cd $HOME/Source/choptuik-m937/hp
echo "out start $(date -u '+%Y-%m-%d %H:%M')" >> $F/checks_out.log
nice -n 19 $HOME/Source/venv-m937/bin/python i1274/rii.py $F/chk_out "$Z" --tilt --check_only --sigma 0 --plan stored --match out --threads 2 > $F/chk_out.log 2>&1
rc=$?
grep -E "\|F\||Error|Traceback|stores no plan" $F/chk_out.log | tail -n 2 >> $F/checks_out.log
echo "out exit $rc $(date -u '+%Y-%m-%d %H:%M')" >> $F/checks_out.log
