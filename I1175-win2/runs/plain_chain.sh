#!/bin/bash
# plain_chain.sh K: the same stages without the audit, in another fresh tree, exit code and stdout kept to compare
F=/c/Users/nathan/AppData/Local/Temp/claude/523dfab21076911b/1a0c5d8e-d913-46b1-bc96-29cee8f668ec/scratchpad/step3f
PY=/c/Users/nathan/Source/venv-i1169/Scripts/python.exe
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 PYTHONUTF8=1
cd /d/choptuik-i1175-run7/solver/inner_amp || exit 9
for st in converge plants real ring calib recomplete project combine table; do
  mkdir -p $F/plain_scratch_k$1_$st
  timeout 1800 $PY -X utf8 /d/choptuik-i1175-run7/solver/inner_amp/planted_k$1.py $st --scratch $(cygpath -m $F)/plain_scratch_k$1_$st > $F/planted_k$1_$st.plain.out 2> $F/planted_k$1_$st.plain.err
  rc=$?
  if cmp -s $F/planted_k$1_$st.plain.out $F/planted_k$1_$st.out; then same=identical; else same="DIFFERENT ($(diff $F/planted_k$1_$st.plain.out $F/planted_k$1_$st.out | grep -c '^[<>]') lines)"; fi
  echo "planted_k$1_$st plain exit $rc, audited exit $(cat $F/planted_k$1_$st.exit), stdout $same" >> $F/plain_compare.txt
done
