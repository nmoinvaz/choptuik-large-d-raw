#!/bin/bash
# Usage: run_sub.sh NAME STUB_OR_MAP STATE TAG PIN      #1111 stage 2 at k_c 127, bar 5: the floors that gave nosign over (0.095, 0.150), rerun over sub-brackets.
# Tiles (0.095, 0.150) in 22 sub-brackets of 0.0025, one ell_orth.py root per sub-bracket (same command, interpolation and cache as run_job.sh;
# only LO HI and the floors and lrefs differ). Floors 3e-5, 1e-5, 1e-4 (the nosign ones) and 0 (control: det M's roots must show up in the
# sub-brackets that hold them). lam_ref fixed at 0.095, 0.1225, 0.15 as in the full-bracket run, so P is the same. NAME.jsonl and NAME.log
# (appended per sub-bracket); NAME.exit holds the largest exit code of the sub-brackets once the last is done.
set -u
NAME=$1; STUB=$2; STATE=$3; TAG=$4; PIN=$5
HERE=$(cd "$(dirname "$0")" && pwd)
export OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 RAYON_NUM_THREADS=2 ELL_ORTH_B12_THREADS=2
source "$HOME/Source/venv-macm3-1058b/bin/activate"
cd "$HOME/Source/choptuik-1111s2/solver/matter"
: > "$HERE/$NAME.log"
MAXRC=0
for I in $(seq 0 21); do
  LO=$(python3 -c "print(round(0.095 + $I * 0.0025, 6))")
  HI=$(python3 -c "print(round(0.095 + ($I + 1) * 0.0025, 6))")
  echo "$(date -u '+%Y-%m-%d %H:%M:%S UTC') sub-bracket $I ($LO, $HI) start $NAME" >> "$HERE/$NAME.log"
  caffeinate -is nice -n 10 python3 "$HERE/common/capped_run.py" 3600 python3 ell_orth.py root "$STUB" "$STATE" 23.0 $LO $HI "$HERE/$NAME.jsonl" \
    --interp=0.094:0.151:9 --b12=rust --floors=3e-5,1e-5,1e-4,0 --lrefs=0.095,0.1225,0.15 --tol=1e-10 --cache=$HOME/Source/I1111s2-local/c127 --tag=$TAG --pin=$PIN >> "$HERE/$NAME.log" 2>&1
  RC=$?
  echo "$(date -u '+%Y-%m-%d %H:%M:%S UTC') sub-bracket $I ($LO, $HI) end exit=$RC" >> "$HERE/$NAME.log"
  [ "$RC" -gt "$MAXRC" ] && MAXRC=$RC
done
echo "$MAXRC" > "$HERE/$NAME.exit"
