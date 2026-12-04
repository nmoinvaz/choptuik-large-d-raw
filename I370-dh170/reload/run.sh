#!/bin/bash
# usage: run.sh B_M3 : the --load-B paths and --centre-selftest on origin/main (base) and on the port, each with its log, JSON
# and exit code; then reload_cmp.sh compares the two.
B3=$1
PY=$HOME/Source/choptuik-large-d/.venv/bin/python
O=$HOME/Source/raw-i1162/I370-dh170/reload
for T in base port; do
  W=$HOME/Source/choptuik-370; [ $T = base ] && W=$HOME/Source/choptuik-370base
  mkdir -p $O/$T; cd $W/solver/proof || exit 1
  : > $O/$T/exits.txt
  run() {   # run NAME [ENV=..] ARGS...
    local n=$1; shift
    env OPENBLAS_NUM_THREADS=1 "$@" > $O/$T/$n.log 2>&1; echo "$n $?" >> $O/$T/exits.txt
  }
  B=lemmas_M_runs/lemma6a_pilot_M3_B.json
  run load_B_M3           nice -n 10 $PY lemma6_jump_M.py --M=3 --box=data/A_M_6a_M3_1e-10_in.json --load-B=$B3 --json=$O/$T/load_B_M3.json
  run load_B_M3_lo24      LOHNER_ORDER=24 nice -n 10 $PY lemma6_jump_M.py --M=3 --box=data/A_M_6a_M3_1e-10_in.json --load-B=$B3 --json=$O/$T/load_B_M3_lo24.json
  run load_B_M3_lo32      LOHNER_ORDER=32 nice -n 10 $PY lemma6_jump_M.py --M=3 --box=data/A_M_6a_M3_1e-10_in.json --load-B=$B3 --json=$O/$T/load_B_M3_lo32.json
  run pilot               nice -n 10 $PY lemma6_jump_M.py --M=3 --pilot=1e-10 --load-B=$B --json=$O/$T/pilot.json
  run pilot_partial       nice -n 10 $PY lemma6_jump_M.py --M=3 --pilot=1e-10 --load-B=$B --mutate=partial --json=$O/$T/pilot_partial.json
  run pilot_coords        nice -n 10 $PY lemma6_jump_M.py --M=3 --pilot=1e-10 --load-B=$B --mutate=coords --json=$O/$T/pilot_coords.json
  run pilot_swap          nice -n 10 $PY lemma6_jump_M.py --M=3 --pilot=1e-10 --load-B=$B --mutate=swap --json=$O/$T/pilot_swap.json
  run centre_selftest     nice -n 10 $PY lemma6_jump_M.py --centre-selftest
done
echo done > $O/done
