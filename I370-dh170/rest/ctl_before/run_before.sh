#!/bin/bash
# the old script (main 619b84aa) with one injected error each: its checks must NOT fire (exit 0)
# usage: run_before.sh   (from this folder; PYTHONPATH makes the copies import the proof/ siblings)
PROOF=$HOME/Source/choptuik-370rest/solver/proof
PY=$HOME/Source/choptuik-large-d/.venv/bin/python
R=$HOME/Source/raw-i1162
cd "$(dirname "$0")"
git -C "$HOME/Source/choptuik-370rest" diff --quiet HEAD -- solver/proof/gslow_svd.py || { echo "gslow_svd.py is not the old one"; exit 9; }
git -C "$HOME/Source/choptuik-370rest" rev-parse HEAD > old_commit
$PY make_mut.py "$PROOF/gslow_svd.py" . || exit 9
: > exits.txt
run() {  # name, args...
  n=$1; shift
  date -u '+%H:%M:%S' > "$n.start"
  PYTHONPATH=$PROOF OPENBLAS_NUM_THREADS=1 nice -n 10 $PY -u "$@" > "$n.log" 2>&1
  echo "$n | $* | exit $?" | sed "s#$PROOF/##; s#$R/##g" >> exits.txt
}
for m in labels scaled weyl precond; do
  run planted_$m gslow_svd_$m.py --planted --M=5
done
for m in labels scaled weyl precond; do
  run B1e-18_$m gslow_svd_$m.py --B=$R/I103-macm3/B_M5_sub1e-18.json --bound=5.92
done
run B1e-18_unmutated $PROOF/gslow_svd.py --B=$R/I103-macm3/B_M5_sub1e-18.json --bound=5.92
echo done >> exits.txt
