#!/bin/bash
# start box of the p-hat pilot only: the run is stopped after its third line
cd /tmp/claude-1000/-home-nathan-Source-choptuik-large-d/bbf090d7-af56-436d-8e4b-04ac64149ad0/scratchpad/f4/xi03_work/solver/proof
for cfg in "numpy Haswell" "numpy Nehalem" "flint Haswell" "flint Nehalem"; do
  set -- $cfg
  ( export OPENBLAS_NUM_THREADS=1 OPENBLAS_CORETYPE=$2 DETLA_LA=$1
    timeout 240 nice -n 10 /home/nathan/Source/choptuik-large-d/.venv/bin/python lemma6_jump_M.py --M=3 --pilot=1e-10 --xi1=0.3 --rho=0.2 --x=2.7264758856308800372834,1.0156030948577332959818,0.1444194784700768938200,0.0110874258881167086245 > /tmp/claude-1000/-home-nathan-Source-choptuik-large-d/bbf090d7-af56-436d-8e4b-04ac64149ad0/scratchpad/f4/startrad/$1_$2.log 2>&1 ) &
done
wait
