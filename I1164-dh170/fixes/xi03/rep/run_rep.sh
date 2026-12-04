#!/bin/bash
# repeats of the xi 0.3 pilots under another BLAS kernel and one BLAS thread; same commands as out/
cd /tmp/claude-1000/-home-nathan-Source-choptuik-large-d/bbf090d7-af56-436d-8e4b-04ac64149ad0/scratchpad/f4/xi03_work/solver/proof
export OPENBLAS_CORETYPE=Nehalem OPENBLAS_NUM_THREADS=1
nice -n 10 /home/nathan/Source/choptuik-large-d/.venv/bin/python lemma6_jump_M.py --M=3 --pilot=1e-10 --xi1=0.3 --rho=0.2 --x=2.7264758856308800372834,1.0156030948577332959818,0.1444194784700768938200,0.0110874258881167086245 --save-B=/tmp/claude-1000/-home-nathan-Source-choptuik-large-d/bbf090d7-af56-436d-8e4b-04ac64149ad0/scratchpad/f4/xi03_work/rep/B_phat.json --json=/tmp/claude-1000/-home-nathan-Source-choptuik-large-d/bbf090d7-af56-436d-8e4b-04ac64149ad0/scratchpad/f4/xi03_work/rep/lemma6a_pilot_M3_xi0.3_phat.json > /tmp/claude-1000/-home-nathan-Source-choptuik-large-d/bbf090d7-af56-436d-8e4b-04ac64149ad0/scratchpad/f4/xi03_work/rep/lemma6a_pilot_M3_xi0.3_phat.log 2>&1 &
nice -n 10 /home/nathan/Source/choptuik-large-d/.venv/bin/python lemma6_jump_M.py --M=3 --pilot=1e-10 --xi1=0.3 --rho=0.2 --verbose > /tmp/claude-1000/-home-nathan-Source-choptuik-large-d/bbf090d7-af56-436d-8e4b-04ac64149ad0/scratchpad/f4/xi03_work/rep/lemma6a_pilot_M3_xi0.3.log 2>&1 &
wait
