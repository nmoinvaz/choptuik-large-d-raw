#!/bin/bash
# usage: run.sh NAME CMD...   runs CMD from solver/proof in a systemd user unit at nice 19; log $OUT/logs/NAME.log
name=$1; shift
. /home/nathan/Source/out-360s5/env.sh
printf '%s\n' "$*" > $OUT/steps/$name.cmd
systemd-run --user --unit=i360s5-$name --collect --quiet -p Nice=19 -p WorkingDirectory=$WT/solver/proof \
  -E OPENBLAS_NUM_THREADS=1 -E OMP_NUM_THREADS=1 -E MKL_NUM_THREADS=1 \
  -E CERTIFY_M_NTAY=${CERTIFY_M_NTAY:-28} -E CERTIFY_M_NJAC=${CERTIFY_M_NJAC:-16} \
  ${CERTIFY_M_PREC:+-E CERTIFY_M_PREC=$CERTIFY_M_PREC} \
  /bin/bash -c "exec > $OUT/logs/$name.log 2>&1; date -u +'start %F %T'; $* ; rc=\$?; date -u +'end %F %T'; echo rc \$rc; exit \$rc"
echo "started i360s5-$name"
