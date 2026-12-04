#!/bin/bash
cd ~/Source/choptuik-1164/solver/proof || exit 9
export OPENBLAS_NUM_THREADS=1
nice -n 10 ~/Source/choptuik-large-d/.venv/bin/python b8m_lc.py 4 73.89 --rA=2e-6 --rW=2e-6 --lip --log=b8m_lc_K4.log > b8m_lc_K4.out 2>&1
rc=$?
echo "exit $rc" >> b8m_lc_K4.out
echo "regen_lc done rc=$rc"
