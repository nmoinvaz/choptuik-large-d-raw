#!/bin/bash
# The b7 chain at main, in place: box, adjoint, then b7_ift and its three logs; log forms as b8_chain_regen.sh.
cd ~/Source/choptuik-1158b7/solver/proof || exit 9
PY=~/Source/venv-i800/bin/python
export OPENBLAS_NUM_THREADS=1
BAD=0
t0=$(date +%s)
stamp() { echo "$(date -u '+%Y-%m-%d %H:%M:%S') $*"; }
rx() {   # file, command: output, then a line with the exit status
    local f=$1 rc; shift
    stamp "start $*"
    nice -n 10 "$PY" "$@" > "$f" 2>&1
    rc=$?
    echo "exit $rc" >> "$f"
    stamp "exit $rc: $* > $f"
    [ "$rc" = 0 ] || BAD=1
}
ro() {   # file, command: the output alone
    local f=$1 rc; shift
    stamp "start $*"
    nice -n 10 "$PY" "$@" > "$f" 2>&1
    rc=$?
    stamp "exit $rc: $* > $f"
    [ "$rc" = 0 ] || BAD=1
}
git rev-parse HEAD
rx b7_box.log b7_adjoint.py box --hr=1.1e-8 --hi=1e-8 --out=b7_box.json
rx b7_adjoint.log b7_adjoint.py adjoint --box=b7_box.json --out=b7_adjoint.json
ro b7_ift.log b7_ift.py --adj=b7_adjoint.json --jump=b5_jump_d0_1e7.json --json=b7_ift.json
ro b7_ift_mutJD.log b7_ift.py --adj=b7_adjoint.json --jump=b5_jump_d0_1e7.json --mutate=JD
rx b7_ift_d0_1e6.log b7_ift.py --adj=b7_adjoint.json --jump=b5_jump_d0_1e6.json
rx b7_ift_d0_0.log b7_ift.py --adj=b7_adjoint.json --jump=b5_jump.json
stamp "done bad=$BAD seconds=$(( $(date +%s) - t0 ))"
exit $BAD
