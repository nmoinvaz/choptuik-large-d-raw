#!/bin/bash
# Each routed script, four runs. A: main's script (la default flint for the calls that already went through la.py). A_np: main's
# script with DETLA_LA=numpy. B_np: the branch's script with DETLA_LA=numpy; the criterion is B_np == A_np (la.py's numpy mode is the
# old call). C: the branch's script as it runs now. A vs C is the change of the routing; both are compared with the stored file.
# (An earlier version put the routed function back with DETLA_LA_OFF; that knob sends every use of la.perron_vector to numpy,
# lemma6_sector's included, so B differed from A in lemmaS_lip. Kept in first_version_off_knob/.)
PY=${PY:-/home/nathan/Source/choptuik-large-d/.venv/bin/python}
OLD=${OLD:-/tmp/claude-1000/-home-nathan-Source-choptuik-large-d/bbf090d7-af56-436d-8e4b-04ac64149ad0/scratchpad/rt_old/solver/proof}
NEW=${NEW:-/tmp/claude-1000/-home-nathan-Source-choptuik-large-d/bbf090d7-af56-436d-8e4b-04ac64149ad0/scratchpad/rt_new/solver/proof}
OUT=$(cd "$(dirname "$0")" && pwd)
export OPENBLAS_NUM_THREADS=1
run() { # tag tree mode script-args...
  tag=$1; tree=$2; mode=$3; shift 3
  ( cd "$tree" && DETLA_LA=$mode nice -n 10 $PY "$@" ) > "$OUT/$tag.out" 2>&1; echo "rc $?" >> "$OUT/$tag.out"
}
BB="b5_bounds.py --kappa=0.3 --Z=0.0085"
run bb_A    "$OLD" flint $BB --json=$OUT/bb_A.json
run bb_A_np "$OLD" numpy $BB --json=$OUT/bb_A_np.json
run bb_B_np "$NEW" numpy $BB --json=$OUT/bb_B_np.json
run bb_C    "$NEW" flint $BB --json=$OUT/bb_C.json
IF="b7_ift.py --adj=b7_adjoint.json --jump=b5_jump_d0_1e7.json"
run ift_A    "$OLD" flint $IF --json=$OUT/ift_A.json
run ift_A_np "$OLD" numpy $IF --json=$OUT/ift_A_np.json
run ift_B_np "$NEW" numpy $IF --json=$OUT/ift_B_np.json
run ift_C    "$NEW" flint $IF --json=$OUT/ift_C.json
echo done > "$OUT/route.done"
