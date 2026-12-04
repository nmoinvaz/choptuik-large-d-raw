#!/bin/bash
# chain.sh K: the stages of planted_kK.py in the order of its docstring, one after another (they read each other's records), each under the audit
F=/c/Users/nathan/AppData/Local/Temp/claude/523dfab21076911b/1a0c5d8e-d913-46b1-bc96-29cee8f668ec/scratchpad/step3f
for st in converge plants real ring calib recomplete project combine table; do
  bash $F/run_one.sh $F /d/choptuik-i1175-run6 /d/choptuik-i1175/solver/proof/float64_audit.py planted_k$1_$st
done
