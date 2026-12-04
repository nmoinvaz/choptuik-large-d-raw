#!/bin/bash
# Issue #424: the verdicts of README.md's criteria from the acc/ records, and the pair diagnostics. One log each in fit/.
HERE="$HOME/out424"; CODE="$HOME/w424"; RAW="$HOME/raw"
export MULTIDOUBLE_SITE="$HOME/out424/mdsite"
cd "$CODE" || exit 2
mkdir -p "$HERE/fit"
PY="nice -n 10 $HOME/venv/bin/python"
run() {   # run LOG cmd...
    local L="$HERE/fit/$1"; shift
    { echo "== $(date -u '+%Y-%m-%d %H:%M:%S') UTC $*"; local s=$(date +%s); "$@"; local rc=$?;
      echo "== exit $rc, wall $(( $(date +%s) - s )) s"; } > "$L" 2>&1
    echo "$1: exit $(tail -1 "$L" | sed 's/== exit \([0-9]*\).*/\1/')"
}
for G in 32x121 32x123; do
    A="$HERE/acc/a_$G.jsonl"; B="$HERE/acc/b_$G.jsonl"
    Am="$HERE/acc/a_${G}_mutnocentre.jsonl"; Bm="$HERE/acc/b_${G}_mutnocentre.jsonl"
    # criteria 1 and 3: the acceptance (exit 0 passes)
    run acc_$G.log $PY solver/rt/rt_grids.py "$A" "$B" --D 50.007491 --tol 1e-14 --tol_ab 1e-18
    # criterion 2: the control (exit 1 fires)
    run acc_${G}_nocentre.log $PY solver/rt/rt_grids.py "$Am" "$Bm" --D 50.007491 --tol 1e-12
    # P2: each Kc = 1 root against the control root from the same start (A - B column)
    run p2_a_$G.log $PY solver/rt/rt_grids.py "$A" "$Am" --D 50.007491 --tol 1e-11
    run p2_b_$G.log $PY solver/rt/rt_grids.py "$B" "$Bm" --D 50.007491 --tol 1e-11
    # P3: the controls against #163's norows roots (A - B column)
    run p3_a_$G.log $PY solver/rt/rt_grids.py "$Am" "$RAW/I163-mac/acc/a_${G}_mutnorows.jsonl" --D 50.007491 --tol 1e-14
    run p3_b_$G.log $PY solver/rt/rt_grids.py "$Bm" "$RAW/I163-mac/acc/b_${G}_mutnorows.jsonl" --D 50.007491 --tol 1e-14
    # pair diagnostics (outside the criteria): the two starts' roots with and without the centre rows
    run roots_$G.log $PY solver/rt/rt_roots.py "$HERE/acc/a_${G}_D50.0075_$G.npz" "$HERE/acc/b_${G}_D50.0075_$G.npz"
    run roots_${G}_nocentre.log $PY solver/rt/rt_roots.py "$HERE/acc/a_${G}_mutnocentre_D50.0075_$G.npz" \
        "$HERE/acc/b_${G}_mutnocentre_D50.0075_$G.npz"
done
